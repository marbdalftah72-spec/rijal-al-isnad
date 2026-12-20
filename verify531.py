# -*- coding: utf-8 -*-
# Independent verification of batch 531 final (coordinator).
# Entries 8783-8826 = 44 = 10 new (8566-8575) + 27 deferred 338-364
# + 7 covered/repeated (8796<-8497, 8798<-8567, 8799<-8534, 8806 wives,
# 8807<-319, 8824 dup deferred 346, 8825 dup deferred 338). No batch 532.
# Breaks 456-2738 (2283, unchanged). Deferrals 334/338 -> 361/365.
# SELF-EXCLUSION: EXPECTED_531 below + universe exclusion of batch531 in step 6.
# (528 in parallel work, untouched; not assembled in data at verification.)
import json, re, glob, os, unicodedata, hashlib
from PIL import Image, ImageDraw, ImageFont
root = os.path.expanduser('~/workspace/rijal_isnad')
trimmed = json.load(open(f'{root}/data/batch531.json', encoding='utf-8'))
full = json.load(open(f'{root}/data/full_lists_archive/batch531_full.json', encoding='utf-8'))
EXPECTED_531 = list(range(8566, 8576))
assert [r['n'] for r in trimmed] == EXPECTED_531
assert [r['n'] for r in full] == EXPECTED_531
MAP = {8566:(8783,8034,11477,683,749,3443),8567:(8784,8035,11479,683,749,3444),
8568:(8785,8036,11480,683,749,3444),8569:(8786,8037,11482,683,749,3445),
8570:(8816,8038,11492,687,778,3454),8571:(8817,8039,11493,687,778,3454),
8572:(8818,8040,11494,687,778,3454),8573:(8819,8042,11498,687,777,3456),
8574:(8820,8043,11499,687,777,3456),8575:(8821,8044,11500,687,777,3456)}

# 1) Visible-field scan (both files); brackets/colon/parens only if documented full
BAD = re.compile(r'[A-Za-z]|\+|\u2014|:|\(|\)|\ufdfa|/|\ufffd|\[|\]|=|#')
BRACKET_OK = set(); COLON_OK = set(); PAREN_OK = set()
def scan(obj, path, top, n):
    bad = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in ('status','gauge','hi','n'): continue
            bad += scan(v, f'{path}.{k}', top, obj.get('n', n))
    elif isinstance(obj, list):
        for i, v in enumerate(obj): bad += scan(v, f'{path}[{i}]', top, n)
    elif isinstance(obj, str):
        for m in BAD.finditer(obj):
            ch = m.group(0); field = path.rsplit('.',1)[-1].split('[')[0]
            if ch in '[]' and (top,n,field) in BRACKET_OK: continue
            if ch == ':' and (top,n,field) in COLON_OK: continue
            if ch in '()' and (top,n,field) in PAREN_OK: continue
            bad.append((path, repr(ch), obj[:80]))
    return bad
b1 = scan(trimmed,'trimmed','trimmed',None); b2 = scan(full,'full','full',None)
print('visible-field scan trimmed:', len(b1), b1[:5])
print('visible-field scan full:', len(b2), b2[:5])
assert not b1 and not b2

# 2) Chain-title widths (<1460 px) + center-node truncation via render wrap()
im = Image.new('RGB',(10,10)); d = ImageDraw.Draw(im)
font = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoKufiArabic-Bold.ttf',24)
widths = [(d.textlength('أشهر سلسلة يمر بها ـ '+r['chain_title'],font=font,direction='rtl',language='ar'),r['n']) for r in trimmed]
print('max chain-title width:', max(widths), '(limit 1460)')
WIDTH_OK = set()
over = [(w,n) for w,n in widths if w >= 1460 and n not in WIDTH_OK]
assert not over, over
import importlib.util
spec = importlib.util.spec_from_file_location('render', f'{root}/src/render.py')
# render.py main guard: only import helpers if safe; inspect wrap via exec of defs is
# avoided -- replicate wrap() exactly from src/render.py lines (read below at runtime).
src = open(f'{root}/src/render.py',encoding='utf-8').read()
m = re.search(r'\ndef wrap\(.*?\n(?=\ndef |\nclass )', src, re.S)
assert m, 'wrap not found'
ns = {}
exec("import unicodedata\n" + m.group(0), ns)
wrap = ns['wrap']
# KUFI_B(42) equivalent font for center node
try:
    kufi = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoKufiArabic-Bold.ttf',42)
except Exception:
    kufi = font
trunc = []
for r in trimmed:
    lines = wrap(d, r['name'], kufi, 272)
    if len(lines) > 2: trunc.append((r['n'], lines))
print('center-node truncated (wrap>2 lines):', [n for n,_ in trunc], 'of 10')

# 3) hi + gauge + alerts + box caps + chain ends in boxes
for r in trimmed:
    assert r['chain'][r['hi']] == r['name'], r['n']
    assert r['gauge'] == 0 and len(r['alerts']) == 5
    assert len(r['shuyukh']) <= 6 and len(r['talamid']) <= 6
    assert r['alerts'][0]['name'] == 'ترقيم تراجم المزي والتقريب'
    assert r['alerts'][-1]['name'] == 'وفيات الصناديق'
    box = {x['name'] for x in r['shuyukh']+r['talamid']}
    for c in r['chain']:
        assert c == r['name'] or c in box, (r['n'], c)
print('hi/gauge/alerts/boxes/chain-ends OK for all 10')

# 4) Full lists = boxes (no trim); dropped documented (none)
for t, f in zip(trimmed, full):
    assert [x['name'] for x in t['shuyukh']] == [x['name'] for x in f['shuyukh']]
    assert [x['name'] for x in t['talamid']] == [x['name'] for x in f['talamid']]
print('trim: full=box, dropped 0')

# 5) Numbering alerts: arithmetic, tokens, breaks span, history identical
notes = []
for r in trimmed:
    entry, tk, iw, sh, off, iwoff = MAP[r['n']]
    assert entry - off == tk and tk + iwoff == iw
    note = r['alerts'][0]['note']; notes.append(note)
    for tok in (str(entry),str(tk),str(iw),str(sh),str(off),str(iwoff),
                '334','338','361','365','8783','8826','8575','فلا دفعة 532'):
        assert tok in note, (r['n'], tok)
    assert '=' not in note and '#' not in note and 'يساوي' in note or 'تساوي' in note
    br = [int(x) for x in re.findall(r'الكسر (\d+) صفحة إسلام ويب', note)]
    assert br == [2726,2727] + list(range(456,2739)), (r['n'], len(br))
def hist(note):
    s = note.find('وكان في أول الدفعة 417'); e = note.find('الكسر 456')
    assert s >= 0 and e > s; return note[s:e]
assert len({hist(n) for n in notes}) == 1
print('numbering alerts OK: 2283 breaks + 2 history phrases each; HISTORY identical in all 10')

# 6) Coverage universe (parts first, mains overwrite; exclude batch531 itself)
def norm(s, hamza=False):
    s = unicodedata.normalize('NFKD', s or '')
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r'[ً-ٰٟ]','',s)
    s = s.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ة','ه').replace('ى','ي')
    s = s.replace('بن','ابن')
    if hamza: s = s.replace('ؤ','و').replace('ئ','ي').replace('ء','')
    return re.sub(r'[^\w\s]',' ',s).split()
def subseq(a,b):
    it = iter(b); return all(any(x==y for y in it) for x in a)
files = sorted(glob.glob(f'{root}/data/batch*.json'),
               key=lambda f:(0 if '_part' in os.path.basename(f) else 1, f))
recs = {}
for f in files:
    base = os.path.basename(f)
    if '_full' in base or 'trim' in base or 'pre_audit' in base: continue
    if base == 'batch531.json': continue  # SELF-EXCLUSION site 2
    data = json.load(open(f,encoding='utf-8'))
    if not isinstance(data, list): continue
    for r in data:
        if isinstance(r,dict) and r.get('name') and isinstance(r.get('n'),int):
            recs[r['n']] = (r['name'], r.get('full',''), base)
print('coverage universe (excl 531):', len(recs))
assert 8565 in recs and 8566 not in recs
flags = []
for r in trimmed:
    nt = [t for t in norm(r['name']) if t != 'ابن']
    ft = norm(r['full'])
    for n,(name,fulltxt,base) in recs.items():
        rt = norm(name); rft = norm(fulltxt)
        if subseq(nt,rt) or subseq(nt,rft) or subseq([t for t in rt if t!='ابن'],ft):
            # exact same-name duplicates are the hard failure; relatives flagged
            if norm(name) == norm(r['name']):
                flags.append(('DUP',r['n'],n,name,base))
print('exact-name duplicates vs universe:', flags)
assert not flags

# 7) full/rank/tabaqa vs live Taqrib entries + live TK heads
entries = {int(k):v for k,v in json.load(open(f'{root}/tmp/531/entries531.json',encoding='utf-8')).items()}
bodies = json.load(open(f'{root}/tmp/531/live531/bodies531.json',encoding='utf-8'))
def strip_diac(t):
    t = unicodedata.normalize('NFKD', t or '')
    t = ''.join(c for c in t if not unicodedata.combining(c))
    return re.sub(r'\s+',' ',re.sub(r'[ً-ٰٟ]','',t)).strip()
for r in trimmed:
    entry, tk, iw, sh, off, iwoff = MAP[r['n']]
    proper = entries[entry][0].split('[]')[0].strip()
    assert entries[entry][1] == sh, (r['n'], entries[entry][1], sh)
    assert strip_diac(r['full']) == strip_diac(proper), (r['n'], r['full'], proper)
    head = bodies[str(iw)]
    assert re.search(r'(?m)^(?:\[ ص: \d+ \] )?%d -' % tk, head), (r['n'], head[:80])
print('all 10 records vs live bodies heads + live Taqrib entries OK')
# last book checks
assert 'آخر الكتاب' in open(f'{root}/tmp/531/live531/sh_688.txt',encoding='utf-8').read()
assert bodies['11501'].startswith('8045') and 'آخر الكتاب' in bodies['11501']
print('end of both books confirmed live (8826 / TK8045 IW11501)')

# 8) Expected fields + counts
EXPECTED_FIELDS = {
8566:('ابنة الحارث بن عامر بن نوفل','صحابية','غير مذكورة',(0,1)),
8567:('ابنة حمزة بن عبد المطلب','صحابية','غير مذكورة',(0,1)),
8568:('ابنة زيد بن ثابت','غير مذكورة','غير مذكورة',(0,0)),
8569:('ابنة محيصة بن مسعود','لا تعرف','الثالثة',(1,1)),
8570:('امرأة من بني غفار','صحابية','غير مذكورة',(1,1)),
8571:('امرأة رأت النبي يسعى','غير مذكورة','غير مذكورة',(1,1)),
8572:('الأسلمية','لا تعرف','الثالثة',(1,1)),
8573:('بعض أزواج النبي','غير مذكورة','غير مذكورة',(1,1)),
8574:('جدة أم الحسن عمة غبطة','لا أعرف الجدة','الثالثة',(1,1)),
8575:('أم أم حكيم بنت أسيد','لا أعرف أمها','الثالثة',(1,1))}
for r in trimmed:
    name,rank,tab,rel = EXPECTED_FIELDS[r['n']]
    assert (r['name'],r['rank'],r['tabaqa']) == (name,rank,tab), r['n']
    assert (len(r['shuyukh']),len(r['talamid'])) == rel, r['n']
    assert r['death'] == 'غير مذكورة', r['n']
JARH_LIT=[]; JARH_FORM=[]; HADITH_TEXT=[8567,8569,8570,8571,8573]; HADITH_TOPIC=[8566,8572]
for r in trimmed:
    if r['n'] not in JARH_LIT+JARH_FORM: assert r['jarh'].startswith('غير مذكور'), r['n']
    if r['n'] not in HADITH_TEXT+HADITH_TOPIC: assert r['hadith'].startswith('لم يرد'), (r['n'],r['hadith'][:60])
assert (sum(len(r['shuyukh']) for r in full),sum(len(r['talamid']) for r in full)) == (7,9)
assert (sum(len(r['shuyukh']) for r in trimmed),sum(len(r['talamid']) for r in trimmed)) == (7,9)
assert sum(len(r['alerts']) for r in trimmed) == 50
print('counts OK: jarh (0,0,10) hadith (5,2,3) deaths (0,0,10) relations full (7,9) box (7,9) alerts 50')
print('batch531 md5', hashlib.md5(open(f'{root}/data/batch531.json','rb').read()).hexdigest())
print('batch 531 verification: ALL CHECKS PASSED (10 narrators 8566-8575, entries 8783-8826, final batch)')
