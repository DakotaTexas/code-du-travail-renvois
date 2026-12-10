"""Generate one Lean theorem per broken reference from verifie-legi.json + legi.db."""
import json, sqlite3, sys, re
db = sqlite3.connect(sys.argv[1]); cas = json.load(open(sys.argv[2]))['cas']
norm = lambda n: re.sub(r'[\s.*]', '', n or '').upper()
E = {'VIGUEUR':'vigueur','VIGUEUR_DIFF':'vigueur','ABROGE':'abroge','ABROGE_DIFF':'vigueur','MODIFIE_DIFF':'vigueur','TRANSFERE':'transfere','MODIFIE':'modifie','MODIFIE_MORT_NE':'annule','ANNULE':'annule','PERIME':'perime'}
d = lambda s: int((s or '2999-01-01').replace('-', ''))
CT = 'LEGITEXT000006072050'
def art(cid, num, code):
    vs = list(db.execute('select debut, fin, etat from art where cid=? and upper(replace(replace(replace(num," ",""),".",""),"*",""))=? order by debut', (cid, norm(num))))
    v = ', '.join(f'⟨{d(a)}, {d(b)}, .{E.get(e, "autre")}⟩' for a, b, e in vs)
    return f'{{ code := "{code}", num := "{num}", versions := [{v}] }}'
ident = lambda s: re.sub(r'[^A-Za-z0-9]', '_', s)
out = ['import LeanRenvois.Modele', 'namespace Renvois.Reperes', 'open Renvois', '']
n = 0
for c in cas:
    if c.get('confiance') != 'certain': continue
    src = art(CT, c['source'], 'Code du travail')
    cib = 'none' if c['etat'] == 'INCONNU_DANS_LEGI' else f"some {art(c.get('cid_reel') or c['cid'], c['target'], c.get('code') or '')}"
    name = f"r{n:04d}_{ident(c['source'])}__{ident(c['target'])}"
    out += [f'/-- {c["source"]} cite {c["target"]} ({c.get("code","")}) : {c["etat"]} -/',
            f'theorem {name} :', f'    Renvoi.casse ⟨{src}, {cib}⟩ dateRef = true := by decide', '']
    n += 1
out.append('end Renvois.Reperes')
open(sys.argv[3], 'w').write('\n'.join(out)); print(n, 'théorèmes')
