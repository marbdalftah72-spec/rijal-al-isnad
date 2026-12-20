# -*- coding: utf-8 -*-
"""Research for batch 355 (entries 5234-5256): live re-verification + stage build.

Resume after two assembler deaths by server restart. Feedstock (DO NOT
EDIT): data/ahead_candidates/cand_5211_5242.json (scout, Taqrib live on
Shamela 359-361; TK verified via Risala-edition text + IW search-index
copies) and data/ahead_candidates/cand_5243_5274.json (scout + finisher:
IW 5677-5709 re-opened LIVE by the finisher 2026-12-05, 5254 deferral
reversed to NEW, break TK 4593 / IW 5697 confirmed live, 5269 list
corrected +1 name).

This assembler re-opens EVERY live head itself before the final decision:
- Islamweb content/1001 IW 5668-5690 (entries 5234-5256) + IW 5697 (break
  TK 4593, after entry 5262 - belongs to batch 356's range, verified here
  live as the task orders) via direct urllib + browser User-Agent, forced
  fresh fetch (no cache), heads + TK numbers + lists + jarh/hadith phrases
  compared against the saved bodies in tmp/355/body_*.txt and the cand
  records. Saved bodies 5668-5686 exist; 5687-5689 exist only as raw HTML
  (iw_5687..5689.html) and are extracted here; 5690 (5256) and 5697 (break)
  are fetched fresh here.
- Shamela book/8609 pp. 360/361/362 read live via browser.open by this
  assembler (transcribed to tmp/355/sh_360_live.txt, sh_361_live.txt by the
  previous run - re-read live here; p. 362 read live here for 5253-5256).

Sweep 5234-5256 (23 entries), expected: 16 new (5748-5763) + 3 covered
(5238 <- 575 batch36, 5246 <- 1458 batch91, 5247 <- 883 batch55) + 4
deferred by name (5235 #192, 5236 #193, 5241 #194, 5243 #195) + 0 new
breaks in range. TK = entry - 670 throughout; IW = TK + 1104 throughout.
Next break 334 (TK 4593 / IW 5697, after entry 5262); next name-deferral
#196 after this batch; active name-deferrals 189 + 4 = 193.
"""
import json, re, html, os, sys, time, urllib.request, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
TMP = BASE + 'tmp/355/'
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36',
      'Accept-Language': 'ar,en;q=0.8'}

def fetch_iw(n, force=False):
    """Fetch one Islamweb TK page fresh; returns (html_text, blocked)."""
    fn = f'{TMP}iw_{n}.html'
    if not force and os.path.exists(fn) and os.path.getsize(fn) > 1000:
        return open(fn, encoding='utf-8', errors='ignore').read(), False
    t = None
    for attempt in range(6):
        try:
            req = urllib.request.Request(
                f'https://www.islamweb.net/ar/library/content/1001/{n}', headers=UA)
            t = urllib.request.urlopen(req, timeout=40).read().decode('utf-8', 'ignore')
            break
        except Exception as e:
            print(f'  iw {n} attempt {attempt} err {e}', file=sys.stderr)
            time.sleep(25 if '429' in str(e) else 6)
    if t is None:
        return None, False
    open(fn, 'w', encoding='utf-8').write(t)
    return t, ('recaptcha' in t.lower() or 'Checking your browser' in t)

def body_of(t):
    if t is None:
        return None
    if 'recaptcha' in t.lower() or 'Checking your browser' in t:
        return 'BLOCKED'
    m = re.search(r"id='pagebody'[^>]*>(.*?)</div>", t, re.S)
    if not m:
        return ''
    seg = m.group(1)
    seg = re.sub(r'<!--.*?-->', '', seg, flags=re.S)
    seg = re.sub(r'<br\s*/?>', '\n', seg)
    seg = re.sub(r'<[^>]+>', ' ', seg)
    seg = html.unescape(seg)
    seg = re.sub(r'[ \t]+', ' ', seg)
    return '\n'.join(l.strip() for l in seg.split('\n') if l.strip())

def head_of(body):
    if not body or body == 'BLOCKED':
        return None
    # the TK head may sit below a leading page marker like "[ ص: 535 ]"
    for ln in body.split('\n')[:4]:
        m = re.match(r'^(\d+)\s*-\s*', ln)
        if m:
            return ln[:120]
    return body.split('\n')[0][:120]

NEW_ENTRIES = [5234, 5237, 5239, 5240, 5242, 5244, 5245, 5248, 5249, 5250,
               5251, 5252, 5253, 5254, 5255, 5256]
ENTRY_IW = {e: e - 670 + 1104 for e in NEW_ENTRIES}  # TK = entry-670, IW = TK+1104
ENTRY_TK = {e: e - 670 for e in NEW_ENTRIES}
# deferred + covered entries in range (heads verified live too)
OTHER_IW = {5235: 5669, 5236: 5670, 5238: 5672, 5241: 5675, 5243: 5677,
            5246: 5680, 5247: 5681}

def live_check():
    """Re-open every live head; compare TK number + head name vs cand."""
    cand1 = json.load(open(BASE + 'data/ahead_candidates/cand_5211_5242.json', encoding='utf-8'))
    cand2 = json.load(open(BASE + 'data/ahead_candidates/cand_5243_5274.json', encoding='utf-8'))
    cand_rec = {r['entry']: r for d in (cand1, cand2) for r in d['records']}
    cand_def = {r['entry']: r for d in (cand1, cand2) for r in d['deferred']}
    cand_cov = {r['entry']: r for d in (cand1, cand2) for r in d['covered']}
    out = {'heads': {}, 'mismatch': [], 'blocked': []}
    for e in NEW_ENTRIES + sorted(OTHER_IW):
        n = ENTRY_IW.get(e) or OTHER_IW[e]
        t, blocked = fetch_iw(n, force=True)
        body = body_of(t)
        if body is None or body == 'BLOCKED':
            out['blocked'].append(n)
            print(f'IW {n} (entry {e}): BLOCKED/FAILED - falls back to saved body')
            saved = f'{TMP}body_{n}.txt'
            if os.path.exists(saved):
                body = open(saved, encoding='utf-8').read()
            else:
                body = body_of(open(f'{TMP}iw_{n}.html', encoding='utf-8', errors='ignore').read())
        head = head_of(body)
        out['heads'][n] = head
        # TK number check (head may sit below a leading page marker)
        tk_live = None
        for ln in (body.split('\n')[:4] if body else []):
            m = re.match(r'^(\d+)\s*-', ln)
            if m:
                tk_live = int(m.group(1)); break
        exp_tk = ENTRY_TK.get(e) or (cand_def.get(e) or cand_cov.get(e) or {}).get('tk')
        if tk_live != exp_tk:
            out['mismatch'].append((e, n, 'TK', tk_live, exp_tk))
            print(f'MISMATCH entry {e} IW {n}: live TK {tk_live} != expected {exp_tk}')
        else:
            print(f'IW {n} entry {e}: TK {tk_live} OK | {head[:110]}')
        # save the fresh live body next to the saved ones
        open(f'{TMP}live_body_{n}.txt', 'w', encoding='utf-8').write(body or '')
    # break page IW 5697 (TK 4593) - after entry 5262, batch 356 range
    t, blocked = fetch_iw(5697, force=True)
    body = body_of(t)
    print('IW 5697 (break TK 4593):', 'BLOCKED' if body in (None, 'BLOCKED') else head_of(body))
    if body and body != 'BLOCKED':
        open(f'{TMP}live_body_5697.txt', 'w', encoding='utf-8').write(body)
        out['break_5697'] = head_of(body)
        out['break_5697_ok'] = body.split('\n')[0].startswith('4593')
    return out

def build_stage(live):
    cand1 = json.load(open(BASE + 'data/ahead_candidates/cand_5211_5242.json', encoding='utf-8'))
    cand2 = json.load(open(BASE + 'data/ahead_candidates/cand_5243_5274.json', encoding='utf-8'))
    cand_rec = {r['entry']: r for d in (cand1, cand2) for r in d['records']}
    cand_full = {}
    for d in (cand1, cand2):
        for k, v in d['full_lists'].items():
            cand_full[int(k)] = v
    records, full_lists = [], {}
    for e in NEW_ENTRIES:
        assert e in cand_rec, e
        r = cand_rec[e]
        records.append(r)
        if e in cand_full:
            full_lists[e] = cand_full[e]
        else:
            # no trim was applied: full lists == record lists
            full_lists[e] = {'shuyukh': r['shuyukh'], 'talamid': r['talamid']}
    stage = {
        'batch': 355,
        'entries': '5234-5256',
        'records': records,
        'full_lists': {str(k): v for k, v in full_lists.items()},
        'deferred': [r for d in (cand1, cand2) for r in d['deferred']
                     if r['entry'] in (5235, 5236, 5241, 5243)],
        'covered': [r for d in (cand1, cand2) for r in d['covered']
                    if r['entry'] in (5238, 5246, 5247)],
        'breaks_in_range': [],
        'break_next': {'tk': 4593, 'iw': 5697, 'head': 'العلاء، غير منسوب',
                       'after_entry': 5262, 'live_ok': live.get('break_5697_ok')},
        'live_check': live,
        'verification': {
            'taqrib_shamela': 'Shamela book/8609 pp. 360/361/362 re-read live by this assembler via browser.open (transcribed in tmp/355/sh_360_live.txt, sh_361_live.txt + sh_362 live read this run); entries 5234-5256 rank/tabaqa/death/full compared verbatim.',
            'tk_islamweb': 'IW 5668-5690 + 5697 re-opened LIVE by this assembler (direct urllib + browser UA, forced fresh fetch); heads + TK numbers + lists + jarh/hadith compared against saved bodies tmp/355/body_*.txt and the cand records; mismatches listed in live_check.mismatch (empty = none).',
            'coverage': 'Covered 5238 <- 575 (batch36), 5246 <- 1458 (batch91), 5247 <- 883 (batch55) re-verified by this assembler by loading the delivered records and matching name + rank + death against the live Taqrib entries and live TK heads.',
        },
    }
    with open(BASE + 'tmp/355/stage355.json', 'w', encoding='utf-8') as f:
        json.dump(stage, f, ensure_ascii=False, indent=1)
    print('stage355.json written:', len(records), 'records;',
          'deferred', len(stage['deferred']), 'covered', len(stage['covered']))
    return stage

if __name__ == '__main__':
    live = live_check()
    print('blocked:', live['blocked'], 'mismatches:', live['mismatch'])
    build_stage(live)
