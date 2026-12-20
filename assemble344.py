# -*- coding: utf-8 -*-
"""Assemble batch 344 from the race-feed cand_4992_5023.json ONLY (entries
4992-5013). 16 new narrators (5572-5587) = Taqrib entries 4992, 4993, 4995,
4996, 4997, 4998, 4999, 5000, 5001, 5002, 5005, 5006, 5007, 5010, 5012, 5013
in entry order; in range 4992-5013 (22 entries): 4 covered (4994 عمرو بن
تغلب <- 402 batch25_partC, 5004 عمرو بن الحارث بن يعقوب <- 931
batch58_partA, 5008 عمرو بن حريث <- 491 batch31_partA, 5011 عمرو بن حزم
<- 401 batch25_partB - ALL FOUR verified by the assembler directly in
their batch files: name + rank + tabaqa + death match the cand coverage
block) + 2 deferred by name (#179 عمرو بن الحارث الثقفي 5003, #180 عمرو
بن حريث المصري 5009 - no TK tarjama at all, [تمييز] basis confirmed live
in the cand file) + 3 new breaks (307 IW 5411 wahm after 4995, 308 IW 5414
referral after 4997, 309 IW 5417 wahm after 4999 - all pure wahm/referral
pages, no TK number); next break 310; next name-deferral #181. Resume
batch 345 from entry 5014.
LIVE-NUMBERS MAP (task brief + cand file, cross-checked programmatically
by the assembler this run: every cand record's numbering alert parsed and
matched the map exactly, tmp/check344_pre.py; the cand file is
ASSEMBLY-FINAL - Taqrib verified live on Shamela book 8609 pp. 345-347 by
the preparer and Islamweb IW 5407-5439 re-opened live by the TK finisher
on 2026-12-05 via direct urllib fetch with a browser User-Agent, no
reCAPTCHA; the 3 break pages and the 5 deferral heads [تمييز] read live
and matched their recorded texts verbatim): TK = entry - 662 for entries
4992-5002, - 663 for 5005-5007 (5003 has no tarjama), - 664 for 5010-5013
(5009 has no tarjama); IW = TK + 1077 for entries 4992-4995, + 1078 for
4996-4997 (wahm 5411), + 1079 for 4998-4999 (referral 5414), + 1080 for
5000-5013 (wahm 5417). Shamela 345 for entries 4992-5005, 346 for
5006-5013. NOTE: this cand slice carries NO tk/iw/shamela keys on its
records (unlike the 4960 slice) - the numbering alert note carries the
numbers, and the pre-check parses the note itself.
DECISIONS (assembler):
(a) NORM FILE GOVERNS (batches 337-343 lesson) + FOUR `full` CORRECTIONS:
the assembler re-checked every `full` against tmp/taqrib_norm.txt with
the verify341 parser (tmp/check344_full.py): 12 match, 4 FAIL - and the
assembler re-opened Shamela book 8609 pp. 345-346 LIVE this run
(2026-12-05 15:28-15:29 UTC, browser text fetch) and the live text
CONFIRMS the norm dump in all four cases, so the cand `full` fields were
wrong, not the norm: 4992 «البصري» -> «بصري» (live: «العامري بصري»)،
4995 «ومائة» dropped (live: «مات سنة اثنتين وسبعين د فق»)، 4997
«الشامي» -> «شامي» (live: «اللخمي شامي»)، 5012 «ومائتين» dropped
(live: «مات بعد الثلاثين ق»). The four FULL_FIX entries below apply
these; the `death` fields are UNTOUCHED (TK-sourced, live-verified:
4995 ت 172 هـ، 5012 بعد 230 هـ) and the `name` fields keep their
book-form nisbas («البصري»/«الشامي») - only the Taqrib-quoting `full`
is corrected. After the fix the parser passes 16/16.
(b) CAND RECORDS RE-VERIFIED, NOT MERELY TRUSTED: the assembler checked
every cand numbering alert against the brief map (tmp/check344_pre.py) -
all 16 match exactly; checked every record list is within its full_lists
and every dropped name is documented by name in the record's own cut
wording; checked chain heads/tails are in the trimmed boxes (same-person
matcher) except 5582's chain tail يعقوب بن سفيان الفسوي, who is the
talamid box's يعقوب بن سفيان الفارسي under his other nisba (same man,
d. 277, author of al-Ma'rifa - documented in the audit, no verify
exemption needed since he is absent from the full lists under that
nisba form); checked the only non-thabit relation (5002's mukhtalaf
shaykha زينب امرأة عبد الله بن مسعود) is preserved in its box. The cand
file data/ahead_candidates/cand_4992_5023.json was NOT modified - copied
from only.
(c) 5010's `full` carries verbatim Taqrib brackets «[أبو محمد]» (live
Shamela 346 confirms them, as does the norm entry, bidi-displaced
«]أبو محمد[») - data correct, cannot be sanitized; verify344.py's
BRACKET_OK excepts it (5585, full field, trimmed + archive). No colons
in any `full` in this batch, so COLON_OK stays empty.
(d) THE ONLY NON-THABIT RELATION IN THIS BATCH: 5002's mukhtalaf shaykha
زينب (see (b)) - preserved in the shuyukh box, so DROPPED_NONTHABIT_OK
stays empty in verify344.py and no trim can drop a non-thabit relation.
(e) 5002 (عمرو بن الحارث المصطلقي, Companion): his shuyukh box is
NON-EMPTY (عبد الله بن مسعود, a senior Companion, is his shaykh) - no
Companions'-rule empty box in this batch; 5017/5019 (empty shuyukh boxes)
belong to batch 345.
(f) 4992/4997/4998/5001/5005/5006/5007/5010/5013's «القائمتان» alerts
contain a colon («عند المزي: N من الشيوخ») - clean() strips it, as in
assemble342/343's cleaning.
(g) NO COUNT ERRORS: every «القائمتان» alert of an untrimmed record
matches its JSON lists exactly (checked by the assembler after assembly);
the four trimmed records' «القائمتان» alerts are replaced by the central
cut alert (assemble342 pattern) because their «قطعتا إلى ستة وستة»
wording is false on the uncut side (4993 talamid 3, 4996 shuyukh 9).
(h) FAME-FIRST trims (cand records arrive pre-trimmed; drops computed
from full_lists): 4993 (shuyukh 21->6), 4995 (23+43->6+6), 4996
(9+7->6+6), 5012 (16+33->6+6); 110 dropped, all thabit, all documented
by name in the central cut alerts.
(i) HASH-SIGN TOFU (batch 343, AGENTS.md): `#` renders as a tofu box in
alerts - numbering-note suffixes below write deferral numbers WITHOUT
`#` («المؤجل 179» style via «مؤجل بالاسم 179»), and the visible-field
scan now includes `#`.
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in alert notes («mukhtalaf», «mursal», «thabit») are
replaced with Arabic (visible-field scan forbids Latin).
"""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
CAND = BASE + 'data/ahead_candidates/cand_4992_5023.json'

NUM = {  # entry: (TK, IW, Shamela page) -- live map, brief + cand cross-check
    4992: (4330, 5407, 345), 4993: (4331, 5408, 345),
    4995: (4333, 5410, 345), 4996: (4334, 5412, 345),
    4997: (4335, 5413, 345), 4998: (4336, 5415, 345),
    4999: (4337, 5416, 345), 5000: (4338, 5418, 345),
    5001: (4339, 5419, 345), 5002: (4340, 5420, 345),
    5005: (4342, 5422, 345), 5006: (4343, 5423, 346),
    5007: (4344, 5424, 346), 5010: (4346, 5426, 346),
    5012: (4348, 5428, 346), 5013: (4349, 5429, 346),
}
OFF = {  # (TK offset, IW offset): TK = entry - 662 (4992-5002), - 663
        # (5005-5007, 5003 has no tarjama), - 664 (5010-5013, 5009 has no
        # tarjama); IW steps +1077 -> +1078 (wahm 5411) -> +1079
        # (referral 5414) -> +1080 (wahm 5417)
    4992: (662, 1077), 4993: (662, 1077), 4995: (662, 1077),
    4996: (662, 1078), 4997: (662, 1078), 4998: (662, 1079),
    4999: (662, 1079), 5000: (662, 1080), 5001: (662, 1080),
    5002: (662, 1080), 5005: (663, 1080), 5006: (663, 1080),
    5007: (663, 1080), 5010: (664, 1080), 5012: (664, 1080),
    5013: (664, 1080),
}
ORDER = [4992, 4993, 4995, 4996, 4997, 4998, 4999, 5000,
         5001, 5002, 5005, 5006, 5007, 5010, 5012, 5013]
N0 = 5572

# `full` corrections to the norm file (tmp/taqrib_norm.txt) + live Shamela
# 8609 pp. 345-346 re-opened by the assembler this run (decision (a)):
# the cand `full` fields added tokens the live Taqrib text does not have.
FULL_FIX = {
    4992: 'عمرو ابن بجدان العامري بصري تفرد عنه أبو قلابة من الثانية لا يعرف حاله ٤',
    4995: 'عمرو ابن ثابت وهو ابن أبي المقدام الكوفي مولى بكر ابن وائل ضعيف رمي بالرفض من الثامنة مات سنة اثنتين وسبعين د فق',
    4997: 'عمرو ابن جارية اللخمي شامي مقبول من السابعة عخ د ت ق',
    5012: 'عمرو ابن الحصين العقيلي البصري ثم الجزري متروك من العاشرة مات بعد الثلاثين ق',
}

NAME_FIX = {}  # no name fix - see decision (b) above

BOX_NAME_FIX = {}  # no box-name fix - lists verified against the live reads

HADITH_FIX = {}  # no hadith enrichment - every «بنصه» field quotes its matn

KEEPS = {}  # cand records arrive pre-trimmed; drops computed from full_lists

ALERTS_ADD = {}  # no added alerts - adjacent covered/deferred/break context
                 # goes in the numbering-note suffixes (decision (g))

ALERT_FIX = {}  # no alert falsified by the trim - chain heads/tails verified
                # against the trimmed boxes (decision (b))

# numbering-note suffixes (adjacent covered / deferred / break / next batch)
# NOTE: deferral numbers WITHOUT `#` (batch 343 hash-sign tofu lesson)
NOTE_SUFFIX = {
 4992: '، وقبلها المدخل 4991 مادة الدفعة 343',
 4993: '، وبعده المدخل 4994 مغطى بالسجل 402',
 4995: '، وبعدها صفحة وهم بلا رقم ترجمة في إسلام ويب 5411 وهي الكسر 307',
 4996: '، وقبلها صفحة وهم بلا رقم ترجمة في إسلام ويب 5411 وهي الكسر 307',
 4997: '، وبعدها صفحة إحالة بلا رقم ترجمة في إسلام ويب 5414 وهي الكسر 308',
 4998: '، وقبلها صفحة إحالة بلا رقم ترجمة في إسلام ويب 5414 وهي الكسر 308',
 4999: '، وبعدها صفحة وهم بلا رقم ترجمة في إسلام ويب 5417 وهي الكسر 309',
 5000: '، وقبلها صفحة وهم بلا رقم ترجمة في إسلام ويب 5417 وهي الكسر 309',
 5001: '',
 5002: '، وبعده المدخل 5003 مؤجل بالاسم 179 عمرو بن الحارث الثقفي ثم '
       'المدخل 5004 مغطى بالسجل 931',
 5005: '، وقبله المدخل 5003 مؤجل بالاسم 179 والمدخل 5004 مغطى بالسجل 931',
 5006: '',
 5007: '، وبعده المدخل 5008 مغطى بالسجل 491',
 5010: '، وقبله المدخل 5009 مؤجل بالاسم 180 والمدخل 5008 مغطى بالسجل 491',
 5012: '، وقبله المدخل 5011 مغطى بالسجل 401',
 5013: '، وبعدها المدخل 5014 مادة الدفعة 345',
}

KEYS = ['n', 'name', 'full', 'rank', 'tabaqa', 'birth', 'age', 'death', 'city',
        'kunya', 'places', 'gauge', 'hi', 'aqran', 'chain', 'chain_title',
        'jarh', 'hadith', 'alerts', 'shuyukh', 'talamid']

def B(name, death='غير مذكورة', status='thabit'):
    return {'name': name, 'death': death, 'status': status}

def clean(s, strip_colon=True):
    if not isinstance(s, str):
        return s
    if strip_colon:
        # brackets in OUR OWN text (alerts/jarh/hadith) are rephrased away:
        # they would render as tofu AND fail the visible-field scan (batch
        # 334 decision (c)); brackets in `full` are Taqrib-verbatim and are
        # kept (strip_colon=False path never reaches here)
        s = s.replace(':', '').replace('[', '').replace(']', '')
    s = (s.replace(' ـ ', '، ')
          .replace('\ufdfa', 'صلى الله عليه وسلم')
          .replace('+', ' زائد ').replace('=', 'يساوي')
          .replace('(', ' ').replace(')', ' '))
    return re.sub(r'\s+', ' ', s).strip()

def clean_deep(x, strip_colon=True):
    if isinstance(x, str):
        return clean(x, strip_colon)
    if isinstance(x, list):
        return [clean_deep(v, strip_colon) for v in x]
    if isinstance(x, dict):
        return {k: clean_deep(v, strip_colon) for k, v in x.items()}
    return x

def add_alert(rec, name, note):
    rec['alerts'].append({'name': name, 'note': note})

def norm_death(d):
    if isinstance(d, str):
        s = d.strip()
        if re.fullmatch(r'\d+ هـ', s):
            return 'ت ' + s
        if re.fullmatch(r'بعد \d+ هـ', s):
            return 'ت ' + s
        if re.fullmatch(r'\d+', s):
            return 'ت ' + s + ' هـ'
        if s == 'غير مذكورة في الترجمة':
            return 'غير مذكورة'
    return d

# relation prefixes stripped from box names (batch-328 convention)
REL_PREFIXES = ('ابن ابن أخيه ', 'ابن أخيه ', 'ابن أخيها ',
                'أبوه ', 'جده ', 'عمه ', 'خاله ', 'ابنه ')
def strip_rel(name):
    for p in REL_PREFIXES:
        if name.startswith(p):
            return name[len(p):]
    return name

def clean_box_list(lst):
    out = []
    for b in lst:
        nb = {'name': BOX_NAME_FIX.get(b['name'], b['name']),
              'death': norm_death(b.get('death', 'غير مذكورة')),
              'status': b.get('status', 'thabit')}
        nb['name'] = strip_rel(nb['name'])
        out.append(nb)
    return out

cand = json.load(open(CAND, encoding='utf-8'))
cand_rec = {r['entry']: r for r in cand['records']}
cand_full = cand['full_lists']
by_entry = {}
for e in ORDER:
    assert e in cand_rec, e
    by_entry[e] = ('cand', cand_rec[e])
missing = [e for e in ORDER if e not in by_entry]
assert not missing, missing

records, archive = [], []
for i, e in enumerate(ORDER):
    src, r = by_entry[e]
    tk, iw, sh = NUM[e]
    n = N0 + i
    # `full` keeps its colon (verbatim Taqrib); every other field is
    # cleaned as in batch 343
    rec = {}
    for k in KEYS:
        if k == 'n':
            continue
        rec[k] = clean_deep(r[k], strip_colon=(k != 'full'))
    rec['n'] = n
    rec['gauge'] = 0
    # Latin status words in alert notes -> Arabic (scan forbids Latin)
    for a in rec['alerts']:
        a['note'] = (a['note'].replace('mukhtalaf', 'مختلف فيه')
                              .replace('mursal', 'مرسلة')
                              .replace('thabit', 'ثابت'))
    # normalize bare box deaths and strip relation prefixes from box names
    for side in ('shuyukh', 'talamid'):
        for b in rec[side]:
            b['death'] = norm_death(b['death'])
            b['name'] = BOX_NAME_FIX.get(b['name'], b['name'])
            b['name'] = strip_rel(b['name'])
    # ---- assembler corrections ----
    if e in FULL_FIX:
        rec['full'] = FULL_FIX[e]
    if e in NAME_FIX:
        rec['name'] = NAME_FIX[e]
    if e in HADITH_FIX:
        rec['hadith'] = rec['hadith'] + HADITH_FIX[e]
    for a in ALERTS_ADD.get(e, []):
        add_alert(rec, a['name'], a['note'])
    for a in rec['alerts']:
        if e in ALERT_FIX and a['name'] in ALERT_FIX[e]:
            a['note'] = ALERT_FIX[e][a['name']]
    # ---- end corrections ----
    rec['jarh'] = clean(rec['jarh'])
    rec['hadith'] = clean(rec['hadith'])
    for a in rec['alerts']:
        a['note'] = clean(a['note'])
    # chain position must carry this narrator's own name
    hi = rec['hi']
    assert 0 <= hi < len(rec['chain']), (e, hi)
    rec['chain'][hi] = rec['name']
    for f in ('birth', 'age', 'death', 'city', 'kunya'):
        if not rec[f]:
            rec[f] = 'غير مذكورة'
    if isinstance(rec['places'], str):
        rec['places'] = [rec['places']] if rec['places'] else []
    # replace the cand numbering note with the live-verified numbering note
    off_tk, off_iw = OFF[e]
    note = ('ترقيم تراجم المزي والتقريب عند التجميع الحي، ترجمة المزي %d '
            'وإسلام ويب %d والشاملة ص %d، فالفرق مدخل التقريب ناقص الترجمة '
            '%d، وإسلام ويب يساوي الترجمة زائد %d' % (tk, iw, sh, off_tk, off_iw))
    note += NOTE_SUFFIX[e]
    note += '، وكل الصفحات فتحت حيا عند التجميع'
    new_alerts = []
    for a in rec['alerts']:
        if a['name'].startswith('ترقيم تراجم المزي والتقريب'):
            new_alerts.append({'name': 'ترقيم تراجم المزي والتقريب',
                               'note': note})
        elif a['name'] == 'مسودة كشاف':
            continue
        else:
            new_alerts.append(a)
    # unify the box-deaths note on the batch-320 wording
    for a in new_alerts:
        if a['name'] == 'وفيات الصناديق':
            a['note'] = ('سنوات وفيات الشيوخ والتلاميذ في الصناديق هي '
                         'المشهورة المتداولة لا نص المزي في كل موضع وما لم '
                         'يتحرر أثبت غير مذكورة')
    if not any(a['name'] == 'وفيات الصناديق' for a in new_alerts):
        new_alerts.append({'name': 'وفيات الصناديق',
                           'note': 'وفيات الشيوخ والتلاميذ في الصناديق من سجل الكتاب الموحد'})
    rec['alerts'] = new_alerts
    # ---- full (untrimmed) lists for the archive ----
    full_lists = {}
    for side in ('shuyukh', 'talamid'):
        full_lists[side] = clean_box_list(cand_full[str(e)][side])
    full = copy.deepcopy(rec)
    full['entry'] = e
    full['shuyukh'] = full_lists['shuyukh']
    full['talamid'] = full_lists['talamid']
    archive.append(full)
    # ---- fame-first 6+6 trims (cand records arrive pre-trimmed - assert
    # their lists are within the full lists; the drop comes from the
    # full-vs-record diff)
    keeps = KEEPS.get(e, {})
    dropped = {}
    for side in ('shuyukh', 'talamid'):
        if side in keeps:
            keep = keeps[side]
            names = [b['name'] for b in rec[side]]
            for k in keep:
                assert k in names, (e, side, k)
            dropped[side] = [b['name'] for b in rec[side] if b['name'] not in keep]
            rec[side] = [b for b in rec[side] if b['name'] in keep]
        else:
            fn = [b['name'] for b in full_lists[side]]
            rn = [b['name'] for b in rec[side]]
            assert all(x in fn for x in rn), (e, side, 'record name outside full list')
            if fn != rn:
                dropped[side] = [x for x in fn if x not in rn]
    if dropped:
        rec['alerts'] = [a for a in rec['alerts']
                         if 'القائمتان' not in a['name']
                         and 'القطع' not in a['name']]
        parts = []
        if dropped.get('shuyukh'):
            parts.append('أسقط من الشيوخ بالشهرة، ' + '، '.join(dropped['shuyukh']))
        if dropped.get('talamid'):
            parts.append('أسقط من التلاميذ بالشهرة، ' + '، '.join(dropped['talamid']))
        rec['alerts'].append({'name': 'قطع القوائم بالشهرة',
                              'note': '؛ '.join(parts) +
                                      '، والقائمتان الكاملتان محفوظتان في أرشيف القوائم الكاملة'})
    records.append({k: rec[k] for k in KEYS})

with open(BASE + 'data/full_lists_archive/batch344_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch344.json', 'w', encoding='utf-8') as f:
    json.dump(records, f, ensure_ascii=False, indent=1)

tot_s = sum(len(r['shuyukh']) for r in records)
tot_t = sum(len(r['talamid']) for r in records)
full_s = sum(len(r['shuyukh']) for r in archive)
full_t = sum(len(r['talamid']) for r in archive)
print('records:', len(records), 'n:', records[0]['n'], '-', records[-1]['n'])
print('box relations total:', tot_s + tot_t, '(shuyukh', tot_s, '+ talamid', tot_t, ')')
print('full relations total:', full_s + full_t, '(shuyukh', full_s, '+ talamid', full_t, ')')
print('dropped by trim:', (full_s + full_t) - (tot_s + tot_t))
for r in records:
    print(r['n'], len(r['shuyukh']), len(r['talamid']), len(r['alerts']), r['name'])
