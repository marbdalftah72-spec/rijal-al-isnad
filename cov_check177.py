#!/usr/bin/env python3
"""Coverage check for batch 177: merged batch files only (batchNNN.json)."""
import sys, os, json, glob, unicodedata, re

def norm(s):
    s = unicodedata.normalize('NFKC', s or '')
    s = s.replace('ی', 'ي').replace('ك', 'ك').replace('ک', 'ك').replace('ى', 'ي')
    s = re.sub(r'[ً-ٰٟـ]', '', s)
    s = s.replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ؤ', 'و').replace('ئ', 'ي')
    s = re.sub(r'\bبن\b', 'ابن', s)
    s = re.sub(r'ا{2,}', 'ا', s)
    s = re.sub(r'\s+', ' ', s)
    return s.strip()

base = os.path.dirname(os.path.abspath(__file__))
records = []
for path in sorted(glob.glob(os.path.join(base, 'data', 'batch[0-9]*.json'))):
    bn = os.path.basename(path)
    if '_part' in bn or '_trim' in bn:
        continue
    try:
        data = json.load(open(path, encoding='utf-8'))
    except Exception as e:
        print(f'WARN cannot read {path}: {e}', file=sys.stderr); continue
    if isinstance(data, dict):
        print(f'WARN dict file {path}: keys {list(data)[:5]}', file=sys.stderr); continue
    for rec in data:
        if not isinstance(rec, dict): continue
        num = rec.get('n')
        for field in ('name', 'full', 'kunya'):
            v = rec.get(field)
            if v:
                records.append((num, field, v, norm(v)))
print(f'loaded {len(records)} name-fields', file=sys.stderr)

def check(q):
    qn = norm(q)
    hits = []
    for num, field, raw, nn in records:
        if qn and (qn in nn or nn in qn):
            hits.append((num, field, raw))
    print(f'== {q} -> {len(hits)} hits')
    for num, field, raw in hits[:15]:
        print(f'   #{num} [{field}] {raw}')

if __name__ == '__main__':
    queries = sys.argv[1:] or [l.strip() for l in sys.stdin if l.strip()]
    for q in queries:
        check(q)
