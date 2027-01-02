#!/usr/bin/env python3
"""Read papers and their reference lists from the local Zotero PDFs. Never writes to Zotero.

  zotpdf.py find WORDS [--text]     items whose title, authors or abstract hold all WORDS
                                    (--text: or whose full text has them as a phrase); prints key and path
  zotpdf.py text KEY|PDF -o FILE    full text with a [p. N] marker on each PDF page
  zotpdf.py refs KEY|PDF ...        reference list of each paper, one entry a line
  zotpdf.py common KEY|PDF ...      references cited by two or more of the papers, most cited first
  zotpdf.py citers "TITLE"          library papers whose text contains TITLE
  zotpdf.py cited DOI [WORDS]       papers with a DOI that cite DOI, newest first (OpenCitations, titles from
                                    Crossref); WORDS keeps titles holding any of them

Only `cited` uses the network. Page numbers are PDF pages. The Zotero folder is $ZOTERO_DIR, or /mnt/d/Zotero.
"""
import argparse, json, os, pickle, re, shutil, sqlite3, subprocess, sys, time, unicodedata, urllib.request
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

ZOT = Path(os.environ.get('ZOTERO_DIR', '/mnt/d/Zotero'))
CACHE = Path.home() / '.cache' / 'zotpdf'


def fold(s):
    s = s.replace('-\n', '').replace('\u00ad', '')
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


def db():
    """Query a copy: Zotero locks the live database while it is open."""
    src, dst = ZOT / 'zotero.sqlite', CACHE / 'zotero.sqlite'
    if not src.exists():
        sys.exit(f'No Zotero database at {src}. Set ZOTERO_DIR.')
    CACHE.mkdir(parents=True, exist_ok=True)
    wal, dwal = Path(f'{src}-wal'), Path(f'{dst}-wal')
    newest = max(p.stat().st_mtime for p in (src, wal) if p.exists())
    if not dst.exists() or dst.stat().st_mtime < newest:
        for p in CACHE.glob('zotero.sqlite*'):
            p.unlink()
        if wal.exists() and wal.stat().st_size:
            shutil.copyfile(wal, dwal)
        shutil.copyfile(src, dst)
    return sqlite3.connect(dst)


def library():
    c = db()
    dead = {r[0] for r in c.execute('select itemID from deletedItems')}
    items = {i: (k, t) for i, k, t in c.execute('select itemID, key, typeName from items join itemTypes using(itemTypeID)')
             if i not in dead}
    field = {(i, n): v for i, n, v in c.execute(
        """select itemID, fieldName, value from itemData join fields using(fieldID) join itemDataValues using(valueID)
           where fieldName in ('title','date','abstractNote')""")}
    who = {}
    for i, n in c.execute('select itemID, lastName from itemCreators join creators using(creatorID) order by itemID, orderIndex'):
        who.setdefault(i, []).append(n)
    files = {}
    for i, parent, path in c.execute("select itemID, parentItemID, path from itemAttachments where contentType='application/pdf'"):
        if i in items:
            files.setdefault(parent or i, []).append((items[i][0], path))
    rows = [(k, akey, path, field.get((i, 'title')), field.get((i, 'date')), field.get((i, 'abstractNote')), ', '.join(who.get(i, [])))
            for i, (k, t) in items.items() if t not in ('attachment', 'note', 'annotation') or i in files
            for akey, path in files.get(i, [(None, None)])]
    out = []
    for key, akey, path, title, date, abstract, authors in rows:
        pdf = None
        if akey:
            name = (path or '').removeprefix('storage:')
            pdf = ZOT / 'storage' / akey / name if (path or '').startswith('storage:') else Path(name)
        year = re.search(r'(19|20)\d\d', date or '')
        out.append(dict(key=key, akey=akey, pdf=pdf, title=title or (pdf.name if pdf else '?'),
                        year=year.group() if year else 'n.d.', abstract=abstract or '',
                        authors=authors or '?'))
    return out


def read_index_text(job):
    try:
        return fold(Path(job[0]).read_text(errors='ignore'))
    except OSError:
        return None


def texts(lib):
    """Zotero's own index text for each item, normalised; None where there is none.

    It may stop early in long documents. Normalised text is kept in CACHE and redone when a file changes.
    """
    def stamp(i):
        p = ZOT / 'storage' / (i['akey'] or '-') / '.zotero-ft-cache'
        try:
            return str(p), p.stat().st_mtime
        except OSError:
            return None
    with ThreadPoolExecutor(16) as ex:
        jobs = list(ex.map(stamp, lib))
    store = CACHE / 'texts.pickle'
    try:
        old = pickle.loads(store.read_bytes())
    except (OSError, EOFError, pickle.UnpicklingError):
        old = {}
    todo = sorted({j for j in jobs if j and j not in old})
    if todo:
        with ProcessPoolExecutor(4) as ex:
            old.update(zip(todo, ex.map(read_index_text, todo, chunksize=20)))
        keep = {j: old[j] for j in jobs if j}
        CACHE.mkdir(parents=True, exist_ok=True)
        tmp = CACHE / f'texts.{os.getpid()}.tmp'
        tmp.write_bytes(pickle.dumps(keep))
        os.replace(tmp, store)
    return [old[j] if j else None for j in jobs]


def label(i):
    return f"{i['key']}  {i['authors']} ({i['year']}) {i['title']}"


def resolve(ref, lib):
    if ref.lower().endswith('.pdf'):
        if not Path(ref).is_file():
            sys.exit(f'No such file: {ref}')
        return Path(ref)
    hits = [i for i in lib if ref in (i['key'], i['akey'])]
    if not hits:
        sys.exit(f'{ref}: no such key in the library')
    for i in hits:
        if i['pdf'] and i['pdf'].is_file():
            return i['pdf']
    sys.exit(f'{ref}: in the library, but no PDF on disk')


def pages(pdf):
    r = subprocess.run(['pdftotext', '-enc', 'UTF-8', str(pdf), '-'], capture_output=True, text=True, errors='ignore')
    if r.returncode:
        sys.exit(f'{pdf}: pdftotext failed: {r.stderr.strip()[:200]}')
    return r.stdout.rstrip('\f').split('\f')


HEAD = re.compile(r'^\W*(?:\d+\.?\s+|[IVX]+\.\s+)?(references|bibliography|literature cited|works cited|references cited)\W*$', re.I)
STOP = re.compile(r'^\W*(?:(?:online |supplementa\w+ |web )?appendi(?:x|ces)\b.{0,60}|(?:table|figure) [A-Z]?\.?\d+.*|[A-H]\.?\d? {1,3}[A-Z][a-z]+(?: \w+){0,6})$', re.I)
ACK = re.compile(r'^acknowledge?ments?\b', re.I)
NOISE = re.compile(r'^(?:downloaded from|copyright|©|all use subject|this content downloaded|electronic copy available|notes?:)', re.I)
NAME = r"(?:(?:de|van|von|der|den|di|da|la|le|del|el)\s+){0,2}[A-Z][\w'’´`\-]+(?:\s[A-Z][\w'’\-]+)?"
PLACE = r"(?!(?:Mimeo|Manuscript|Working|Princeton|Cambridge|Chicago|Amsterdam|New York|Oxford|London|Boston|Berkeley|Stanford|Washington|University|Handbook|Journal|Review|Chantilly|Jenkintown)\b)"
START = re.compile(rf"^{PLACE}(?:\[\w[\w+\s,.\-]*\]|[—–_\-]{{2,}}|—|{NAME},\s+(?:[A-Z]|and\b)|(?:[A-Z]\.[\s\-]?){{1,3}}{NAME}\b|{NAME}\s+[A-Z]{{1,3}}(?:[,.]|\s+\()|\((?:19|20)\d\d[a-z]?\)[:.,]|{NAME}\s*\((?:19|20)\d\d)")
YEAR = re.compile(r'\b(?:1[89]|20)\d\d[a-z]?\b|forthcoming|in press|mimeo|working paper', re.I)


def entries(pdf):
    ps = [[l.strip() for l in p.splitlines()] for p in pages(pdf)]
    seen = Counter(l for p in ps for l in {re.sub(r'\d+', '#', l) for l in p})
    lines = [l for p in ps for l in p
             if HEAD.match(l) or not (NOISE.match(l) or (len(l) > 5 and seen[re.sub(r'\d+', '#', l)] >= 4))]
    best = []
    for h in (n for n, l in enumerate(lines) if HEAD.match(l)):
        got, cur, skip = [], '', False
        for l in lines[h + 1:]:
            if not l or re.fullmatch(r'[\d\s\-–.]+', l) or HEAD.match(l):
                continue
            if STOP.match(l) and len(got) > 3:
                break
            if ACK.match(l):  # acknowledgments can sit in the middle of the list in the page's text order
                got, cur, skip = got + [cur] * bool(cur), '', True
                continue
            if skip and not (START.match(l) and YEAR.search(l)):
                continue
            skip = False
            if START.match(l) and (not cur or (YEAR.search(cur) and len(cur) > 40)):
                if cur:
                    got.append(cur)
                cur = l
            else:
                cur = cur[:-1] + l if cur.endswith('-') and l[:1].islower() else f'{cur} {l}'.strip()
            if len(cur) > 1200:
                break
        if cur and len(cur) <= 1200:
            got.append(cur)
        best = max(best, got, key=len)
    out, prev = [], ''
    for e in best:
        e = re.sub(r'^\[[^\]]*\]\s*', '', e)
        m = re.match(r'^[—–_\-]{1,}[\s,.]*(?:and\b)?', e)
        if prev and (m or re.match(r'\((?:19|20)\d\d', e)):
            e = f'{prev}, {e[m.end() if m else 0:].strip()}'
        out.append(e)
        a = re.match(NAME, e)
        prev = a.group() if a else prev
    return out


DULL = set('the and for with from that journal economics economic review quarterly american econometrica political studies '
           'working paper university press nber mimeo forthcoming series national bureau research discussion'.split())


def title_words(e):
    q = re.search(r'[“"‘`]{1,2}(.{12,300}?)[,.?!]?[”"’\']{1,2}(?=[\s,.]|$)', e)
    if q:
        t = q.group(1)
    else:
        y = re.search(r'\(?\b(?:1[89]|20)\d\d[a-z]?\)?[.,:]?\s+', e)
        t = re.split(r'(?<=[a-z?])[.,]\s+(?=[A-Z])', e[y.end():])[0] if y and y.end() < .6 * len(e) else e
    return {w for w in fold(t).split() if len(w) > 2} - DULL


def same(a, b):
    """Same first author, and the shorter title's words nearly all in the other entry."""
    if a['lead'] not in b['head'] and b['lead'] not in a['head']:
        return False
    s, l = sorted((a, b), key=lambda x: len(x['words']))
    return len(s['words']) >= 2 and len(s['words'] & l['all']) >= .8 * len(s['words']) \
        and len(s['words']) >= .5 * min(len(l['words']), 12)


def parse(e):
    f = fold(e)
    lead = next((w for w in f.split() if len(w) > 2), '')
    return dict(raw=e, lead=lead, head=set(f[:60].split()), words=title_words(e), all=set(f.split()))


def get(url):
    for wait in (0, 3, 8):
        time.sleep(wait)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'zotpdf'}), timeout=30) as r:
                return json.load(r)
        except (OSError, ValueError) as e:
            err = e
    sys.exit(f'FAILED {url[:80]}: {err}. This is not evidence that nobody cites the paper.')


def cited(doi, words):
    rows = get(f'https://api.opencitations.net/index/v2/citations/doi:{doi}')
    dois = [m.group(1) for r in sorted(rows, key=lambda r: r.get('creation') or '', reverse=True)
            if (m := re.search(r'doi:(\S+)', r['citing'])) and ',' not in m.group(1)]
    store = CACHE / 'crossref.json'
    try:
        meta = json.loads(store.read_text())
    except (OSError, ValueError):
        meta = {}
    todo = [d for d in dois if d.lower() not in meta]

    def batch(ds):
        q = ','.join('doi:' + urllib.request.quote(d, safe='/') for d in ds)
        return get(f'https://api.crossref.org/works?rows=50&select=DOI,title,issued,author,container-title&filter={q}')['message']['items']
    with ThreadPoolExecutor(2) as ex:  # Crossref refuses more than a few at once
        for items in ex.map(batch, [todo[n:n + 50] for n in range(0, len(todo), 50)]):
            meta.update((m['DOI'].lower(), m) for m in items)
    if todo:
        CACHE.mkdir(parents=True, exist_ok=True)
        tmp = CACHE / f'crossref.{os.getpid()}.tmp'
        tmp.write_text(json.dumps(meta))
        os.replace(tmp, store)
    shown = 0
    for d in dois:
        m = meta.get(d.lower())
        title = (m.get('title') or ['(no title)'])[0] if m else '(not in Crossref)'
        if words and not any(w in fold(title) for w in words):
            continue
        shown += 1
        who = ', '.join(a.get('family', '') for a in m.get('author', [])[:4]) if m else ''
        year = m['issued']['date-parts'][0][0] if m else ''
        print(f"{year} {who}: {title} | {(m.get('container-title') or [''])[0] if m else ''} | {d}")
    print(f'{len(rows)} citing records, {len(dois)} with a DOI, {shown} shown. Papers without a DOI are missing, '
          'which includes many working papers.')


def warn_short(name, refs):
    if len(refs) < 8:
        print(f'WARNING {name}: only {len(refs)} entries extracted; read its reference pages directly.')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['find', 'text', 'refs', 'common', 'citers', 'cited'])
    ap.add_argument('args', nargs='+')
    ap.add_argument('--text', action='store_true')
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    if a.cmd == 'cited':
        return cited(a.args[0].removeprefix('https://doi.org/'), fold(' '.join(a.args[1:])).split())
    if a.cmd in ('text', 'refs', 'common') and all(x.lower().endswith('.pdf') for x in a.args):
        lib = []
    else:
        lib = library()

    if a.cmd == 'find':
        want = fold(' '.join(a.args)).split()
        n = 0
        for i, t in zip(lib, texts(lib) if a.text else [None] * len(lib)):
            meta = fold(f"{i['title']} {i['authors']} {i['year']} {i['abstract']}").split()
            where = 'meta' if all(any(m.startswith(w) for m in meta) for w in want) else \
                'text' if t and ' '.join(want) in t else None
            if where:
                n += 1
                print(f"{label(i)}\n    [{where}] {i['pdf'] if i['pdf'] else 'NO PDF'}")
        print(f'{n} found')
    elif a.cmd == 'text':
        if not a.out or len(a.args) != 1:
            sys.exit('text takes one paper and -o FILE')
        ps = pages(resolve(a.args[0], lib))
        Path(a.out).write_text('\n'.join(f'[p. {n}]\n{p}' for n, p in enumerate(ps, 1)))
        words = sum(len(p.split()) for p in ps)
        print(f'{len(ps)} pages, {words} words -> {a.out}')
        if words < 100 * len(ps):
            print('WARNING: little text a page; this may be a scan. Read the PDF itself.')
    elif a.cmd == 'refs':
        for r in a.args:
            refs = entries(resolve(r, lib))
            print(f'== {r}: {len(refs)} references')
            warn_short(r, refs)
            print('\n'.join(refs))
    elif a.cmd == 'common':
        pdfs = [resolve(r, lib) for r in a.args]
        with ThreadPoolExecutor(8) as ex:
            lists = list(ex.map(entries, pdfs))
        groups = []
        for r, refs in zip(a.args, lists):
            print(f'{r}: {len(refs)} references')
            warn_short(r, refs)
            for e in map(parse, refs):
                g = next((g for g in groups if any(same(e, x) for x in g['e'])), None)
                if g is None:
                    groups.append(g := dict(e=[], by=[]))
                g['e'].append(e)
                if r not in g['by']:
                    g['by'].append(r)
        print()
        for g in sorted(groups, key=lambda g: -len(g['by'])):
            if len(g['by']) > 1:
                print(f"{len(g['by'])}/{len(pdfs)}  {max((e['raw'] for e in g['e']), key=len)[:260]}\n       cited by {', '.join(g['by'])}")
    elif a.cmd == 'citers':
        t = fold(' '.join(a.args))
        if len(t.split()) < 3:
            sys.exit('Give the full title; short ones match unrelated text.')
        n = unread = 0
        for i, x in zip(lib, texts(lib)):
            unread += x is None
            if x and t in x and fold(i['title']) != t:
                n += 1
                print(f"{label(i)}\n    {i['pdf']}")
        print(f'{n} library papers mention this title; {unread} items had no text to search')


if __name__ == '__main__':
    main()
