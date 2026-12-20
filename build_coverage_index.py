#!/usr/bin/env python3
"""Rebuild the coverage index from data/batch*.json itself.
Normalization: ابن->بن, strip diacritics, unify hamzas/alef, strip punctuation.
Output: data/coverage_index.json {normalized_name: [n, ...]} plus name variants.
Usage: python3 build_coverage_index.py  (prints count)
Check a name: python3 build_coverage_index.py --check "الصلت بن محمد"
"""
import json, glob, re, sys, unicodedata

ROOT = '/home/hatch/workspace/rijal_isnad'

def norm(s):
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = s.replace('ابن', 'بن').replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا')
    s = s.replace('ة', 'ه').replace('ى', 'ي')
    s = re.sub(r'[^\w\s]', ' ', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s

def variants(full):
    """Full name -> candidate keys: full, short (first+last), kunya-free, laqab forms."""
    n = norm(full)
    toks = n.split()
    out = {n}
    if len(toks) >= 2:
        out.add(' '.join([toks[0], toks[-1]]))
    # drop leading 'بن X' chains progressively: keep first token + each suffix
    return out

def build():
    idx = {}
    total = 0
    for f in sorted(glob.glob(f'{ROOT}/data/batch*.json')):
        if '_part' in f or '_full' in f or '_trim_dropped' in f:
            continue
        try:
            data = json.load(open(f, encoding='utf-8'))
        except Exception:
            continue
        if isinstance(data, dict):
            data = list(data.values())
        for r in data:
            if not isinstance(r, dict):
                continue
            total += 1
            for key in ('name', 'full', 'kunya'):
                v = r.get(key)
                if not v or v == 'غير مذكورة':
                    continue
                for var in variants(v):
                    idx.setdefault(var, []).append(r['n'])
    json.dump(idx, open(f'{ROOT}/data/coverage_index.json', 'w', encoding='utf-8'),
              ensure_ascii=False)
    return total, len(idx)

if __name__ == '__main__':
    total, keys = build()
    print(f'coverage index: {total} narrators, {keys} normalized keys')
    if len(sys.argv) > 2 and sys.argv[1] == '--check':
        idx = json.load(open(f'{ROOT}/data/coverage_index.json', encoding='utf-8'))
        q = norm(sys.argv[2])
        print('query norm:', q)
        print('exact:', idx.get(q))
        qt = q.split()
        def subseq(a, b):
            # is a a contiguous subsequence of b?
            for i in range(len(b) - len(a) + 1):
                if b[i:i+len(a)] == a:
                    return True
            return False
        hits = []
        for k, v in idx.items():
            kt = k.split()
            if subseq(qt, kt) or subseq(kt, qt):
                hits.append((k, v))
        for h in hits[:15]:
            print('subseq:', h)
