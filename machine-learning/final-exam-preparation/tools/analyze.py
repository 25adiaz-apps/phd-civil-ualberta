"""Summarize the user's answers for the diagnosis (run after `git -C data pull`).

Usage:
  python tools/analyze.py set-001            # latest attempt of the set
  python tools/analyze.py set-001 --all      # every attempt
  python tools/analyze.py bank               # quick-bank practice log
  python tools/analyze.py gym                # calculation-gym log

Prints Markdown tables: per item (result, confidence, time vs estimate), per concept,
per archetype and module, confidence calibration, and the list of open answers and images
that Claude must read by hand (justifications, canvas, photos).
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
DATA = HERE / 'data'
CONCEPTS = json.loads((HERE / 'app' / 'content' / 'concepts.json').read_text(encoding='utf-8'))
CONF = {1: 'adivinando', 2: 'dudoso', 3: 'seguro', None: '—'}


def load(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


def pct(a, b):
    return f'{100 * a / b:.0f}%' if b else '—'


def analyze_set(set_id, all_attempts=False):
    s = load(DATA / 'sets' / f'{set_id}.json')
    sol = load(DATA / 'solutions' / f'{set_id}.json')
    adir = DATA / 'answers' / set_id
    attempts = sorted(p for p in adir.glob('*/answers.json')) if adir.exists() else []
    if not attempts:
        print(f'No hay respuestas para {set_id}. ¿Hiciste `git -C data pull`?')
        return
    if not all_attempts:
        attempts = attempts[-1:]
    items_by_id = {it['id']: it for it in s['items']}
    for ap in attempts:
        a = load(ap)
        print(f'# {set_id} · intento {a["attemptId"]} ({a.get("mode")}, {a.get("device")})')
        sc = a.get('score') or {}
        print(f'Autocorregido: {sc.get("autoPts")} / {sc.get("autoMax")} pts · pendiente (abiertas): {sc.get("pendingMax")} pts · '
              f'tiempo total {round(a.get("totalTimeSec", 0) / 60, 1)} min (límite {a.get("timeLimitMin")})\n')
        print('| ítem | mód | arq | resultado | confianza | min (est) | autoeval |')
        print('|---|---|---|---|---|---|---|')
        by_concept = defaultdict(lambda: [0, 0])
        by_arch = defaultdict(lambda: [0, 0])
        by_mod = defaultdict(lambda: [0, 0])
        by_fmt = defaultdict(lambda: [0, 0])
        calib = defaultdict(lambda: [0, 0])
        open_list = []
        for iid, rec in a['items'].items():
            it = items_by_id.get(iid, {})
            res = []
            for key, pr in rec['parts'].items():
                auto = pr.get('auto') or {}
                c = auto.get('correct')
                res.append('✔' if c is True else '✘' if c is False else '·')
                if c is not None:
                    for cid in rec.get('concepts') or []:
                        by_concept[cid][1] += 1
                        by_concept[cid][0] += int(c)
                    by_arch[rec.get('archetype')][1] += 1
                    by_arch[rec.get('archetype')][0] += int(c)
                    by_mod[rec.get('module')][1] += 1
                    by_mod[rec.get('module')][0] += int(c)
                    by_fmt[rec.get('format')][1] += 1
                    by_fmt[rec.get('format')][0] += int(c)
                    calib[rec.get('confidence')][1] += 1
                    calib[rec.get('confidence')][0] += int(c)
                else:
                    open_list.append((key, pr.get('response')))
            mins = round(rec.get('timeSec', 0) / 60, 1)
            selfv = rec.get('self') or {}
            print(f'| {iid} | {rec.get("module")} | {rec.get("archetype")} | {"".join(res)} | {CONF.get(rec.get("confidence"))} | '
                  f'{mins} ({rec.get("estMin")}) | {", ".join(f"{k.split(".")[-1]}:{v}" for k, v in selfv.items())} |')
        print('\n## Por concepto (solo partes autocorregidas)')
        for cid, (ok, n) in sorted(by_concept.items(), key=lambda x: x[1][0] / max(x[1][1], 1)):
            print(f'- {cid} ({CONCEPTS.get(cid, {}).get("name", "?")}): {ok}/{n} {pct(ok, n)}')
        print('\n## Por operación mental (O1–O13)')
        for k, (ok, n) in sorted(by_arch.items(), key=lambda x: str(x[0])):
            print(f'- {k}: {ok}/{n} {pct(ok, n)}')
        print('\n## Por formato (F1–F8)')
        for k, (ok, n) in sorted(by_fmt.items(), key=lambda x: str(x[0])):
            print(f'- {k}: {ok}/{n} {pct(ok, n)}')
        print('\n## Por módulo')
        for k, (ok, n) in sorted(by_mod.items(), key=lambda x: str(x[0])):
            print(f'- {k}: {ok}/{n} {pct(ok, n)}')
        print('\n## Calibración (confianza vs acierto)')
        for k in (3, 2, 1, None):
            ok, n = calib[k]
            if n:
                print(f'- {CONF[k]}: {ok}/{n} {pct(ok, n)}')
        print('\n## Para revisar a mano')
        for iid, rec in a['items'].items():
            extra = []
            if rec.get('justification'):
                extra.append('justificación')
            if rec.get('canvas'):
                extra.append(f'lienzo → {ap.parent / rec["canvas"]}')
            if rec.get('photo'):
                extra.append(f'foto → {ap.parent / rec["photo"]}')
            opens = [k for k, r in open_list if k.split('.')[0] == iid]
            if opens or extra:
                print(f'- {iid}: abiertas {opens} · {" · ".join(extra)}')
                if rec.get('justification'):
                    print(f'    justificación: {rec["justification"]!r}')
                for k in opens:
                    resp = rec['parts'][k].get('response')
                    print(f'    {k}: {resp!r}')
                    model = (sol.get(k) or {}).get('modelAnswer')
                    if model:
                        print(f'    modelo: {model[:220]}…')
        print()


def analyze_bank():
    p = DATA / 'answers' / 'bank-log.json'
    if not p.exists():
        print('No hay registro del banco (bank-log.json).')
        return
    d = load(p)
    log = d.get('log', [])
    print(f'# Banco rápido · {len(log)} respuestas · actualizado {d.get("updated")}')
    by_mod = defaultdict(lambda: [0, 0])
    by_concept = defaultdict(lambda: [0, 0])
    wrong_conf = []
    for r in log:
        c = r.get('correct')
        if c is None:
            continue
        by_mod[r.get('module')][1] += 1
        by_mod[r.get('module')][0] += int(c)
        for cid in r.get('concepts') or []:
            by_concept[cid][1] += 1
            by_concept[cid][0] += int(c)
        if c is False and r.get('confidence') == 3:
            wrong_conf.append(r['id'])
    for k, (ok, n) in sorted(by_mod.items(), key=lambda x: str(x[0])):
        print(f'- {k}: {ok}/{n} {pct(ok, n)}')
    print('\nConceptos más débiles:')
    for cid, (ok, n) in sorted(by_concept.items(), key=lambda x: x[1][0] / max(x[1][1], 1))[:15]:
        print(f'- {cid}: {ok}/{n} {pct(ok, n)}')
    print(f'\nErrores con confianza alta (conceptos erróneos): {wrong_conf}')


def analyze_gym():
    p = DATA / 'answers' / 'gym-log.json'
    if not p.exists():
        print('No hay registro del gimnasio (gym-log.json).')
        return
    d = load(p)
    log = d.get('log', [])
    print(f'# Gimnasio de cálculo · {len(log)} ejercicios · actualizado {d.get("updated")}')
    by = defaultdict(lambda: [0, 0, 0, 0, 0])
    miss = defaultdict(int)
    for r in log:
        res = r.get('results', [])
        b = by[r.get('drill')]
        b[0] += 1
        b[1] += int(all(x.get('ok') for x in res))
        b[2] += len(res)
        b[3] += sum(1 for x in res if x.get('ok'))
        b[4] += r.get('timeSec', 0)
        for x in res:
            if not x.get('ok'):
                miss[f"{r.get('drill')}.{x.get('key')}"] += 1
    print('| ejercicio | intentos | completos | campos | tiempo medio (s) |')
    print('|---|---|---|---|---|')
    for k, (n, full, f, fok, t) in sorted(by.items(), key=lambda x: x[1][3] / max(x[1][2], 1)):
        print(f'| {k} | {n} | {pct(full, n)} | {fok}/{f} {pct(fok, f)} | {round(t / max(n, 1))} |')
    print()
    print('Campos fallados más frecuentes:')
    for k, v in sorted(miss.items(), key=lambda x: -x[1])[:15]:
        print(f'- {k}: {v}')


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__)
    elif sys.argv[1] == 'bank':
        analyze_bank()
    elif sys.argv[1] == 'gym':
        analyze_gym()
    else:
        analyze_set(sys.argv[1], '--all' in sys.argv)
