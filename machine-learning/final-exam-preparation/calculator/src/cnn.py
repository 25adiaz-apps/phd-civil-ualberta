# cnn.py - CNN: cross-correlation, convolution, sizes, channels, pooling
from la import *


def pad(I, p=1):
    # zero padding of p on every side
    I = mat(I)
    w = len(I[0]) + 2 * p
    out = [[0] * w for i in range(p)]
    for r in I:
        out.append([0] * p + list(r) + [0] * p)
    for i in range(p):
        out.append([0] * w)
    return out


def flip(K):
    # rotate the kernel 180 degrees (true convolution)
    K = mat(K)
    out = []
    for i in range(len(K) - 1, -1, -1):
        row = []
        for j in range(len(K[i]) - 1, -1, -1):
            row.append(K[i][j])
        out.append(row)
    return out


def xcorr(I, K, p=0, s=1, b=0, at=None, v=1):
    # cross-correlation (what CNNs do), padding p, stride s, bias b
    # at=(r,c) shows only that output (1-based); v=0 hides the products
    I = mat(I)
    K = mat(K)
    if p:
        I = pad(I, p)
    kh = len(K)
    kw = len(K[0])
    oh = (len(I) - kh) // s + 1
    ow = (len(I[0]) - kw) // s + 1
    print("output " + str(oh) + " x " + str(ow))
    O = []
    for r in range(oh):
        row = []
        for c in range(ow):
            tot = b
            parts = []
            for i in range(kh):
                for j in range(kw):
                    w = K[i][j]
                    x = I[r * s + i][c * s + j]
                    tot = tot + w * x
                    if w != 0 and x != 0:
                        parts.append(f(w) + "*" + f(x))
            row.append(tot)
            show = v and (at is None or (at[0] == r + 1 and at[1] == c + 1))
            if show:
                txt = " + ".join(parts) if parts else "0"
                if b:
                    txt = txt + " + " + f(b)
                print("(" + str(r + 1) + "," + str(c + 1) + "): " + txt + " = " + f(tot))
        O.append(row)
    pm(O, "result")
    return O


def conv(I, K, p=0, s=1, b=0, at=None, v=1):
    # true convolution = cross-correlation with the kernel flipped 180
    Kf = flip(K)
    pm(Kf, "flipped kernel")
    return xcorr(I, Kf, p, s, b, at, v)


def mconv(Is, Ks, b=0, p=0, s=1, at=None):
    # several input channels, 1 output channel:
    # sum of the per-channel cross-correlations + ONE bias
    # Is = [R, G, B] matrices; Ks = [KR, KG, KB]
    tot = None
    for ch in range(len(Is)):
        print("=== channel " + str(ch + 1))
        O = xcorr(Is[ch], Ks[ch], p, s, 0, at)
        if tot is None:
            tot = [[0] * len(O[0]) for r in O]
        for r in range(len(O)):
            for c in range(len(O[0])):
                tot[r][c] = tot[r][c] + O[r][c]
    for r in range(len(tot)):
        for c in range(len(tot[0])):
            tot[r][c] = tot[r][c] + b
    print("=== sum of channels + bias " + f(b))
    if at:
        print("(" + str(at[0]) + "," + str(at[1]) + ") = " + f(tot[at[0] - 1][at[1] - 1]))
    pm(tot, "output")
    return tot


def mconvm(I1, K1, I2, K2, I3=None, K3=None, b=0, p=0, s=1, at=None):
    # 2 or 3 input channels (menu helper)
    Is = [I1, I2]
    Ks = [K1, K2]
    if I3 is not None:
        Is.append(I3)
        Ks.append(K3)
    return mconv(Is, Ks, b, p, s, at)


def osz(n=None, k=None, p=0, s=1, o=None):
    # output size o = floor((n + 2p - k)/s) + 1   (p = padding each side)
    # set ONE of n, k, p, s, o to None to solve for it, e.g.
    # osz(32,5,None,1,32) -> p ;  osz(5,3,1,1) -> o
    if o is None:
        num = n + 2 * p - k
        o = num // s + 1
        print("o = floor((" + f(n) + "+2*" + f(p) + "-" + f(k) + ")/" + f(s) + ") + 1")
        print("  = floor(" + f(num) + "/" + f(s) + ") + 1 = " + f(o))
        if num % s:
            print("note: not exact, floor drops a remainder")
        return o
    if p is None:
        need = (o - 1) * s + k - n
        print("2p = (o-1)s + k - n = " + f(need))
        print("p each side = " + f(need / 2))
        if s > 1:
            print("(floor: 2p can be up to " + f(need + s - 1) + ")")
        if s == 1 and o == n:
            print("'same': p = (k-1)/2 = " + f((k - 1) / 2))
        return need / 2
    if k is None:
        hi = n + 2 * p - (o - 1) * s
        print("k = n + 2p - (o-1)s = " + f(hi))
        if s > 1:
            print("(floor: k in " + f(hi - s + 1) + ".." + f(hi) + ")")
        return hi
    if n is None:
        lo = (o - 1) * s + k - 2 * p
        print("n = (o-1)s + k - 2p = " + f(lo))
        if s > 1:
            print("(floor: n in " + f(lo) + ".." + f(lo + s - 1) + ")")
        return lo
    num = n + 2 * p - k
    sols = []
    for st in range(1, num + 2):
        if num // st + 1 == o:
            sols.append(st)
    if o > 1:
        print("s = (n+2p-k)/(o-1) = " + f(num / (o - 1)))
    print("integer strides that work: " + f(sols))
    return sols


def cpar(k, cin, cout, bias=1, kw=None):
    # parameters of a conv layer: (k*k*cin + 1)*cout
    if kw is None:
        kw = k
    per = k * kw * cin + (1 if bias else 0)
    tot = per * cout
    print("per filter = " + str(k) + "*" + str(kw) + "*" + str(cin) + (" + 1" if bias else "") + " = " + str(per))
    print("total = " + str(per) + " * " + str(cout) + " filters = " + str(tot))
    return tot


def fcpar(nin, nout):
    # parameters of a fully connected layer: (nin + 1)*nout
    t = (nin + 1) * nout
    print("(" + str(nin) + " + 1) * " + str(nout) + " = " + str(t))
    return t


def pool(I, fs=2, s=2, t="max"):
    # max or average pooling (no parameters, channels unchanged)
    I = mat(I)
    oh = (len(I) - fs) // s + 1
    ow = (len(I[0]) - fs) // s + 1
    O = []
    for r in range(oh):
        row = []
        for c in range(ow):
            win = []
            for i in range(fs):
                for j in range(fs):
                    win.append(I[r * s + i][c * s + j])
            val = max(win) if t == "max" else sum(win) / len(win)
            row.append(val)
            print("(" + str(r + 1) + "," + str(c + 1) + ") " + t + f(win) + " = " + f(val))
        O.append(row)
    pm(O, t + " pool " + str(oh) + "x" + str(ow))
    return O


def net(h, w, c, layers):
    # chain a CNN: layers = list of
    #  ["c", k, filters, s, p]  conv (p can be "same")
    #  ["p", f, s]              pooling
    #  ["f", units]             fully connected (flattens first)
    tot = 0
    for L in layers:
        if L[0] == "c":
            k, nf, s, p = L[1], L[2], L[3], L[4]
            if p == "same":
                p = (k - 1) // 2
            h = (h + 2 * p - k) // s + 1
            w = (w + 2 * p - k) // s + 1
            pr = (k * k * c + 1) * nf
            c = nf
            tot = tot + pr
            print("conv " + str(k) + "x" + str(k) + "x" + str(nf) + " -> " + str(h) + "x" + str(w) + "x" + str(c) + " params " + str(pr))
        elif L[0] == "p":
            fs, s = L[1], L[2]
            h = (h - fs) // s + 1
            w = (w - fs) // s + 1
            print("pool " + str(fs) + "/" + str(s) + " -> " + str(h) + "x" + str(w) + "x" + str(c) + " params 0")
        else:
            nin = h * w * c
            pr = (nin + 1) * L[1]
            tot = tot + pr
            print("fc " + str(nin) + "->" + str(L[1]) + " params " + str(pr))
            h, w, c = 1, 1, L[1]
    print("total params = " + str(tot))
    return tot


def ayuda():
    print("cnn: convolutional layers")
    print("xcorr(I,K,p=0,s=1,b=0,at=(r,c))")
    print("conv(I,K,...) flips the kernel")
    print("mconv([R,G,B],[KR,KG,KB],b,p,s,at)")
    print("pad(I,p)  flip(K)")
    print("osz(n,k,p,s,o) None=unknown")
    print("cpar(k,cin,cout)  fcpar(nin,nout)")
    print("pool(I,f=2,s=2,t='max'/'avg')")
    print("net(h,w,c,[['c',k,nf,s,p],")
    print("  ['p',f,s],['f',units]])")
