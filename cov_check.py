import json, glob, sys

tokens = sys.argv[1:]
records = {}
for f in glob.glob('data/batch*.json'):
    try:
        d = json.load(open(f))
    except Exception:
        continue
    if isinstance(d, list):
        for r in d:
            if isinstance(r, dict) and isinstance(r.get('n'), int) and 'name' in r:
                records[r['n']] = r
print('total records loaded:', len(records))
for tok in tokens:
    hits = []
    for n, r in records.items():
        if tok in (r.get('name') or '') or tok in (r.get('full') or ''):
            hits.append((n, r['name']))
    hits.sort()
    print('TOKEN:', tok, '->', len(hits), 'hit(s)')
    for n, nm in hits[:12]:
        print('    n=%s: %s' % (n, nm))
