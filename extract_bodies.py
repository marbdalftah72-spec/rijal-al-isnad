#!/usr/bin/env python3
"""Extract the undiacritized TK tarjama body from each fetched page text."""
import os, re, json

OUT = os.path.expanduser('~/workspace/rijal_isnad/iw_5275')

def clean(t):
    t = re.sub(r'nindex\.php\?page=showalam&ids=\d+', '', t)
    t = re.sub(r'\s+([،.:؛؟»])', r'\1', t)
    t = re.sub(r'([«])\s+', r'\1', t)
    t = re.sub(r'[ \t]+', ' ', t)
    return t.strip()

def body_of(page):
    lines = open(os.path.join(OUT, f'{page}.txt'), encoding='utf-8').read().split('\n')
    # find head line: starts with digits then ' - '
    start = None
    for i, ln in enumerate(lines):
        if re.match(r'^\s*\d+\s+-\s+', ln) and start is None:
            start = i
            headnum = re.match(r'^\s*(\d+)\s+-', ln).group(1)
            break
    if start is None:
        return None, None
    body = []
    for ln in lines[start:]:
        s = ln.strip()
        if s.startswith('var href'):
            break
        # diacritized duplicate head: same number, contains harakat (ً ُ ِ ّ)
        if body and re.match(r'^\s*\d+\s+-\s+', s) and any(c in s for c in 'ًٌٍَُِّْ'):
            break
        if s:
            body.append(clean(s))
    return headnum, '\n'.join(body)

if __name__ == '__main__':
    result = {}
    for p in range(5710, 5744):
        hn, b = body_of(p)
        result[p] = {'headnum': hn, 'body': b}
        print(f'===== IW {p} (head {hn}) =====')
        print(b if b else 'NO BODY FOUND')
        print()
    json.dump(result, open(os.path.join(OUT, 'bodies.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
