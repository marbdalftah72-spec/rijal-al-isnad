# -*- coding: utf-8 -*-
"""Assemble batch 353 from the 16 research records built from scratch live
by this assembler in tmp/353/research353.py -> tmp/353/stage353.json
(entries 5191-5193, 5195-5198, 5200-5208). No candidate file exists for
this range; every record was researched live from the Islamweb TK bodies
(tmp/353/body_*.txt, IW 5625-5670 fetched fresh this run) + the live
Shamela book/8609 pp. 358/359 entries (read live via browser.open,
transcribed in tmp/353/sh_358/359_live.txt).
Sweep 5191-5208 (18 entries): 16 new + 1 covered ([] عمير مولى أم الفضل
<- 5711 batch352) + 2 deferred by name (#190: 5194 عمير الثقفي, #191:
5199 عنبسة بن أبي رائطة) + 2 new breaks (332 IW 5628 referral, 333 IW
5642 wahm عنبسة بن هلال). Next break 334; next name-deferral #192.
Resume batch 354 from entry 5209.
LIVE-NUMBERS MAP (re-opened LIVE by this assembler this run: every IW
page 5625-5641 fetched with direct urllib + a browser User-Agent, no
reCAPTCHA, heads + TK numbers + shuyukh/talamid lists + jarh/hadith phrases
checked against the saved bodies in tmp/353/body_*.txt; Shamela book 8609
pp. 358/359 read live via browser.open):
TK = entry - 668 (5191-5193), then - 669 (5195-5198, after deferred 5194),
then - 670 (5200-5208, after deferred 5199);
IW = TK + 1102 (5625-5627), + 1103 (5629-5641). Shamela 358 for 5191-5205,
359 for 5206-5208.
DECISIONS (assembler, live evidence):
(a) 5194 DEFERRED BY NAME #190 (عمير الثقفي): no TK tarjama at all — the
IW sequence runs 4523/4524/4525 then referral 5628 then 4526 with no page
for him, his name occurs in no IW body 5625-5670, and «حرب بن عبيد»
occurs in no IW body either; his grandson حرب بن عبيد الله بن عمير
الثقفي is record 2561 (batch158), a different person. b313 tamyiz
precedent (5151/5162/5180).
(b) 5199 DEFERRED BY NAME #191 (عنبسة بن أبي رائطة): no IW page between
5632 (TK 4529, entry 5198) and 5633 (TK 4530, entry 5200), and «رائطة»
occurs in no IW body 5625-5670; his name occurs in neither neighbouring
body. b313 precedent. Taqrib 5204 confirms the link: «لم يصح أن أبا
داود روى له بل لابن أبي رائطة د» — the Abu Dawud narration belongs to
him; documented in an alert on 5204 (new 5727).
(c) Deferral numbers follow entry order: 5194 takes #190 and 5199 takes
#191 (the brief assumed 5199 alone would take #190; the 5194 deferral
was established live in this run).
(d) [] عمير مولى أم الفضل COVERED <- 5711 (batch352): IW 5628 says
«عمير، مولى أم الفضل، هو: ابن عبد الله. تقدم» and the TK head of 5711
(IW 5619) says «عمير بن عبد الله الهلالي... مولى أم الفضل بنت الحارث»
— the other عمير بن عبد الله (5710, الخثعمي) has no أم الفضل in his
head. The exact-name sweep missed it (5711 is named «عمير بن عبد الله
الهلالي», not by the mawla epithet) — coverage matched on the TK head.
(e) BREAKS: 332 (IW 5628 referral عمير مولى أم الفضل), 333 (IW 5642
wahm عنبسة بن هلال «هكذا قال، وهو خطأ فاحش وتصحيف قبيح، إنما هو: عيسى
بن هلال، وسيأتي»).
(f) IW 5634 prints "5431" for TK 4531 (digit transposition on the
Islamweb page itself — sequence 4528/4529/4530/4532 proves 4531);
noted in an alert on 5201 (new 5724); the numbering note uses 4531.
(g) 5205 rank «تابعي»: Taqrib gives no jarh rank word, only «يقال له
رؤية وقال أبو نعيم اتفق الأئمة على أنه تابعي» — «تابعي» is Ibn Hajar's
own wording via Abu Nu'aym (no companionship, no رؤية); tabaqa «غير
مذكورة» (no numbered tabaqa in the entry; 53-record precedent).
Documented by a rank alert.
(h) 5201 death «ت 100 هـ» for Taqrib «مات على رأس المائة تقريبا» (8
records carry «ت 100 هـ»); documented by a death alert.
(i) 5196 death «ت 153 هـ» (Taqrib «مات سنة ثلاث وخمسين وقيل قبل ذلك»;
Ibn Hibban: 151) — documented by a death alert.
(j) 5200 SH «طريف أبي سفيان السعدي» as printed is طريف بن شهاب
السعدي أبو سفيان — delivered record 4038 (batch248), whose `full`
reads «طريف ابن شهاب أو ابن سعد السعدي أبو سفيان البصري» — the box
follows the delivered record name; documented by an alert. (He is
dropped by the trim anyway — fame 0.)
(k) 5207 SH «واصل صاحب أمي الصيرفي» kept exactly as printed on the
live page (epithet-style box name, as «واصل مولى أبي عيينة» elsewhere);
documented by an alert. (Dropped by the trim — fame 0.)
(l) HI: all 16 records hi=1 (3-node chains); no hi=2 in this batch.
(m) NO NON-THABIT RELATION in this batch: all 230 full-list relations
are thabit (5206's disputed shaykh-name variants are name variants, not
disputed shaykh relations — documented in an alert).
(n) JARH/HADITH (assembler's full reading): jarh ملفوظ 12 (5195، 5196،
5197، 5198، 5200، 5201، 5203، 5204، 5205، 5206، 5207، 5208) / مصوغ 2
(5192، 5193 — «ذكره ابن حبان في كتاب الثقات» وحده) / غير مذكور صريح 2
(5191، 5202). hadith بنصه 6 (5191، 5195، 5197، 5204، 5205، 5207) /
بموضوعه 4 (5193 حديث صلاة الرجل في بيته، 5201 حديث العرنيين والقسامة،
5203 حديث السواك، 5208 سلامه على الصبيان في الكتاب) / بلا نص 6 (5192،
5196، 5198، 5200، 5202، 5206). الوفيات عددية 3 (5196 ت 153 هـ، 5198
ت 198 هـ، 5201 ت 100 هـ) / غير مذكورة 13.
(o) FAME-FIRST trims (drops computed from full_lists by EXACT name
diff): 5196 (talamid 9 -> 6), 5197 (shuyukh 9 -> 6, talamid 7 -> 6),
5200 (shuyukh 25 -> 6, talamid 10 -> 6), 5204 (shuyukh 8 -> 6),
5205 (talamid 15 -> 6, chain tail يعلى بن أمية protected over المسيب
بن رافع), 5206 (shuyukh 22 -> 6, talamid 23 -> 6), 5207 (shuyukh
24 -> 6, talamid 16 -> 6); full 230 <- box 128, dropped 102, all
thabit, all documented by name in the central cut alerts.
(p) COVERED (re-verified by the assembler in the delivered batch file
by name + TK head): [] عمير مولى أم الفضل <- 5711 (batch352).
(q) DEFERRED BY NAME: 5194 عمير الثقفي #190 (see (a)), 5199 عنبسة بن
أبي رائطة #191 (see (b)). Active name-deferrals after this batch: 188
by the incremental PROGRESS count (186 after 352 + 2 new), but 189 by
the batch-303 formula (highest 191 minus resolved #90 and #104). The
two disagree by one — the 352 PROGRESS sentence itself states 186
against highest 189 (189-2=187), an incremental slip of the 303 class;
the coordinator should recompute from the numbered list.
(r) BREAKS: 2 new in this sweep (332-333, see (e)). Next break 334.
(s) 5208 رمز «بخ» وحده — in scope per the PLAN.md coordinator decision
(بخ/كن entries are in scope); documented by an alert.
(t) No `full` correction: all 16 match the norm dump (tokens +
symbols); the Eastern digit ٤ in 5191 («م ٤») and 5205 («م ٤») is
confirmed on the live Shamela 358 page and renders fine (batch-257
precedent).
"""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
STAGE = BASE + 'tmp/353/stage353.json'

NUM = {  # entry: (TK, IW, Shamela page) -- live map, re-verified live
    5191: (4523, 5625, 358), 5192: (4524, 5626, 358),
    5193: (4525, 5627, 358), 5195: (4526, 5629, 358),
    5196: (4527, 5630, 358), 5197: (4528, 5631, 358),
    5198: (4529, 5632, 358), 5200: (4530, 5633, 358),
    5201: (4531, 5634, 358), 5202: (4532, 5635, 358),
    5203: (4533, 5636, 358), 5204: (4534, 5637, 358),
    5205: (4535, 5638, 358), 5206: (4536, 5639, 359),
    5207: (4537, 5640, 359), 5208: (4538, 5641, 359),
}
OFF = {  # (TK offset, IW offset): TK = entry - 668 (5191-5193), - 669
    # (5195-5198, after deferred 5194), - 670 (5200-5208, after deferred
    # 5199); IW = TK + 1102 (5625-5627), + 1103 (5629-5641)
    5191: (668, 1102), 5192: (668, 1102), 5193: (668, 1102),
    5195: (669, 1103), 5196: (669, 1103), 5197: (669, 1103),
    5198: (669, 1103), 5200: (670, 1103), 5201: (670, 1103),
    5202: (670, 1103), 5203: (670, 1103), 5204: (670, 1103),
    5205: (670, 1103), 5206: (670, 1103), 5207: (670, 1103),
    5208: (670, 1103),
}
ORDER = [5191, 5192, 5193, 5195, 5196, 5197, 5198, 5200,
         5201, 5202, 5203, 5204, 5205, 5206, 5207, 5208]
N0 = 5716

FULL_FIX = {}  # no full correction - all 16 match the norm dump (see (t))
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
 5191: '، وقبله المدخل 5190 مادة الدفعة 352، وبعده المدخل 5192 مادة هذه '
       'الدفعة',
 5192: '، وقبله المدخل 5191 مادة هذه الدفعة، وبعده المدخل 5193 مادة هذه '
       'الدفعة',
 5193: '، وقبله المدخل 5192 مادة هذه الدفعة، وبعده صفحة الإحالة 5628 '
       'عمير مولى أم الفضل وهي الكسر 332 والمدخل غير المرقم مغطى بالسجل '
       '5711 ثم المدخل 5194 مؤجل بالاسم لعدم وجود ترجمة مستقلة له عند '
       'المزي',
 5195: '، وقبله المدخل 5194 مؤجل بالاسم لعدم وجود ترجمة مستقلة له عند '
       'المزي، وبعده المدخل 5196 مادة هذه الدفعة',
 5196: '، وقبله المدخل 5195 مادة هذه الدفعة، وبعده المدخل 5197 مادة هذه '
       'الدفعة',
 5197: '، وقبله المدخل 5196 مادة هذه الدفعة، وبعده المدخل 5198 مادة هذه '
       'الدفعة',
 5198: '، وقبله المدخل 5197 مادة هذه الدفعة، وبعده المدخل 5199 مؤجل '
       'بالاسم لعدم وجود ترجمة مستقلة له عند المزي ثم المدخل 5200 مادة '
       'هذه الدفعة',
 5200: '، وقبله المدخل 5199 مؤجل بالاسم لعدم وجود ترجمة مستقلة له عند '
       'المزي، وبعده المدخل 5201 مادة هذه الدفعة',
 5201: '، وقبله المدخل 5200 مادة هذه الدفعة، وبعده المدخل 5202 مادة هذه '
       'الدفعة',
 5202: '، وقبله المدخل 5201 مادة هذه الدفعة، وبعده المدخل 5203 مادة هذه '
       'الدفعة',
 5203: '، وقبله المدخل 5202 مادة هذه الدفعة، وبعده المدخل 5204 مادة هذه '
       'الدفعة',
 5204: '، وقبله المدخل 5203 مادة هذه الدفعة، وبعده المدخل 5205 مادة هذه '
       'الدفعة',
 5205: '، وقبله المدخل 5204 مادة هذه الدفعة، وبعده المدخل 5206 مادة هذه '
       'الدفعة',
 5206: '، وقبله المدخل 5205 مادة هذه الدفعة، وبعده المدخل 5207 مادة هذه '
       'الدفعة',
 5207: '، وقبله المدخل 5206 مادة هذه الدفعة، وبعده المدخل 5208 مادة هذه '
       'الدفعة',
 5208: '، وقبله المدخل 5207 مادة هذه الدفعة، وبعده صفحة الوهم 5642 '
       'عنبسة بن هلال وهي الكسر 333 ثم المدخل 5209 مادة الدفعة 354',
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

with open(BASE + 'data/full_lists_archive/batch353_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch353.json', 'w', encoding='utf-8') as f:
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
