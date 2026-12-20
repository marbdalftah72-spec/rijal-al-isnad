# -*- coding: utf-8 -*-
"""Assemble batch 356 from the 16 research records in tmp/356/research356.py
-> tmp/356/stage356.json (entries 5254, 5255, 5256, 5259, 5260, 5261, 5262,
5263, 5264, 5265, 5266, 5267, 5268, 5269, 5270, 5271) - adopted from the
assembly-final feedstock data/ahead_candidates/cand_5243_5274.json after
this assembler independently re-verified every head/body LIVE (IW 5687-5706
fetched with direct urllib + browser User-Agent, no reCAPTCHA; Shamela
book/8609 pp. 362/363 read live; all 16 `full` fields match the live
entries حرفا - NO full correction).
Sweep 5254-5272 (19 entries): 16 new + 1 covered (5258 العلاء بن المسيب بن
رافع الكاهلي <- 923 batch57) + 1 deferred by name (#193: 5257 العلاء بن
مسلمة بن حيان بن بسطام الهذلي) + 1 new break (#334: TK 4593 / IW 5697
«العلاء، غير منسوب»). Entry 5260 is WRITTEN new (coordinator's correction,
see (c2) below) and entry 5272 moves to batch 357 (its first new, 5780).
Next break 335; next name-deferral #194 (reassigned to entry 5276 in the
batch-357 rebuild); active name-deferrals 191 (highest #193 minus resolved
#90 and #104, batch-303 rule).
Resume batch 357 from entry 5272.
SCOPE CORRECTION: first assembly used entries 5253-5271 on the parent
brief's premise (last new of 355 = 5763 = entry 5252); the parallel
assembler then REBUILT batch 355 per the coordinator's ruling (5243
deferred #192, 5763 = entry 5253) - confirmed on disk in
data/batch355.json (23:12 UTC) - and validate_batch.py flagged 5764 as a
duplicate name. This batch was rebuilt on the corrected scope (entry 5253
out, entry 5272 in; deferrals renumbered #193/#194).
LIVE-NUMBERS MAP (re-opened LIVE: every IW page 5687-5707 fetched with
direct urllib + a browser User-Agent, no reCAPTCHA, heads + TK numbers +
lists + jarh/hadith phrases checked against the saved bodies in
tmp/356/body_*.txt; Shamela book 8609 pp. 362/363 read live, transcribed in
tmp/356/sh_362/363_live.txt):
TK = entry - 670 (5254->4584 ... 5262->4592); then - 669 (5263->4594 ...
5272->4603) after the break TK 4593; IW = TK + 1104 throughout
(5687...5707, except 5691/5694 deferred and 5692 covered, all fetched and
read). Shamela 362 for 5254-5268, 363 for 5269-5272. The break page
IW 5697 read live: «4593 - (س): العلاء، غير منسوب» - numbered TK tarjama
with no Taqrib entry (only the unnumbered referral line on Shamela 362).
DECISIONS (assembler, live evidence):
(a) COVERED (re-verified by this assembler in the delivered batch file by
name + full + rank, and against the live TK head + live Taqrib entry):
5258 العلاء بن المسيب بن رافع الكاهلي <- 923 (batch57: «العلاء بن
المسيب» full «العلاء بن المسيب بن رافع الأسدي الكاهلي الكوفي» ثقة ربما
وهم السادسة؛ IW 5692 head «4588 - (خ م د س ق): العلاء بن المسيب بن رافع
الأسدي الكاهلي»؛ Taqrib 5258 «ثقة ربما وهم من السادسة»).
(b) ONE NEW BREAK: #334 TK 4593 / IW 5697 (see above). Next break 335.
(c) ONE NAME-DEFERRAL (re-read live by this assembler from its own head
+ body - NOT copied from the feedstock): #193: 5257 (IW 5691: head
[تمييز], body two lines only - يروي عن سهل بن أسلم العدوي then
«ذكرناه للتمييز بينهما» - no روى عنه, no jarh, no hadith, no symbol).
(c2) COORDINATOR'S CORRECTION (2026-12-06 ~02:00 EET, before any
render/merge): entry 5260 is WRITTEN new as 5768, NOT deferred. The
assembler and the scout had deferred it (#194) on the b313 "whole body
serves tamyiz" reasoning, but the coordinator's 355 ruling made the
presence of BOTH narration lists the decisive test ("وجود قائمتي الرواية
معًا"): 5236 was written on 1+1 ("جسم رواية وإن رقّ"), 5241 on 5+3,
while 5243 was deferred for having NO «روى عنه» list at all. 5260's
body carries both lists (3 shuyukh + 3 talamid, re-read live on IW 5694)
and its Taqrib entry gives a full rank/tabaqa («ثقة من الرابعة»), so it
is written; its deferral alert is replaced by a written-tamyiz alert
(research356.py), #194 is vacated and reassigned to entry 5276 in the
batch-357 rebuild, and entry 5272 moves to batch 357 (first new, 5780)
so this batch keeps 16 new. The feedstock's deferral of 5243 in batch
355 was NOT followed blindly: the coordinator's ruling (00:50 EET)
deferred 5243 as #192 and renumbered batch 355 (5763 = entry 5253) -
confirmed on disk in data/batch355.json.
(d) 5254 WRITTEN new despite [تمييز] head (IW 5688, printed pp. 535-537):
full narration body - both lists (2 shuyukh, 8 talamid) + Ibn Sami'
5th-tabaqa statement + jarh of 8 critics - so b313's "المتن كله متن
التمييز" is NOT met; precedent 4474 and 5243 (batch 355). Tamyiz alert
kept; its 8 talamid trimmed 8->6 by fame (see (m)).
(e) Brackets/colons in `full` are verbatim Taqrib (live Shamela 362):
5764 «[أيضاً]»، 5772 «[ويقال: بالغين المعجمة أيضاً]» (colon too),
5773 «[التميمي]» + «[وقيل اسم عمه عبد الله بن عثير]» - bracket/colon
alerts on all three; the Eastern digit ٤ in 5776 «ر م ٤» renders fine
(precedent batch 257). No `full` correction.
(f) HI FIX (feedstock error corrected): the three companions' records
arrived with hi=0, but the delivered-book convention (5716, 5640, 5641,
5655, 5709, 5712, 5714) is hi=1 with chain [النبي محمد, narrator,
talmid] - hi=0 would have made the assembler overwrite «النبي محمد»
with the narrator's name and lose the Prophet from the chain. Fixed
here: 5266 and 5268 hi=1 (5274 belongs to batch 357).
(g) 5266/5268 companions: empty shuyukh boxes, النبي محمد in the chain
strip only (precedent 5641/5655 - scan flags CHAIN-OUTSIDE-BOX for the
Prophet head, documented); 5268's two talamid عمر بن عبد العزيز and
نافع مولى ابن عمر are mursal («مرسلا» / «كذلك») and stay in the box.
(h) 5269's shaykh جنادة بن أبي أمية is mukhtalaf («والصحيح أن بينهما
رجلا») and stays in the box; the dropped 23 shuyukh are all thabit.
The finisher's correction is confirmed live (IW 5704): «أملوك ردمان بن
وائل بن رعين» stands in the live list between الضحاك بن زمل الأملوكي
and عبد الله بن رافع الحضرمي - 29 shuyukh in the full list.
(i) 5253's hadith is بنصه («من قال بسم الله الذي لا يضر مع اسمه شيء»)
with the isnad dispute noted; 5262's hadith بنصه («أيما عبد كاتب على
مائة دينار...») with the عباس الجريري wahm alert; 5265's hadith بنصه
(«أول من يشفع يوم القيامة...»); 5271's hadith بنصه («كانت لنا خاصة»).
(j) 5259 birth 150 / death 215 / age 65 from his son Hilal's own words
in the live body («ولد أبي سنة خمسين ومائة ومات سنة خمس عشرة ومائتين»).
(k) 5267 death 237: Ibn Abi Asim said 227, al-Mizzi doubted it because
al-Firyabi heard from him after 230 - Taqrib's 237 kept, alert kept.
(l) JARH/HADITH (assembler's full reading, corrected for the 5260
write-in / 5272 move-out): jarh ملفوظ 9 (5254، 5255، 5256، 5259، 5265،
5267، 5269، 5270، 5271) / مصوغ 2 (5261، 5264 - «ذكره ابن حبان في كتاب
الثقات» وحده) / غير مذكور صريح 5 (5260، 5262، 5263، 5266، 5268). hadith
بنصه 5 (5255، 5262، 5265، 5268، 5271) / بموضوعه 2 (5264 - الصلاة
بالمزدلفة، 5266 - الرقية) / بلا نص 9 (5254، 5256، 5259، 5260، 5261،
5263، 5267، 5269، 5270). الوفيات عددية 4 (5259 ت 215، 5267 ت 237، 5269
ت 133، 5270 ت 160) / عبارة 1 (5268 مات بالشام في خلافة عمر) / غير
مذكورة 11.
(m) FAME-FIRST trims (drops computed from full_lists by EXACT name
diff): 5254 (talamid 8 -> 6 - applied in research356.py, feedstock record
arrived untrimmed)، 5256 (shuyukh 11 -> 6, talamid 21 -> 6)، 5259
(shuyukh 26 -> 6, talamid 10 -> 6)، 5269 (shuyukh 29 -> 6, talamid 16
-> 6)، 5270 (shuyukh 9 -> 6, talamid 8 -> 6)، 5271 (shuyukh 10 -> 6)؛
full 190 <- box 102, dropped 88, all thabit and all documented by name
in the central cut alerts.
(n) No `full` correction: all 16 match the norm dump (tokens +
symbols); the colon in 5772's `full` is verbatim Taqrib, so COLON_OK
carries it in verify356.py and FORBIDDEN_OK in validate_batch.py.
"""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
STAGE = BASE + 'tmp/356/stage356.json'

NUM = {  # entry: (TK, IW, Shamela page) -- live map, re-verified live
    5254: (4584, 5688, 362), 5255: (4585, 5689, 362),
    5256: (4586, 5690, 362), 5259: (4589, 5693, 362),
    5260: (4590, 5694, 362), 5261: (4591, 5695, 362),
    5262: (4592, 5696, 362),
    5263: (4594, 5698, 362), 5264: (4595, 5699, 362),
    5265: (4596, 5700, 362), 5266: (4597, 5701, 362),
    5267: (4598, 5702, 362), 5268: (4599, 5703, 362),
    5269: (4600, 5704, 363), 5270: (4601, 5705, 363),
    5271: (4602, 5706, 363),
}
OFF = {  # (TK offset, IW offset): TK = entry - 670 (5254-5262),
    # then - 669 (5263-5271, after break TK 4593); IW = TK + 1104 throughout
    5254: (670, 1104), 5255: (670, 1104), 5256: (670, 1104),
    5259: (670, 1104), 5260: (670, 1104), 5261: (670, 1104),
    5262: (670, 1104),
    5263: (669, 1104), 5264: (669, 1104), 5265: (669, 1104),
    5266: (669, 1104), 5267: (669, 1104), 5268: (669, 1104),
    5269: (669, 1104), 5270: (669, 1104), 5271: (669, 1104),
}
ORDER = [5254, 5255, 5256, 5259, 5260, 5261, 5262, 5263, 5264,
         5265, 5266, 5267, 5268, 5269, 5270, 5271]
N0 = 5764

FULL_FIX = {}  # no full correction - all 16 match the norm dump (see (o))
NAME_FIX = {}  # no name fix - all 16 names match the live Taqrib heads
HI_FIX = {5266: 1, 5268: 1}  # feedstock hi=0 corrected to the delivered-book companion convention (decision (f))
CHAIN_HEAD_FIX = {}
BOX_NAME_FIX = {}  # no box-name fix - lists verified against live reads
HADITH_FIX = {}  # no hadith enrichment - every بنصه field quotes its matn
KEEPS = {}  # records arrive pre-trimmed; drops computed from full_lists

ALERTS_ADD = {}  # no added alerts - all extra alerts are in the stage records
ALERT_DROP = {}  # no dropped alerts
ALERT_FIX = {}
AQRAN_ADD = {}  # no aqran in this batch - no qarin dropped by any trim

# numbering-note suffixes (adjacent covered / deferred / breaks / next batch)
NOTE_SUFFIX = {
 5254: '، وقبله المدخل 5253 مادة الدفعة 355، وبعده المدخل 5255 مادة هذه الدفعة',
 5255: '، وقبله المدخل 5254 مادة هذه الدفعة، وبعده المدخل 5256 مادة هذه الدفعة',
 5256: '، وقبله المدخل 5255 مادة هذه الدفعة، وبعده المدخل 5257 مؤجل بالاسم 193 ثم المدخل 5258 مغطى بالسجل 923 ثم المدخل 5259 مادة هذه الدفعة',
 5259: '، وقبله المدخل 5258 مغطى بالسجل 923 بعد المدخل 5257 المؤجل بالاسم 193، وبعده المدخل 5260 مادة هذه الدفعة ثم المدخل 5261 مادة هذه الدفعة',
 5260: '، وقبله المدخل 5259 مادة هذه الدفعة، وبعده المدخل 5261 مادة هذه الدفعة',
 5261: '، وقبله المدخل 5260 مادة هذه الدفعة، وبعده المدخل 5262 مادة هذه الدفعة',
 5262: '، وقبله المدخل 5261 مادة هذه الدفعة، وبعده الكسر 334 الترجمة 4593 على إسلام ويب 5697 ثم المدخل 5263 مادة هذه الدفعة',
 5263: '، وقبله الكسر 334 الترجمة 4593 على إسلام ويب 5697 بعد المدخل 5262، وبعده المدخل 5264 مادة هذه الدفعة',
 5264: '، وقبله المدخل 5263 مادة هذه الدفعة، وبعده المدخل 5265 مادة هذه الدفعة',
 5265: '، وقبله المدخل 5264 مادة هذه الدفعة، وبعده المدخل 5266 مادة هذه الدفعة',
 5266: '، وقبله المدخل 5265 مادة هذه الدفعة، وبعده المدخل 5267 مادة هذه الدفعة',
 5267: '، وقبله المدخل 5266 مادة هذه الدفعة، وبعده المدخل 5268 مادة هذه الدفعة',
 5268: '، وقبله المدخل 5267 مادة هذه الدفعة، وبعده المدخل 5269 مادة هذه الدفعة',
 5269: '، وقبله المدخل 5268 مادة هذه الدفعة، وبعده المدخل 5270 مادة هذه الدفعة',
 5270: '، وقبله المدخل 5269 مادة هذه الدفعة، وبعده المدخل 5271 مادة هذه الدفعة',
 5271: '، وقبله المدخل 5270 مادة هذه الدفعة، وبعده المدخل 5272 مادة الدفعة 357',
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
        if s == '':
            return 'غير مذكورة'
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

stage = json.load(open(STAGE, encoding='utf-8'))
stage_rec = {r['entry']: r for r in stage['records']}
stage_full = {int(k): v for k, v in stage['full_lists'].items()}
by_entry = {}
for e in ORDER:
    assert e in stage_rec, e
    by_entry[e] = ('stage', stage_rec[e])
missing = [e for e in ORDER if e not in by_entry]
assert not missing, missing

records, archive = [], []
for i, e in enumerate(ORDER):
    src, r = by_entry[e]
    tk, iw, sh = NUM[e]
    n = N0 + i
    # `full` keeps its brackets (verbatim Taqrib); every other field is
    # cleaned as in batch 352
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
    if e in HI_FIX:
        rec['hi'] = HI_FIX[e]
    if e in CHAIN_HEAD_FIX:
        rec['chain'][0] = CHAIN_HEAD_FIX[e]
    if e in FULL_FIX:
        rec['full'] = FULL_FIX[e]
    if e in NAME_FIX:
        rec['name'] = NAME_FIX[e]
    if e in HADITH_FIX:
        rec['hadith'] = rec['hadith'] + HADITH_FIX[e]
    if e in AQRAN_ADD:
        rec['aqran'] = list(AQRAN_ADD[e])
    for a in ALERTS_ADD.get(e, []):
        add_alert(rec, a['name'], a['note'])
    for a in rec['alerts']:
        if e in ALERT_FIX and a['name'] in ALERT_FIX[e]:
            a['note'] = ALERT_FIX[e][a['name']]
    # drop scout-artifact alerts (none in this batch)
    if e in ALERT_DROP:
        rec['alerts'] = [a for a in rec['alerts']
                         if a['name'] not in ALERT_DROP[e]]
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
    # replace the numbering note with the live-verified numbering note
    off_tk, off_iw = OFF[e]
    if tk is None:
        # (no unnumbered-tarjamah record in this batch)
        note = ('ترقيم تراجم المزي والتقريب عند التجميع الحي، ترجمة المزي '
                'بلا رقم مستقل في التمييز وإسلام ويب %d والشاملة ص %d'
                % (iw, sh))
    else:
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
    src_full = stage_full[e]
    full_lists = {}
    for side in ('shuyukh', 'talamid'):
        full_lists[side] = clean_box_list(src_full[side])
    full = copy.deepcopy(rec)
    full['entry'] = e
    full['shuyukh'] = full_lists['shuyukh']
    full['talamid'] = full_lists['talamid']
    archive.append(full)
    # ---- fame-first 6+6 trims (records arrive pre-trimmed - assert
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
                         and 'القائمتين' not in a['name']
                         and 'قطع' not in a['name']]
        parts = []
        if dropped.get('shuyukh'):
            parts.append('أسقط من الشيوخ بالشهرة، ' + '، '.join(dropped['shuyukh']))
        if dropped.get('talamid'):
            parts.append('أسقط من التلاميذ بالشهرة، ' + '، '.join(dropped['talamid']))
        rec['alerts'].append({'name': 'قطع القوائم بالشهرة',
                              'note': '؛ '.join(parts) +
                                      '، والقائمتان الكاملتان محفوظتان في أرشيف القوائم الكاملة'})
    records.append({k: rec[k] for k in KEYS})

with open(BASE + 'data/full_lists_archive/batch356_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch356.json', 'w', encoding='utf-8') as f:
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
