import json, re, sys

cand = json.load(open('../data/ahead_candidates/cand_5243_5274.json'))
full = cand.get('full_lists', {})

def clean(seg):
    seg = re.sub(r'\[\s*ص\s*:[^\]]*\]', ' ', seg)
    seg = re.sub(r'\(([^)]*)\)', ' ', seg)  # symbols
    return seg

def split_names(seg):
    seg = clean(seg)
    parts = re.split(r'،', seg)
    out = []
    for p in parts:
        p = p.strip().strip('.').strip()
        p = re.sub(r'^و\s*', '', p)
        p = re.sub(r'\s+', ' ', p)
        if p: out.append(p)
    return out

def live_lists(iw):
    txt = open(f'iw{iw}_body.txt', encoding='utf-8').read()
    m1 = re.search(r'(?:روى عن|يروي عن|يروى عن)\s*:(.*?)(?=(?:روى عنه|يروي عنه|يروى عنه)\s*:|$)', txt, re.S)
    sh = split_names(m1.group(1)) if m1 else None
    m2 = re.search(r'(?:روى عنه|يروي عنه|يروى عنه)\s*:(.*?)(?=\sقال\s|\sذكره\s|\sروى له\s|\sأخبرنا\s|$)', txt, re.S)
    ta = split_names(m2.group(1)) if m2 else None
    return sh, ta

def norm(n):
    n = re.sub(r'[ً-ٰٟ]', '', n)
    n = n.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ة','ه').replace('ى','ي')
    return re.sub(r'\s+',' ',n).strip()

def tokenset(n):
    return set(norm(n).split())

def match(a, blist):
    # a matches b if token sets share the distinctive tokens (subset either way on >=2 tokens, or exact)
    ta = tokenset(a)
    for b in blist:
        tb = tokenset(b)
        if ta == tb: return True
        if len(ta)>=2 and len(tb)>=2 and (ta <= tb or tb <= ta): return True
        if len(ta & tb) >= 2 and (ta <= tb | {'بن'} or tb <= ta | {'بن'}): return True
    return False

recs = {r['entry']: r for r in cand['records']}
for x in cand['deferred']:
    recs[x['entry']] = x

for entry in sorted(recs):
    r = recs[entry]
    iw = r['iw']
    sh_live, ta_live = live_lists(iw)
    src = full.get(str(entry)) or full.get(entry)
    if src:
        sh_st = [x['name'] for x in src['shuyukh']]; ta_st = [x['name'] for x in src['talamid']]
        srcname = 'FULL'
    else:
        sh_st = [x['name'] for x in r['shuyukh']]; ta_st = [x['name'] for x in r['talamid']]
        srcname = 'BOX'
    print(f"== entry {entry} IW {iw} ({srcname}) ==")
    if sh_live is None: print('  LIVE shuyukh: NONE FOUND')
    else:
        miss = [n for n in sh_live if not match(n, sh_st)]
        extra = [n for n in sh_st if not match(n, sh_live)]
        print(f'  shuyukh live={len(sh_live)} staged={len(sh_st)} live-not-in-staged={miss} staged-not-in-live={extra}')
    if ta_live is None: print('  LIVE talamid: NONE FOUND')
    else:
        miss = [n for n in ta_live if not match(n, ta_st)]
        extra = [n for n in ta_st if not match(n, ta_live)]
        print(f'  talamid live={len(ta_live)} staged={len(ta_st)} live-not-in-staged={miss} staged-not-in-live={extra}')
