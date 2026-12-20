import urllib.request, ssl, sys, re
url = 'https://www.islamweb.net/ar/library/content/1001/5677'
req = urllib.request.Request(url, headers={
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept-Language': 'ar,en;q=0.8',
})
try:
    with urllib.request.urlopen(req, timeout=60) as r:
        html = r.read().decode('utf-8', 'replace')
    print('LEN', len(html))
    open('iw5677.html','w').write(html)
    print('captcha?', 'recaptcha' in html.lower() or 'g-recaptcha' in html.lower())
except Exception as e:
    print('ERR', e)
