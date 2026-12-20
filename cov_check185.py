#!/usr/bin/env python3
"""Coverage check for batch 185: strict full-name / full-field-prefix match only
(substring matching gives false positives, e.g. batch 182 lesson)."""
import sys, os, json, glob, unicodedata, re

def norm(s):
    s = unicodedata.normalize('NFKC', s or '')
    s = s.replace('ی', 'ي').replace('ک', 'ك').replace('ى', 'ي')
    s = re.sub(r'[ً-ٰٟـ]', '', s)
    s = s.replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ؤ', 'و').replace('ئ', 'ي')
    s = re.sub(r'\bبن\b', 'ابن', s)
    s = re.sub(r'ا{2,}', 'ا', s)
    s = re.sub(r'\s+', ' ', s)
    return s.strip()

base = '/home/hatch/workspace/rijal_isnad'
records = []
for path in sorted(glob.glob(os.path.join(base, 'data', 'batch[0-9]*.json'))):
    bn = os.path.basename(path)
    if '_part' in bn or '_trim' in bn:
        continue
    data = json.load(open(path, encoding='utf-8'))
    if isinstance(data, dict):
        continue
    for rec in data:
        if not isinstance(rec, dict):
            continue
        num = rec.get('n')
        for field in ('name', 'full'):
            v = rec.get(field)
            if v:
                records.append((num, field, v, norm(v)))
print(f'loaded {len(records)} name-fields', file=sys.stderr)

def check(q):
    qn = norm(q)
    hits = []
    for num, field, raw, nn in records:
        if qn == nn or nn.startswith(qn + ' ') or qn.startswith(nn + ' '):
            hits.append((num, field, raw))
    print(f'== {q} -> {len(hits)} hits')
    for num, field, raw in hits[:10]:
        print(f'   #{num} [{field}] {raw}')

if __name__ == '__main__':
    for q in sys.argv[1:]:
        check(q)
