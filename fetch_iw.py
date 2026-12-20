#!/usr/bin/env python3
"""Fetch Islamweb library content/1001 pages via urllib + browser UA. Saves raw HTML + extracted text."""
import sys, os, time, urllib.request, urllib.error, re, html

OUT = os.path.expanduser('~/workspace/rijal_isnad/iw_5275')
os.makedirs(OUT, exist_ok=True)

UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')

def fetch(page):
    url = f'https://www.islamweb.net/ar/library/content/1001/{page}'
    req = urllib.request.Request(url, headers={
        'User-Agent': UA,
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'ar,en;q=0.8',
    })
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    return data.decode('utf-8', errors='replace')

def to_text(h):
    h = re.sub(r'(?is)<script.*?</script>', ' ', h)
    h = re.sub(r'(?is)<style.*?</style>', ' ', h)
    h = re.sub(r'(?i)<br\s*/?>', '\n', h)
    h = re.sub(r'(?i)</p>', '\n', h)
    h = re.sub(r'(?i)</div>', '\n', h)
    h = re.sub(r'(?s)<[^>]+>', ' ', h)
    t = html.unescape(h)
    t = re.sub(r'[ \t]+', ' ', t)
    t = re.sub(r'\n\s*\n+', '\n', t)
    return t.strip()

if __name__ == '__main__':
    pages = [int(x) for x in sys.argv[1:]]
    for p in pages:
        hp = os.path.join(OUT, f'{p}.html')
        tp = os.path.join(OUT, f'{p}.txt')
        if os.path.exists(tp) and os.path.getsize(tp) > 500:
            print(p, 'cached')
            continue
        try:
            h = fetch(p)
        except Exception as e:
            print(p, 'FETCH ERROR', e)
            continue
        open(hp, 'w', encoding='utf-8').write(h)
        t = to_text(h)
        open(tp, 'w', encoding='utf-8').write(t)
        wall = 'reCAPTCHA' in h or 'captcha' in h.lower()[:2000]
        print(p, 'len', len(t), 'WALL?' , wall)
        time.sleep(1.0)
