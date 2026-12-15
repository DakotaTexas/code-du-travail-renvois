"""Generate Lean theorems for verified v2 cases.

Usage: python3 scripts/gen_lean_v2.py legi.db resultats/renvois-v2.json LeanRenvois/LeanRenvois/RenvoisV2.lean
"""
import json
import re
import sqlite3
import sys

db = sqlite3.connect(sys.argv[1])
cases = json.load(open(sys.argv[2]))
output = sys.argv[3]
CT = 'LEGITEXT000006072050'
ETAT = {
    'VIGUEUR': 'vigueur', 'VIGUEUR_DIFF': 'vigueur',
    'ABROGE': 'abroge', 'ABROGE_DIFF': 'vigueur',
    'MODIFIE': 'modifie', 'MODIFIE_DIFF': 'vigueur',
    'MODIFIE_MORT_NE': 'annule', 'TRANSFERE': 'transfere',
    'ANNULE': 'annule', 'PERIME': 'perime',
}

def norm(value):
    return re.sub(r'[\s.*]', '', value or '').upper()

def date(value):
    return int((value or '2999-01-01').replace('-', ''))

def quote(value):
    return json.dumps(value, ensure_ascii=False)

def versions(cid, num):
    return list(db.execute(
        'select debut, fin, etat from art where cid=? and '
        'upper(replace(replace(replace(num," ",""),".",""),"*",""))=? order by debut',
        (cid, norm(num))))

def lean_version(v):
    begin, end, state = v
    return f'⟨{date(begin)}, {date(end)}, .{ETAT.get(state, "autre")}⟩'

def article(cid, num, code):
    vs = ', '.join(lean_version(v) for v in versions(cid, num))
    return f'{{ code := {quote(code)}, num := {quote(num)}, versions := [{vs}] }}'

def target_subdivision(case):
    row = db.execute('select debut, fin, etat from art where id=?',
                     (case['target_id'],)).fetchone()
    if not row:
        raise ValueError(f"Target version missing: {case['target_id']}")
    labels = case['subdivisions_actives'] + case['subdivisions_abrogees']
    label_list = ', '.join(quote(x) for x in labels)
    dead_list = ', '.join(quote(x) for x in case['subdivisions_abrogees'])
    v = f'⟨{lean_version(row)}, [{label_list}], [{dead_list}]⟩'
    return (f'{{ code := {quote(case["texte_cite"])}, num := {quote(case["article_cite"])}, '
            f'versions := [{v}] }}')

lines = ['import LeanRenvois.Modele', 'namespace Renvois.ReperesV2', 'open Renvois', '']
for index, case in enumerate(cases):
    if case['verdict'] != 'LEGITIME':
        raise ValueError('The public JSON must contain LEGITIME cases only')
    source = article(CT, case['article_qui_cite'], 'Code du travail')
    target = case['article_cite']
    name = f'v{index:04d}_{re.sub(r"[^A-Za-z0-9]", "_", case["article_qui_cite"])}__{re.sub(r"[^A-Za-z0-9]", "_", target)}'
    if case['subdivision']:
        cite = target_subdivision(case)
        proposition = (f'RenvoiSubdivision.casse ⟨{source}, {cite}, '
                       f'{quote(case["subdivision_key"])}⟩ dateRef = true')
    else:
        cible = ('none' if not versions(case['cid'], target) else
                 f'some {article(case["cid"], target, case["texte_cite"])}')
        proposition = f'Renvoi.casse ⟨{source}, {cible}⟩ dateRef = true'
    lines.extend([f'/-- {case["article_qui_cite"]} → {target} {case["subdivision"]} -/',
                  f'theorem {name} :', f'    {proposition} := by decide', ''])
lines.append('end Renvois.ReperesV2')
with open(output, 'w') as f:
    f.write('\n'.join(lines) + '\n')
print(len(cases), 'théorèmes v2')
