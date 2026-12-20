# -*- coding: utf-8 -*-
"""Assemble batch 355 from the 16 research records built live by this
assembler in tmp/355/research355.py -> tmp/355/stage355.json (entries 5234,
5235, 5236, 5237, 5239, 5240, 5241, 5242, 5244, 5245, 5248, 5249, 5250,
5251, 5252, 5253) — the research script was completed and run by this
assembler after a daemon restart killed the previous assembler before it
produced anything (no stage355.json existed; the brief's expected
composition was re-verified live head by head). CORRECTED 2026-12-06
00:50 EET by the coordinator's ruling on the tamyiz dispute: entry 5243
(العلاء بن صالح النيسابوري) is DEFERRED by name (#192) — its body is a
tamyiz note, not a full narration body (no «روى عنه» list at all, no
critic statement, no hadith) — and entry 5253 (العلاء بن كثير
الإسكندراني) was researched live from scratch by this assembler as the
16th new narrator (= 5763). The first version of this file (16 new from
entries 5234-5252, 5243 written) was superseded BEFORE any merge: its
data/batch355.json, audit and verify script were all regenerated from
the corrected stage; the renders and appendices built from the first
version are stale and are rebuilt by render_new_range.py 355 +
build_new32_355.py.
Sweep 5234-5253 (20 entries): 16 new + 3 covered (5238 العلاء بن زياد بن
مطر العدوي <- 575 batch36, 5246 العلاء بن عبد الجبار الأنصاري <- 1458
batch91, 5247 العلاء بن عبد الرحمن بن يعقوب الحرقي <- 883 batch55) + 1
deferred by name (5243 — #192) + 0 new breaks. Next break 334; next
name-deferral #193 (5257 and 5260 in the 356 range become #193 and #194).
Resume batch 356 from entry 5254.
LIVE-NUMBERS MAP (re-opened LIVE: every IW page 5668-5687 fetched with
direct urllib + a browser User-Agent, no reCAPTCHA, heads + TK numbers +
lists + jarh/hadith phrases checked against the saved bodies in
tmp/355/body_*.txt; Shamela book 8609 pp. 360/361/362 read live, p. 362
re-read live by this assembler just now and confirmed verbatim):
TK = entry - 670 throughout (5234->4564 ... 5253->4583);
IW = TK + 1104 throughout (5668...5687). Shamela 360 for 5234-5237,
361 for 5238-5252, 362 for 5253. No gaps, no referral/wahm pages in
this sweep.
DECISIONS (assembler, live evidence):
(a) COVERED (re-verified by this assembler in the delivered batch files by
name + full + rank + death, and against the live TK heads + live Taqrib
entries): 5238 العلاء بن زياد بن مطر العدوي <- 575 (batch36: «العلاء بن
زياد بن مطر العدوي البصري» ثقة السادسة؛ IW 5672 head «4568 - العلاء بن
زياد بن مطر العدوي البصري»؛ Taqrib 5238 «ثقة من السادسة»)، 5246 العلاء بن
عبد الجبار الأنصاري <- 1458 (batch91: «العلاء بن عبد الجبار الأنصاري
البصري» ثقة ت 217 هـ؛ IW 5680 head matches؛ Taqrib 5246 «ثقة من العاشرة
مات سنة سبع عشرة ومائتين»)، 5247 العلاء بن عبد الرحمن بن يعقوب الحرقي
<- 883 (batch55: «العلاء بن عبد الرحمن بن يعقوب الحرقي المدني» صدوق
ربما وهم؛ IW 5681 head matches؛ Taqrib 5247 «صدوق ربما وهم من
الخامسة»).
(b) NO NEW BREAKS in this sweep: IW 5668-5687 consecutive, every page a
numbered tarjama. Next break 334.
(c) ONE NAME-DEFERRAL: 5243 العلاء بن صالح النيسابوري — #192 (coordinator
ruling 2026-12-06 00:50 EET, correcting this assembler's first draft):
head [تمييز], kunya أبو الحسين, «يروي عن» 6 names, «ذكره ابن أبي حاتم
في كتابه، وقال: سمع منه أبي بالري», «ذكرناه للتمييز بينهما» — NO «روى
عنه» list at all, NO critic statement, NO hadith (body_5677). A tamyiz
note, not a full narration body. The scout cand_5243_5274 deferral is
confirmed. The first draft's claim that all four tamyiz bodies were
full narration bodies was FALSE for 5243 and is corrected in the audit
with the four bodies quoted verbatim.
(d) THE OTHER THREE [تمييز] HEADS STAY WRITTEN (both lists present):
5235 (5 shuyukh + 4 talamid + Ibn Hibban), 5236 (1 + 1 — a narration
body, however thin), 5241 (5 + 3) — on the b313 precedent (5700، 5704،
8540، 8663، 8665)، each with a tamyiz alert; their Taqrib entries
carry no Six Books symbol (تمييز only).
(e) 5253 العلاء بن كثير الإسكندراني — NEW, researched live from scratch
after the ruling: IW 5687 head «4583 - (سي) : العلاء بن كثير
الإسكندراني ، مولى قريش» (TK 4583 = 5253-670, IW 5687 = TK+1104);
full narration body (روى عن 11 + روى عنه 10 + أبو زرعة «مصري، ثقة» +
ابن يونس «كان مستجاب الدعاء» + death 144 + a quoted matn); Shamela
362 «العلاء ابن كثير الإسكندراني مولى قريش ثقة عابد من السادسة مات
سنة أربع وأربعين أو قبلها سي» re-read live just now, verbatim.
Coverage swept over all 5,743 delivered records by name/full/
abbreviated/laqab/kunya-first forms AND alert text — no hit: the two
alert-text mentions («العلاء بن كثير المصري» in 4014's cut alert,
«العلاء بن كثير الشامي» in 4846's cut alert) are dropped-shaykh names
in other narrators' cut alerts, not delivered records — the first is
this same man (الإسكندراني = Egyptian; his talmid ضمام بن إسماعيل is
record 4014), the second is the الليثي namesake (entry 5254, next
batch). Death «ت 144 هـ أو قبلها» (Taqrib wording kept); the hadith's
isnad is disputed («وهو حديث مختلف في إسناده») — alert; the page tail
«ولهم شيخ آخر يقال له» is the الليثي namesake (entry 5254) — alert.
Trim SH 11->6 / TA 10->6 by fame: أبو عبد الرحمن الحبلي (fame 6) kept
over أبو نعيم وهب بن كيسان (fame 0) — differing from the scout's cand
record, which kept the latter; the fame-first rule governs.
(f) 5234 «أو البصري» in `full` verbatim (live Shamela 360); the Taqrib
referral «ووهم من خلطه بالذي قبله» documented by an alert — he is NOT
العلاء بن خالد الأسدي (record 5747, batch 354).
(g) 5240's talmid «ابن ماجه» written «محمد بن يزيد بن ماجه» (delivered-box
precedent 1605/1607/1621؛ record 62 is Ibn Maja himself).
(h) 5244's shaykh علي بن أبي طالب is mursal («روى عن علي بن أبي طالب
مرسلا») — the only non-thabit relation in the batch; it survives the
trim (4 shuyukh, no trim there) and is kept in the box.
(i) 5242's wahm of Abu Dawud («علي بن صالح») documented by alert.
(j) 5248 death «في حدود 150 هـ» (phrase, no numeric year — الذهبي «توفي
في حدود الخمسين ومائة»)؛ 5251 death disagreement 205 (Ibn Hibban) vs
208 (al-Hadrami) documented by alert.
(k) 5252's talmid عبد الملك بن قريب الأصمعي is a PEER (قرين) who narrated
from him — documented by alert, kept in the box (fame 18); الهيثم بن
رزيق المالكي (117 years) protected as an alert-title name.
(l) HI: all 16 records hi=1 (3-node chains).
(m) JARH/HADITH (assembler's full reading, corrected composition): jarh
ملفوظ 11 (5234، 5237، 5239، 5240، 5242، 5244، 5245، 5248، 5249، 5250،
5253) / مصوغ 3 (5235، 5251، 5252 — Thiqat-mention only, or the listing
reference «ذكره بعضهم في الضعفاء») / غير مذكور صريح 2 (5236، 5241).
hadith بنصه 7 (5234، 5237، 5239، 5242، 5249، 5250، 5253) / بموضوعه 0 /
بلا نص 9 (5235، 5236، 5240، 5241، 5244، 5245، 5248، 5251، 5252).
الوفيات عددية 4 (5240 ت 258 هـ، 5251 ت 205 هـ، 5252 ت 220 هـ، 5253 ت
144 هـ أو قبلها) / عبارة 1 (5248 في حدود 150 هـ) / غير مذكورة 11.
(n) FAME-FIRST trims (drops computed from full_lists by EXACT name
diff): 5234 (shuyukh 8 -> 6, talamid 8 -> 6؛ زاذان protected as an
alert-title name over أبو هاشم الرماني)، 5239 (talamid 7 -> 6)، 5240
(shuyukh 14 -> 6, talamid 19 -> 6)، 5242 (shuyukh 12 -> 6, talamid 8
-> 6)، 5248 (talamid 15 -> 6)، 5252 (shuyukh 7 -> 6, talamid 20 -> 6؛
الهيثم بن رزيق المالكي protected as an alert-title name over محمد بن
إسماعيل بن طريح)، 5253 (shuyukh 11 -> 6, talamid 10 -> 6)؛ full 211
<- box 144, dropped 67, all thabit except the single mursal at 5244
which stays in its box (see (h)), all documented by name in the
central cut alerts.
(o) FAME-BASE FIX (this run): the research script's fame/death builder
excludes data/batch355.json — the stale first-version file (old
composition with 5243) inflated fame counts (الحسن البصري 261 -> 263,
زاذان 0 -> 1) and contaminated the death register. Fame base =
delivered batches 1-354 only; counts reverted to the first run's
values after the fix.
(p) No `full` correction: all 16 match the norm dump (tokens +
symbols); no colon in any `full` this batch, so COLON_OK is empty in
verify355.py. The norm dump splits 5253's trailing «سي» onto its own
line; verify355.py step 7 matches it as a body token.
"""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
STAGE = BASE + 'tmp/355/stage355.json'

NUM = {  # entry: (TK, IW, Shamela page) -- live map, re-verified live
    5234: (4564, 5668, 360), 5235: (4565, 5669, 360),
    5236: (4566, 5670, 360), 5237: (4567, 5671, 360),
    5239: (4569, 5673, 361), 5240: (4570, 5674, 361),
    5241: (4571, 5675, 361), 5242: (4572, 5676, 361),
    5244: (4574, 5678, 361), 5245: (4575, 5679, 361),
    5248: (4578, 5682, 361), 5249: (4579, 5683, 361),
    5250: (4580, 5684, 361), 5251: (4581, 5685, 361),
    5252: (4582, 5686, 361), 5253: (4583, 5687, 362),
}
OFF = {  # (TK offset, IW offset): TK = entry - 670 throughout;
    # IW = TK + 1104 throughout
    5234: (670, 1104), 5235: (670, 1104), 5236: (670, 1104),
    5237: (670, 1104), 5239: (670, 1104), 5240: (670, 1104),
    5241: (670, 1104), 5242: (670, 1104), 5244: (670, 1104),
    5245: (670, 1104), 5248: (670, 1104), 5249: (670, 1104),
    5250: (670, 1104), 5251: (670, 1104), 5252: (670, 1104),
    5253: (670, 1104),
}
ORDER = [5234, 5235, 5236, 5237, 5239, 5240, 5241, 5242,
         5244, 5245, 5248, 5249, 5250, 5251, 5252, 5253]
N0 = 5748

FULL_FIX = {}  # no full correction - all 16 match the norm dump (see (o))
NAME_FIX = {}  # no name fix - all 16 names match the live Taqrib heads
HI_FIX = {}  # no hi fix - all 16 records hi=1 (decision (l))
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
 5234: '، وقبله المدخل 5233 مادة الدفعة 354، وبعده المدخل 5235 مادة هذه الدفعة',
 5235: '، وقبله المدخل 5234 مادة هذه الدفعة، وبعده المدخل 5236 مادة هذه الدفعة',
 5236: '، وقبله المدخل 5235 مادة هذه الدفعة، وبعده المدخل 5237 مادة هذه الدفعة',
 5237: '، وقبله المدخل 5236 مادة هذه الدفعة، وبعده المدخل 5238 مغطى بالسجل 575 ثم المدخل 5239 مادة هذه الدفعة',
 5239: '، وقبله المدخل 5238 مغطى بالسجل 575، وبعده المدخل 5240 مادة هذه الدفعة',
 5240: '، وقبله المدخل 5239 مادة هذه الدفعة، وبعده المدخل 5241 مادة هذه الدفعة',
 5241: '، وقبله المدخل 5240 مادة هذه الدفعة، وبعده المدخل 5242 مادة هذه الدفعة',
 5242: '، وقبله المدخل 5241 مادة هذه الدفعة، وبعده المدخل 5243 مؤجل بالاسم 192 ثم المدخل 5244 مادة هذه الدفعة',
 5244: '، وقبله المدخل 5243 مؤجل بالاسم 192 بعد المدخل 5242 مادة هذه الدفعة، وبعده المدخل 5245 مادة هذه الدفعة',
 5245: '، وقبله المدخل 5244 مادة هذه الدفعة، وبعده المدخل 5246 مغطى بالسجل 1458 ثم المدخل 5247 مغطى بالسجل 883 ثم المدخل 5248 مادة هذه الدفعة',
 5248: '، وقبله المدخل 5247 مغطى بالسجل 883 بعد المدخل 5246 المغطى بالسجل 1458، وبعده المدخل 5249 مادة هذه الدفعة',
 5249: '، وقبله المدخل 5248 مادة هذه الدفعة، وبعده المدخل 5250 مادة هذه الدفعة',
 5250: '، وقبله المدخل 5249 مادة هذه الدفعة، وبعده المدخل 5251 مادة هذه الدفعة',
 5251: '، وقبله المدخل 5250 مادة هذه الدفعة، وبعده المدخل 5252 مادة هذه الدفعة',
 5252: '، وقبله المدخل 5251 مادة هذه الدفعة، وبعده المدخل 5253 مادة هذه الدفعة',
 5253: '، وقبله المدخل 5252 مادة هذه الدفعة، وبعده المدخل 5254 مادة الدفعة 356',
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

with open(BASE + 'data/full_lists_archive/batch355_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch355.json', 'w', encoding='utf-8') as f:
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
