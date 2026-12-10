"""Stream the DILA LEGI dump (and increments, in order) into SQLite: one row per article version.
Usage: python3 index_legi.py out.db dump.tar.gz [increment.tar.gz ...]"""
import tarfile, re, sqlite3, sys, json, html
db = sqlite3.connect(sys.argv[1])
db.execute("""create table if not exists art(id text primary key, cid text, titre text, num text, etat text,
  debut text, fin text, liens text, src text)""")
g = lambda tag, s: (m.group(1).strip() if (m := re.search(rf'<{tag}>(.*?)</{tag}>', s, re.S)) else None)
LIEN = re.compile(r'<LIEN ([^>]*)>(.*?)</LIEN>', re.S)
ATTR = re.compile(r'(\w+)="([^"]*)"')
for path in sys.argv[2:]:
    n = 0
    tf = tarfile.open(path, 'r|gz')
    it = iter(tf)
    while True:
        try:
            m = next(it)
        except StopIteration:
            break
        except tarfile.ReadError as e:
            print('ReadError', path, n, e, flush=True); break
        if True:
            nm = m.name
            if not m.isfile() or '/article/' not in nm or not nm.endswith('.xml') or '/code_' not in nm:
                continue
            s = tf.extractfile(m).read().decode('utf-8', 'replace')
            ida = g('ID', s)
            mt = re.search(r'<TEXTE ([^>]*)>', s)
            cid = ATTR.findall(mt.group(1)) if mt else []
            cid = dict(cid).get('cid')
            tt = re.search(r'<TITRE_TXT[^>]*c_titre_court="([^"]*)"', s)
            liens = [dict(ATTR.findall(a), label=html.unescape(re.sub(r'\s+', ' ', t)).strip()) for a, t in LIEN.findall(s)]
            liens = [l for l in liens if l.get('typelien') in ('ABROGE', 'ABROGATION', 'TRANSFERE', 'TRANSFERT', 'DISJOINT', 'ANNULE', 'PERIME')]
            db.execute('insert or replace into art values(?,?,?,?,?,?,?,?,?)',
                       (ida, cid, tt.group(1) if tt else None, g('NUM', s), g('ETAT', s), g('DATE_DEBUT', s), g('DATE_FIN', s),
                        json.dumps(liens, ensure_ascii=False), path.split('/')[-1]))
            n += 1
            if n % 100000 == 0:
                db.commit(); print(path, n, flush=True)
    # deletions listed by the increment
    db.commit(); print('fin', path, n, flush=True)
db.execute('create index if not exists i_num on art(cid, num)'); db.commit()
