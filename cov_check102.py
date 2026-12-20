#!/usr/bin/env python3
"""Coverage check for batch 102 scan: collects name/full/kunya from every
data/batch*.json except *_part* files, normalizes, and reports matches for
each query name given on the command line (one query per argv item, or read
queries line-by-line from stdin when no argv given).

Normalization: NFKC, Persian yeh -> yeh, alef variants -> alef, strip
tashkeel/tatweel, 'بن' -> 'ابن' at word boundary, collapse whitespace.
A match is reported when the normalized query is a substring of a stored
name (either direction: query in stored, or stored in query) — all hits
are printed so the human can reject false positives manually.
"""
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
records = []  # (num, field, raw, normed)
for path in sorted(glob.glob(os.path.join(base, 'data', 'batch*.json'))):
    if '_part' in os.path.basename(path):
        continue
    try:
        data = json.load(open(path, encoding='utf-8'))
    except Exception as e:
        print(f'WARN cannot read {path}: {e}', file=sys.stderr)
        continue
    for rec in data:
        num = rec.get('n') or rec.get('number')
        for field in ('name', 'full', 'kunya'):
            v = rec.get(field)
            if v:
                records.append((num, field, v, norm(v)))
print(f'loaded {len(records)} name-fields from batch files', file=sys.stderr)

def check(q):
    qn = norm(q)
    hits = []
    for num, field, raw, nn in records:
        if qn and (qn in nn or nn in qn):
            hits.append((num, field, raw))
    print(f'== {q} -> {len(hits)} hits')
    for num, field, raw in hits[:20]:
        print(f'   #{num} [{field}] {raw}')

if __name__ == '__main__':
    queries = sys.argv[1:]
    if not queries:
        queries = [l.strip() for l in sys.stdin if l.strip()]
    for q in queries:
        check(q)
