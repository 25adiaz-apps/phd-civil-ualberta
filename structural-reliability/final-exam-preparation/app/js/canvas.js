// Handwriting pad (Apple Pencil / finger / mouse) using pointer events.
// Stores strokes so that it can undo and re-render at any size; exports PNG.

export function createPad(host, { initialDataUrl = null, onChange = () => {} } = {}) {
  host.innerHTML = '';
  host.classList.add('pad');
  const bar = document.createElement('div');
  bar.className = 'pad-bar';
  const tools = [
    ['pen', '✏️ Lápiz'], ['eraser', '🧽 Borrador']
  ];
  let tool = 'pen';
  let penOnly = false;
  const toolBtns = tools.map(([t, label]) => {
    const b = document.createElement('button');
    b.className = 'pad-btn' + (t === tool ? ' on' : '');
    b.textContent = label;
    b.addEventListener('click', () => { tool = t; toolBtns.forEach(x => x.classList.remove('on')); b.classList.add('on'); });
    bar.appendChild(b);
    return b;
  });
  const penOnlyBtn = document.createElement('button');
  penOnlyBtn.className = 'pad-btn';
  penOnlyBtn.textContent = '🖊️ Solo lápiz';
  penOnlyBtn.title = 'Ignora el dedo (para apoyar la mano en el iPad)';
  penOnlyBtn.addEventListener('click', () => { penOnly = !penOnly; penOnlyBtn.classList.toggle('on', penOnly); });
  const undoBtn = document.createElement('button');
  undoBtn.className = 'pad-btn';
  undoBtn.textContent = '↶ Deshacer';
  const moreBtn = document.createElement('button');
  moreBtn.className = 'pad-btn';
  moreBtn.textContent = '＋ Alto';
  const clearBtn = document.createElement('button');
  clearBtn.className = 'pad-btn danger';
  clearBtn.textContent = '🗑 Borrar todo';
  bar.append(penOnlyBtn, undoBtn, moreBtn, clearBtn);

  const wrap = document.createElement('div');
  wrap.className = 'pad-wrap';
  const canvas = document.createElement('canvas');
  wrap.appendChild(canvas);
  host.append(bar, wrap);

  const ctx = canvas.getContext('2d');
  const W = 1200; // logical width (strokes stored in these units)
  let H = 700;
  let strokes = [];
  let bgImage = null;
  let current = null;

  function cssSize() {
    const w = wrap.clientWidth || 600;
    return { w, scale: w / W };
  }

  function resize() {
    const { w, scale } = cssSize();
    const dpr = window.devicePixelRatio || 1;
    canvas.style.width = w + 'px';
    canvas.style.height = (H * scale) + 'px';
    canvas.width = Math.round(w * dpr);
    canvas.height = Math.round(H * scale * dpr);
    ctx.setTransform(dpr * scale, 0, 0, dpr * scale, 0, 0);
    redraw();
  }

  function drawStroke(s) {
    if (s.pts.length < 1) return;
    ctx.save();
    if (s.tool === 'eraser') {
      ctx.globalCompositeOperation = 'destination-out';
      ctx.lineWidth = 28;
    } else {
      ctx.globalCompositeOperation = 'source-over';
      ctx.strokeStyle = '#111';
    }
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
    for (let i = 1; i < s.pts.length; i++) {
      const a = s.pts[i - 1], b = s.pts[i];
      if (s.tool !== 'eraser') ctx.lineWidth = 1.2 + 3.2 * (b[2] || 0.5);
      ctx.beginPath();
      ctx.moveTo(a[0], a[1]);
      ctx.lineTo(b[0], b[1]);
      ctx.stroke();
    }
    if (s.pts.length === 1 && s.tool !== 'eraser') {
      ctx.fillStyle = '#111';
      ctx.beginPath(); ctx.arc(s.pts[0][0], s.pts[0][1], 2, 0, Math.PI * 2); ctx.fill();
    }
    ctx.restore();
  }

  function redraw() {
    ctx.save();
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.restore();
    // ruled background lines
    ctx.save();
    ctx.strokeStyle = 'rgba(80,120,200,0.12)';
    ctx.lineWidth = 1;
    for (let y = 50; y < H; y += 50) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
    ctx.restore();
    if (bgImage) ctx.drawImage(bgImage, 0, 0, W, bgImage.height * W / bgImage.width);
    strokes.forEach(drawStroke);
  }

  function toLocal(e) {
    const r = canvas.getBoundingClientRect();
    const scale = r.width / W;
    return [(e.clientX - r.left) / scale, (e.clientY - r.top) / scale, e.pressure || 0.5];
  }

  canvas.addEventListener('pointerdown', (e) => {
    if (penOnly && e.pointerType === 'touch') return;
    e.preventDefault();
    canvas.setPointerCapture(e.pointerId);
    current = { tool, pts: [toLocal(e)] };
    strokes.push(current);
    drawStroke(current);
  });
  canvas.addEventListener('pointermove', (e) => {
    if (!current) return;
    e.preventDefault();
    const evs = e.getCoalescedEvents ? e.getCoalescedEvents() : [e];
    for (const ev of evs) current.pts.push(toLocal(ev));
    redraw();
  });
  const end = () => {
    if (current) { current = null; onChange(); }
  };
  canvas.addEventListener('pointerup', end);
  canvas.addEventListener('pointercancel', end);

  undoBtn.addEventListener('click', () => { strokes.pop(); redraw(); onChange(); });
  clearBtn.addEventListener('click', () => {
    if (!confirm('¿Borrar todo el lienzo?')) return;
    strokes = []; bgImage = null; redraw(); onChange();
  });
  moreBtn.addEventListener('click', () => { H += 400; resize(); });

  if (initialDataUrl) {
    const img = new Image();
    img.onload = () => {
      bgImage = img;
      H = Math.max(H, Math.round(img.height * W / img.width));
      resize();
    };
    img.src = initialDataUrl;
  }

  const ro = new ResizeObserver(() => resize());
  ro.observe(wrap);
  resize();

  return {
    isEmpty() { return strokes.length === 0 && !bgImage; },
    toDataUrl() {
      // Export on white background at logical size
      const out = document.createElement('canvas');
      out.width = W; out.height = H;
      const c = out.getContext('2d');
      c.fillStyle = '#fff'; c.fillRect(0, 0, W, H);
      c.drawImage(canvas, 0, 0, W, H);
      return out.toDataURL('image/png');
    },
    destroy() { ro.disconnect(); }
  };
}

// Downscale a photo file to a JPEG data URL (max side 1600 px)
export function photoToDataUrl(file, maxSide = 1600) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onerror = () => reject(reader.error);
    reader.onload = () => {
      const img = new Image();
      img.onerror = () => reject(new Error('imagen inválida'));
      img.onload = () => {
        const k = Math.min(1, maxSide / Math.max(img.width, img.height));
        const c = document.createElement('canvas');
        c.width = Math.round(img.width * k);
        c.height = Math.round(img.height * k);
        c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
        resolve(c.toDataURL('image/jpeg', 0.82));
      };
      img.src = reader.result;
    };
    reader.readAsDataURL(file);
  });
}
