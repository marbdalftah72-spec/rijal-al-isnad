import urllib.request, re, html as ihtml, time, os, json

UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
      'Accept-Language': 'ar,en;q=0.8'}

def fetch(iw):
    url = f'https://www.islamweb.net/ar/library/content/1001/{iw}'
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode('utf-8', 'replace')

def extract_lines(h):
    h = re.sub(r'<script.*?</script>', ' ', h, flags=re.S)
    h = re.sub(r'<style.*?</style>', ' ', h, flags=re.S)
    t = re.sub(r'<[^>]+>', '\n', h)
    t = ihtml.unescape(t)
    return [ln.strip() for ln in t.split('\n') if ln.strip()]

def body_lines(lines):
    # find head lines: "NNNN - ..." (tarjama number)
    starts = [i for i, ln in enumerate(lines) if re.match(r'^\d+\s*-\s', ln)]
    if not starts:
        return None
    s = starts[0]
    e = starts[1] if len(starts) > 1 else len(lines)
    body = [ln for ln in lines[s:e] if not ln.startswith('nindex.php')]
    return body

results = {}
for iw in range(5677, 5710):
    fn = f'iw{iw}.html'
    if os.path.exists(fn) and os.path.getsize(fn) > 50000:
        h = open(fn, encoding='utf-8').read()
        status = 'cached'
    else:
        try:
            h = fetch(iw)
            open(fn, 'w', encoding='utf-8').write(h)
            status = 'fetched'
            time.sleep(1.0)
        except Exception as ex:
            print(iw, 'ERROR', ex); results[iw] = 'ERROR'; continue
    cap = ('recaptcha' in h.lower())
    lines = extract_lines(h)
    body = body_lines(lines)
    if body is None:
        print(iw, status, 'NO BODY HEAD FOUND, captcha=', cap, 'title:', lines[0][:80] if lines else '')
        results[iw] = 'NOBODY'
        continue
    txt = ' '.join(body)
    open(f'iw{iw}_body.txt', 'w', encoding='utf-8').write(txt)
    results[iw] = 'OK'
    print(iw, status, 'captcha=', cap, '| head:', body[0][:110])
json.dump(results, open('fetch_status.json','w'))
print('DONE', results)
