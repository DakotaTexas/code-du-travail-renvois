"""Check article and subdivision references at D against LEGI.
Usage: python3 verifier_v2.py legi.db corpus_dir out.json"""
import sqlite3, json, glob, re, sys, html, collections, tarfile, os
from functools import lru_cache
D = '2026-12-03'
db = sqlite3.connect(sys.argv[1])
archives_dir = os.path.dirname(os.path.abspath(sys.argv[1]))
arts = [a for f in sorted(glob.glob(sys.argv[2] + '/articles/*.json')) for a in json.load(open(f))]
corpus = {a['number'].upper(): a for a in arts}
norm = lambda n: re.sub(r'[\s.*]', '', n or '').upper()
CT = 'LEGITEXT000006072050'
# code titles -> cid (codes only)
titles = collections.defaultdict(collections.Counter)
for cid, t, n in db.execute("select cid, titre, count(*) from art where cid like 'LEGITEXT%' and titre like 'Code%' group by cid, titre"):
    titles[cid][t] += n
name2cid = {}; ALL = collections.defaultdict(list)
for cid, c in titles.items():
    t = c.most_common(1)[0][0].lower().rstrip('.')
    name2cid.setdefault(t, cid); base = re.sub(r'\s*\(.*?\)', '', t).strip()
    ALL[base].append(cid); name2cid.setdefault(base, cid)
    # LEGI appends abbreviations after a comma (notably the CGI).
    name2cid.setdefault(t.split(',')[0], cid)
name2cid['code général des impôts'] = 'LEGITEXT000006069577'
name2cid['code de procédure civile'] = 'LEGITEXT000006070716'
SIB = {cid: ALL[re.sub(r'\s*\(.*?\)', '', c.most_common(1)[0][0].lower().rstrip('.')).strip()] for cid, c in titles.items()}
@lru_cache(maxsize=20000)
def versions(cid, num):
    return list(db.execute('select id, etat, debut, fin, liens from art where cid=? and upper(replace(replace(replace(num," ",""),".",""),"*",""))=?', (cid, norm(num))))
def statut(cid, num):
    res = [dict(statut1(c, num), cid_reel=c) for c in SIB.get(cid, [cid])]
    for r in res:
        if r['etat'] == 'EN_VIGUEUR': return r
    known = [r for r in res if r['etat'] != 'INCONNU_DANS_LEGI']
    return known[0] if known else res[0]
def statut1(cid, num):
    v = versions(cid, num)
    if not v: return dict(etat='INCONNU_DANS_LEGI')
    for i, e, d, f, l in v:
        if d <= D < (f or '2999-01-01') and e not in ('ABROGE', 'ANNULE', 'PERIME', 'TRANSFERE', 'DISJOINT'):
            return dict(etat='EN_VIGUEUR', id=i)
    last = max(v, key=lambda x: (x[3] or '', x[2] or ''))
    liens = json.loads(last[4] or '[]')
    if all((x[2] or '') > D for x in v): return dict(etat='PAS_ENCORE_EN_VIGUEUR', debut=min(x[2] for x in v))
    return dict(etat=last[1], fin=last[3], id=last[0], liens=[l['label'] for l in liens][:3])
def code_of(after, last):
    a = after.lower()
    if re.match(r'\s*,?\s*du présent code', a): return CT
    a = re.sub(r'^\s*(et\s+)?suivants', '', a)
    if re.match(r'\s*,?\s*((du|de ce)\s+même\s+code|dudit\s+code)', a): return last if last != CT else 'AUTRE_CODE_NON_RESOLU'
    m = re.match(r"\s*,?\s*(?:du|de la|de l')\s+(code[^,;.()]{3,80})", a)
    if m:
        cand = m.group(1)
        best = max((k for k in name2cid if cand.startswith(k)), key=len, default=None)
        return name2cid.get(best) if best else 'AUTRE_CODE_NON_RESOLU'
    if re.match(r"\s*,?\s*(du|de la|de l'|des)\s+(loi|décret|ordonnance|règlement|directive|convention|accord|livre des procédures)", a): return 'HORS_CODE'
    return CT
out = []; stats = collections.Counter(); subdivisions = []
ARTICLE = re.compile(r'articles?\s+((?:[LRDA]\.?\s?\*?\s?\d+(?:-\d+)*(?:\s*(?:,|et|à|ou)\s*)?)+)', re.I)
CHAIN = re.compile(r"((?:(?:\b(?:au|du|de|des|à|a)\s+)(?:[IVX]+|\d+°|[a-z]\)?)\s*)+)(?:de\s+l['’]\s*|du\s+|des\s+)?$", re.I)
TOKENS = re.compile(r'(?i)(?<!\w)([IVX]+|\d+°|[a-z]\)?)(?!\w)')
def subdivision_chain(before):
    m = CHAIN.search(before[-100:])
    if not m: return []
    result = []
    for x in TOKENS.findall(m.group(1)):
        if re.fullmatch('[IVX]+', x, re.I): result.append(x.upper())
        elif x.endswith('°'): result.append(x)
        elif len(x.rstrip(')')) == 1: result.append(x.lower().rstrip(')') + ')')
    return result
def same_item(t, start, end):
    # A semicolon starts a new numbered item; a sentence boundary also stops scope.
    left = max(t.rfind(';', 0, start), t.rfind('. ', 0, start), t.rfind('° ', 0, start))
    right = min([p for p in (t.find(';', end), t.find('. ', end), t.find('° ', end)) if p >= 0] or [len(t)])
    return t[left + 1:right]
def modificative(t, start, end):
    return bool(re.search(r'(sont|est)\s+(supprimée?s?|remplacée?s?|insérée?s?|abrogée?s?)|les mots\s*:', same_item(t, start, end), re.I))
for a in arts:
    if a['number'].lower().startswith('annexe'): continue
    src = dict(source=a['number'], source_url=a['url'], partie=a['path'][0])
    h = a.get('text_html') or ''
    # links: resolve the linked version id directly
    for m in re.finditer(r'<a [^>]*idArticle=(LEGIARTI\d+)[^>]*title="([^"]*)"[^>]*>(.*?)</a>', h):
        label = html.unescape(re.sub('<[^>]+>', '', m.group(3)))
        ctxl = html.unescape(re.sub('<[^>]+>', '', h[max(0, m.start()-300):m.end()+200]))
        r = db.execute('select cid, num, titre from art where id=?', (m.group(1),)).fetchone()
        if not r or not r[1]:
            tm = re.match(r'(.+?)\s+-\s+art\.\s+(.+?)\s*(?:\(\w+\))?\s*$', html.unescape(m.group(2)))
            cid2 = name2cid.get(tm.group(1).lower().rstrip('.').strip()) if tm else None
            if not cid2: stats['lien_non_resolu'] += 1; continue
            r = (cid2, tm.group(2), tm.group(1)); stats['lien_resolu_par_titre'] += 1
        if r[1].lower().startswith('annexe'): stats['lien_annexe'] += 1; continue
        st = statut(r[0], r[1]); stats[('lien', st['etat'])] += 1
        if st['etat'] not in ('EN_VIGUEUR', 'VIGUEUR_DIFF', 'PAS_ENCORE_EN_VIGUEUR'):
            nums_lab = [p + n for p, n in re.findall(r'([LRDA])\.?\s?\*?\s?(\d+(?:-\d+)*)', label)]
            conf = 'certain' if (not nums_lab or norm(r[1]) in map(norm, nums_lab) or not re.match(r'[LRDA]', r[1])) else 'lien_mal_cible'
            after = html.unescape(re.sub('<[^>]+>', '', h[m.end():m.end()+250]))
            if conf == 'certain' and r[0] == CT and re.match(r'\s*,?\s*(?:(?:du|de ce|dudit|même)\s+code\b|du code (?!du travail))', after, re.I): conf = 'lien_mal_cible'
            if re.search(r'portant application de l.article\s*$', html.unescape(re.sub('<[^>]+>', '', h[max(0, m.start()-200):m.start()]))): conf = 'titre_de_texte'
            if re.search(r'rédaction antérieure|version antérieure', after[:120]): conf = 'historique_voulu'
            out.append(dict(src, kind='lien', code=r[2], cid=r[0], target=r[1], label=label, context=ctxl, confiance=conf, **st))
    # text mentions
    t = a['text']; last = CT
    for m in ARTICLE.finditer(t):
        after_ref = t[m.end():m.end()+160]
        if re.search(r'\b(?:et|ou)\s*$', m.group(1), re.I): after_ref = 'et ' + after_ref
        cid = code_of(after_ref, last)
        if cid == CT:
            # The code name can close a pair of coordinated article references.
            pair = re.match(r"\s*et\s+(?:à|de)\s+l['’]\s*article\s+[LRDA]\.?\s*\d+(?:-\d+)*\s+((?:du|de la|de l['’])\s+code[^,;.]{3,80})", after_ref, re.I)
            if pair and code_of(pair.group(1), last) == last: cid = last
            elif last != CT and re.match(r"\s*et\s+de\s+l['’]article\s+[LRDA]\.?\s*\d+(?:-\d+)*\s+dudit\s+code", after_ref, re.I): cid = last
        if cid in ('HORS_CODE', 'AUTRE_CODE_NON_RESOLU') or cid is None:
            stats[('texte', cid)] += 1; continue
        last = cid
        nums = re.findall(r'([LRDA])\.?\s?\*?\s?(\d+(?:-\d+)*)', m.group(1))
        chain = subdivision_chain(t[:m.start()])
        for j, (p, n) in enumerate(nums):
            if cid == CT and len(n.split('-')[0]) != 4: continue
            if 'ancienne' in a['path'][0]: continue
            st = statut(cid, p + n); stats[('texte', 'CT' if cid == CT else 'autre', st['etat'])] += 1
            if j == 0 and chain and st['etat'] == 'EN_VIGUEUR':
                subdivisions.append((src, cid, p+n, chain, st, t, m.start(), m.end()))
            if st['etat'] not in ('EN_VIGUEUR', 'VIGUEUR_DIFF', 'PAS_ENCORE_EN_VIGUEUR'):
                i = m.start(); clause = re.split(r';|\.\s+[A-ZÀ-Ý]', t[m.end():m.end()+250])[0]
                conf = 'certain'
                if cid == CT and re.search(r'\b(du|de ce|dudit|même)\s+code\b|code de|code du|code rural|code pénal', clause, re.I): conf = 'a_verifier'
                if re.search(r'même\s+article\s*$', t[max(0, i-40):i+8]) or re.search(r'même article', t[max(0,i-15):i]): conf = 'a_verifier'
                if re.search(r'rédaction antérieure|version antérieure', t[m.end():m.end()+80]): conf = 'historique_voulu'
                if modificative(t, i, m.end()): conf = 'citation_modificative'
                out.append(dict(src, kind='texte', confiance=conf, cid=cid, code=titles[cid].most_common(1)[0][0] if cid in titles else cid, target=p + n, context=t[max(0, i-150):m.end()+80], **st))

# texts outside codes: "article 5 de la loi n° 86-33", "articles 1er et 2 du décret n° 98-1024"
import unicodedata
def tkey(nature, num):
    n = unicodedata.normalize('NFKD', nature.lower()).encode('ascii', 'ignore').decode()
    return n.split()[0] + ' ' + num.strip()
TXT = collections.defaultdict(set)
for cid, t in db.execute("select distinct cid, titre from art where titre like 'loi%' or titre like 'décret%' or titre like 'DÉCRET%' or titre like 'ordonnance%'"):
    m = re.match(r"(loi|décret|ordonnance)\s+(?:organique\s+)?n\s*°\s*([\d-]+)", t or '', re.I)
    if m: TXT[tkey(m.group(1), m.group(2))].add(cid)
RX_TXT = re.compile(r"articles?\s+((?:\d+(?:er)?(?:\s*(?:bis|ter|quater|quinquies|sexies|septies|octies|nonies|decies))?(?:-\d+)*(?:\s*(?:,|et|à)\s*)?)+)\s+(?:de la|du|de l')\s+(loi|décret|ordonnance)\s+(?:organique\s+)?n\s*°\s*([\d-]+)", re.I)
for a in arts:
    if a['number'].lower().startswith('annexe') or 'ancienne' in a['path'][0]: continue
    t = a['text']
    for m in RX_TXT.finditer(t):
        cids = TXT.get(tkey(m.group(2), m.group(3)))
        if not cids: stats['texte_hors_code_inconnu'] += 1; continue
        for n in re.findall(r"(\d+(?:er)?(?:\s*(?:bis|ter|quater|quinquies|sexies|septies|octies|nonies|decies))?(?:-\d+)*)", m.group(1)):
            n = re.sub(r'^(\d+)er$', r'\1', n)
            res = [dict(statut1(c, n), cid_reel=c) for c in cids]
            st = next((r for r in res if r['etat'] == 'EN_VIGUEUR'), None) or next((r for r in res if r['etat'] != 'INCONNU_DANS_LEGI'), res[0])
            stats[('texte', 'hors_code', st['etat'])] += 1
            if st['etat'] not in ('EN_VIGUEUR', 'VIGUEUR_DIFF', 'PAS_ENCORE_EN_VIGUEUR'):
                i = m.start(); conf = 'certain' if st['etat'] != 'INCONNU_DANS_LEGI' else 'a_verifier'
                if re.search(r'rédaction antérieure|version antérieure|dans sa rédaction', t[m.end():m.end()+80]): conf = 'historique_voulu'
                if modificative(t, i, m.end()): conf = 'citation_modificative'
                out.append(dict(source=a['number'], source_url=a['url'], partie=a['path'][0], kind='texte', cid=list(cids)[0], code=f"{m.group(2)} n° {m.group(3)}", target=n, context=t[max(0, i-150):m.end()+80], confiance=conf, **st))

# Bare numbers only count with an explicit code name. The CGI annex is a distinct cid.
RX_BARE = re.compile(r"\barticles?\s+(?P<nums>\d+(?:-\d+)?(?:\s*(?:,|et|à)\s*\d+(?:-\d+)?)*)\s+(?:(?:de\s+l['’]annexe\s+(?P<annex>[IVX]+)\s+au)|(?:du|de la|de l['’]))\s+(?P<code>code[^,;:.()]{3,100})", re.I)
ANNEXES = {'II': 'LEGITEXT000006069569', 'III': 'LEGITEXT000006069574', 'IV': 'LEGITEXT000006069576'}
for a in arts:
    if a['number'].lower().startswith('annexe') or 'ancienne' in a['path'][0]: continue
    t = a['text']
    for m in RX_BARE.finditer(t):
        name = m.group('code').lower().strip()
        key = max((k for k in name2cid if name.startswith(k)), key=len, default=None)
        if not key: continue
        cid = ANNEXES.get((m.group('annex') or '').upper(), name2cid[key])
        nums = re.findall(r'\d+(?:-\d+)?', m.group('nums'))
        for lo, hi in re.findall(r'(?<![\d-])(\d+)\s+à\s+(\d+)(?![\d-])', m.group('nums')):
            lo, hi = int(lo), int(hi)
            if 0 <= hi - lo <= 50: nums.extend(map(str, range(lo + 1, hi)))
        for n in nums:
            st = statut1(cid, n)
            if st['etat'] in ('EN_VIGUEUR', 'VIGUEUR_DIFF', 'PAS_ENCORE_EN_VIGUEUR', 'INCONNU_DANS_LEGI'): continue
            out.append(dict(source=a['number'], source_url=a['url'], partie=a['path'][0], kind='texte',
                cid=cid, code=titles[cid].most_common(1)[0][0], target=n,
                context=t[max(0, m.start()-100):m.end()+80], confiance='certain', **st))

# Keep only the target versions needed for subdivision checks. Stream each archive once.
external_ids = {st['id'] for _, cid, _, _, st, _, _, _ in subdivisions if cid != CT}
missing = external_ids
side = sqlite3.connect(':memory:')
side.execute('create table texte(id text primary key, xml_text text)')
if missing:
    paths = sorted(glob.glob(os.path.join(archives_dir, 'full', '*.tar.gz'))) + sorted(glob.glob(os.path.join(archives_dir, 'LEGI_*.tar.gz')))
    for path in paths:
        with tarfile.open(path, 'r|gz') as tf:
            for member in tf:
                if not member.isfile() or '/article/' not in member.name or not member.name.endswith('.xml'): continue
                hit = re.search(r'LEGIARTI\d+', member.name)
                if not hit or hit.group() not in missing: continue
                xml = tf.extractfile(member).read().decode('utf-8', 'replace')
                body = re.search(r'<BLOC_TEXTUEL>\s*<CONTENU[^>]*>(.*?)</CONTENU>', xml, re.S)
                if body:
                    plain = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', body.group(1)))).strip()
                    side.execute('insert or replace into texte values(?,?)', (hit.group(), plain))
def markers(text, kind):
    if kind == 'roman': pat = r'(?:^|[:;.]\s*)([IVX]+)\s*\.\s*-?'
    elif kind == 'ordinal': pat = r'(?:^|[:;.]\s*)(\d+°)\s*'
    else: pat = r'(?:^|[:;.]\s*)([a-z])(?:\)|\.\s*-)\s*'
    return {m.group(1).upper() if kind == 'roman' else m.group(1).lower() + ')' if kind == 'letter' else m.group(1): m.end()
            for m in re.finditer(pat, text, re.I)}
for src, cid, target, chain, st, source_text, start, end in subdivisions:
    target_text = (corpus.get(target.upper(), {}).get('text') if corpus.get(target.upper(), {}).get('id') == st['id']
                   else None) if cid == CT else (side.execute('select xml_text from texte where id=?', (st['id'],)).fetchone() or [None])[0]
    if not target_text:
        status, conf, missing_sub = 'SUBDIV_A_VERIFIER', 'a_verifier', chain[0]
    else:
        status, conf, missing_sub = None, 'certain', None
        for token in reversed(chain):
            kind = 'ordinal' if token.endswith('°') else 'letter' if token.endswith(')') else 'roman'
            found = markers(target_text, kind)
            if token in found:
                tail = target_text[found[token]:found[token]+35]
                if re.match(r'\s*\(?\s*abrogé\s*\)?', tail, re.I):
                    status, missing_sub = 'SUBDIV_ABROGEE', token
                    break
            else:
                missing_sub = token
                if re.search(r'(?<!\w)' + re.escape(token) + r'(?!\w)', target_text, re.I): status, conf = 'SUBDIV_A_VERIFIER', 'a_verifier'
                else: status = 'SUBDIV_INEXISTANTE'
                break
    if status:
        out.append(dict(src, kind='subdivision', cid=cid, code=titles[cid].most_common(1)[0][0],
            target=target, subdivision=' '.join(chain), manque=missing_sub, context=source_text[max(0,start-100):end+70],
            confiance=conf, etat=status, id=st['id']))
seen = {}
for o in out:
    if o['confiance'] == 'titre_de_texte': continue
    k = (o['source'], o['cid'], norm(o['target']), o.get('subdivision', ''))
    if k not in seen or o['kind'] == 'lien': seen[k] = o
res = sorted(seen.values(), key=lambda o: (o['cid'] != CT, o['target']))
json.dump(dict(date=D, articles=len(arts), stats={str(k): v for k, v in stats.items()}, cas=res), open(sys.argv[3], 'w'), ensure_ascii=False, indent=1)
print(len(res), 'cas'); print(collections.Counter((o['cid'] == CT, o['etat']) for o in res).most_common())
for k, v in sorted(stats.items(), key=lambda x: -x[1])[:20]: print(v, k)
