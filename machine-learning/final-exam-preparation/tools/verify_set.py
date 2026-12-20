"""Validate an exercise set and its solutions before publishing.

Usage:  python tools/verify_set.py set-001 [sim-001 ...]
Checks: JSON loads, ids unique, concept ids exist, modules valid, every part has a solution,
auto-gradable answers well formed (mc answer among choices, numeric is a number), points.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
DATA = HERE / 'data'
CONCEPTS = json.loads((HERE / 'app' / 'content' / 'concepts.json').read_text(encoding='utf-8'))
MODULES = {f'M{i}' for i in range(12)}
OPERATIONS = {f'O{i}' for i in range(1, 14)}
FORMATS = {f'F{i}' for i in range(1, 9)}
TYPES = {'mc', 'multi', 'tf', 'numeric', 'fill', 'short', 'order', 'multipart'}


def parts_of(item):
    if item.get('type') == 'multipart':
        return [(f"{item['id']}.{sp['id']}", sp) for sp in item.get('subparts', [])]
    return [(item['id'], item)]


def check(set_id):
    errors, warns = [], []
    s = json.loads((DATA / 'sets' / f'{set_id}.json').read_text(encoding='utf-8'))
    sol = json.loads((DATA / 'solutions' / f'{set_id}.json').read_text(encoding='utf-8'))
    ids = set()
    total = 0
    for it in s['items']:
        iid = it['id']
        if iid in ids:
            errors.append(f'{iid}: id duplicado')
        ids.add(iid)
        if it.get('module') not in MODULES:
            errors.append(f'{iid}: módulo inválido {it.get("module")}')
        for c in it.get('concepts', []):
            if c not in CONCEPTS:
                errors.append(f'{iid}: concepto inexistente {c}')
        if it.get('type') not in TYPES:
            errors.append(f'{iid}: tipo inválido {it.get("type")}')
        if it.get('archetype') not in OPERATIONS:
            errors.append(f'{iid}: operación inválida {it.get("archetype")}')
        if it.get('format') not in FORMATS:
            errors.append(f'{iid}: formato inválido {it.get("format")}')
        total += it.get('points', 0) or 0
        sub_pts = 0
        for key, p in parts_of(it):
            t = p.get('type')
            sv = sol.get(key)
            if sv is None:
                errors.append(f'{key}: falta solución')
                continue
            ans = sv.get('answer')
            if t in ('mc', 'multi', 'order'):
                choice_ids = {c['id'] for c in p.get('choices', [])}
                vals = ans if isinstance(ans, list) else [ans]
                if not vals or any(v not in choice_ids for v in vals):
                    errors.append(f'{key}: respuesta {ans} no está en las opciones')
                if t in ('mc', 'multi'):
                    wrong = choice_ids - set(vals)
                    mis = sv.get('misconceptions') or {}
                    missing = sorted(w for w in wrong if w not in mis)
                    if missing:
                        warns.append(f'{key}: opciones falsas sin concepto erróneo {missing}')
            elif t == 'tf':
                if not isinstance(ans, bool):
                    errors.append(f'{key}: tf necesita true/false')
            elif t == 'numeric':
                if not isinstance(ans, (int, float)) or isinstance(ans, bool):
                    errors.append(f'{key}: numeric necesita un número')
            elif t in ('short', 'fill'):
                if ans is None and not sv.get('modelAnswer'):
                    errors.append(f'{key}: abierta sin modelAnswer')
            if not sv.get('studyLink'):
                warns.append(f'{key}: sin studyLink')
            if it.get('type') == 'multipart':
                sub_pts += p.get('points', 0) or 0
        if it.get('type') == 'multipart' and abs(sub_pts - it.get('points', 0)) > 1e-9:
            warns.append(f'{iid}: puntos de subpartes ({sub_pts}) ≠ puntos del ítem ({it.get("points")})')
    print(f'== {set_id}: {len(s["items"])} ítems, {total} pts, ~{sum(i.get("estMin", 0) for i in s["items"])} min')
    ops = {it.get('archetype') for it in s['items']}
    fmts = {it.get('format') for it in s['items']}
    print(f'   operaciones distintas: {len(ops)} {sorted(ops)} · formatos distintos: {len(fmts)} {sorted(fmts)}')
    d0 = sum(1 for it in s['items'] if it.get('distance') == 'd0')
    print(f'   isomorfos (d0): {d0} de {len(s["items"])} (máximo 20%)')
    if len(ops) < 6:
        warns.append('menos de 6 operaciones distintas')
    if len(fmts) < 5:
        warns.append('menos de 5 formatos distintos')
    if d0 > 0.2 * len(s['items']):
        warns.append('más de 20% de isomorfos')
    for a, b in zip(s['items'], s['items'][1:]):
        if a.get('archetype') == b.get('archetype') and a.get('format') == b.get('format'):
            warns.append(f'{a["id"]} y {b["id"]} seguidos con la misma operación y formato')
    for e in errors:
        print('  ERROR', e)
    for w in warns:
        print('  aviso', w)
    if not errors:
        print('  OK')
    return not errors


if __name__ == '__main__':
    ok = all(check(a) for a in sys.argv[1:])
    sys.exit(0 if ok else 1)
