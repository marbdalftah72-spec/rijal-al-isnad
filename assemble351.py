# -*- coding: utf-8 -*-
"""Assemble batch 351 from (a) the remaining new records of the race-feed
file cand_5120_5151.json (entries 5145, 5146, 5147, 5149) and (b) the 12
research records built from scratch live by the (cancelled-then-restarted)
batch-351 assembler in tmp/351/research351.py -> tmp/351/stage351.json
(entries 5153, 5155, 5156, 5158, 5159, 5160, 5161, 5164, 5165, 5166, 5167,
5169). The assembler died on a daemon restart AFTER writing stage351.json
(19:48) but BEFORE merging; this script finishes its work from the staged
material + the cand file, re-verifying every classification itself.
Sweep 5145-5169 (25 entries): 16 new + 7 covered + 2 deferred by name +
0 new breaks. Next break 327; next name-deferral 189. Resume batch 352
from entry 5170.
LIVE-NUMBERS MAP (re-opened LIVE by the two assemblers this run: every IW
page 5577-5599 fetched with direct urllib + a browser User-Agent, no
reCAPTCHA, heads + TK numbers + shuyukh/talamid lists + jarh/hadith phrases
checked against the saved bodies in tmp/351/body_*.txt and tmp/351/iw_*.html;
Shamela book 8609 pp. 355/356 fetched live, tmp/351/sh_355/356_live.html;
live_check351.py 23/23 heads OK):
TK = entry - 664 (5145-5149), then - 665 (5153-5161, after deferred 5151),
then - 666 (5164-5169, after deferred 5162); IW = TK + 1096 throughout
(no break page in this sweep). Shamela 355 for 5145-5159, 356 for 5160-5169.
The cand file was NOT modified (md5 checked before assembly and after).
DECISIONS (coordinator, finishing the cancelled assembler's work):
(a) 5162/5163 ORDER CORRECTION: the dead assembler's research351.py head
mapped 5162 -> عمران بن أبي عطاء (TK 4497) and 5163 -> العنزي deferral,
counting TK pages only and forgetting a no-TK tamyiz entry sits between
TK 4496 and TK 4497. The Taqrib itself proves the reverse: norm dump
"-5162 عمران ابن عصام العنزي" and "-5163 عمران ابن أبي عطاء", and the
live Shamela 356 line for العنزي ("عاش بعد الذي قبله زمانا" - directly
after الضبعي 5161). So: 5162 = عمران بن عصام العنزي, deferred by name
#188 (no independent TK tarjama - no IW page between 5592 and 5593 - and
a tamyiz-only Taqrib line with no Six-Books symbol, b313 precedent 5151);
5163 = عمران بن أبي عطاء الأسدي, covered <- 803 (batch50). The staged
research records are UNAFFECTED (neither entry is a new record); the
correction lands in the numbering-note suffixes (5161/5164), the audit
and PROGRESS.md. The dead assembler's own 5161 alert already called
العنزي "المؤجل بالاسم التالي في هذه الدفعة" - true under the corrected
numbering.
(b) NO full CORRECTION: all 16 `full` fields are checked against
tmp/taqrib_norm.txt by verify351.py step 7 (same parser as verify350);
FULL_FIX is empty pending that check.
(c) BRACKET ALERTS (batch 345/347/349/350 precedent): three `full` fields
carry Taqrib-verbatim bracket pairs - 5156 "[التغلبي]", 5161 "[ثقة]",
5166 "[وقد ينسب إلى جد أبيه]" (all confirmed on live Shamela 355/356);
the assembler adds one bracket alert each (ALERTS_ADD). They render as
tofu boxes in the page header (known render defect, data correct, never
sanitized). No other bracket, colon, equals or hash in any `full`.
(d) 5146 ALERT DROP: the cand record's "نهاية هذا المدى" alert claims
5146 is the last entry of a range 5115-5146 and the next entry "يبدأ باب
من اسمه عمران" - false on its face (5145-5146 are already inside the
عمران باب, Shamela 355 "ذكر من اسمه عمران", and 5147 follows directly);
a scout-internal range note, not a fact about the narrator - dropped in
assembly (ALERT_DROP), documented here and in the audit.
(e) HI: 15 records hi=1; 5165 hi=2 (4-node chain: سعيد بن المسيب <- محمد
بن سعيد <- عمران <- إبراهيم بن حماد; hi=2 precedent: 840 delivered
records). chain[hi] is replaced by the record's full `name` in assembly
(verify351 step 3 asserts exact equality, as verify350 did).
(f) ONE NON-THABIT RELATION, PRESERVED IN ITS BOX: 5145s shaykh عبد الله
بن نافع بن العمياء, mukhtalaf (al-Mizzi: "على خلاف فيه" - live IW 5577
and the record's alert), in his 6-shaykh box. DROPPED_NONTHABIT_OK stays
empty in verify351.py and no trim drops a non-thabit relation (all 116
dropped names are thabit).
(g) QARIN (5169): طلحة بن مصرف, dropped by the fame trim from the
talamid box, preserved in `aqran` + qarin alert (batch-350/5139
precedent; already in the staged record).
(h) JARH/HADITH (coordinator's full reading): jarh ملفوظ 11 (5145، 5146،
5147، 5153، 5155، 5156، 5158، 5159، 5160، 5164، 5165 - 5165 counts
ملفوظ: Ibn Hibban's quoted "يعتبر بحديثه إذا روى عنه الثقات") / مصوغ 4
(5161، 5166، 5167، 5169 - "ذكره ابن حبان في كتاب الثقات" وحده) / غير
مذكور صريح 1 (5149). hadith بنصه 7 (5147، 5149، 5158، 5159، 5160،
5161، 5165 - each quotes its matn/قول verbatim) / بموضوعه 0 / بلا نص 9.
(i) FAME-FIRST trims (drops computed from full_lists by EXACT name diff):
5145 (22+15 -> 6+6), 5146 (22+20 -> 6+6), 5153 (16+17 -> 6+6), 5155
(talamid 8 -> 6), 5156 (9+11 -> 6+6), 5158 (talamid 8 -> 6), 5164
(13+20 -> 6+6), 5169 (talamid 13 -> 6); full 242 <- box 126, dropped
116, all thabit, all documented by name in the central cut alerts.
(j) 5149 places is [] (no city/places in the tarjama - "أحد المجاهيل");
render joins an empty list, same as delivered precedent for placeless
records.
(k) COVERED (re-verified by the coordinator in the delivered batch files
by name + full lineage): 5148 <- 935 (batch58), 5150 <- 279 (batch18),
5152 <- 579 (batch36), 5154 <- 1000 (batch62), 5157 <- 620 (batch39),
5163 <- 803 (batch50), 5168 <- 898 (batch56).
(l) DEFERRED BY NAME: 5151 عمران بن حصين الضبي #187 (cand, closed by
b313 - no TK tarjama between 4486 and 4487, tamyiz-only line); 5162
عمران بن عصام العنزي #188 (see (a)). Active name-deferrals after this
batch: 185 (highest 188 minus resolved #90 and #104, batch-303 rule).
(m) BREAKS: none new in this sweep (0 referral/wahm pages between IW
5577 and IW 5599). Known for batch 352: IW 5606 (إحالة عمران بن يزيد
بعد 5175) and IW 5609 (إحالة عمران القصير بعد 5178) will be breaks 327
and 328 in its sweep.
"""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
CAND = BASE + 'data/ahead_candidates/cand_5120_5151.json'
STAGE = BASE + 'tmp/351/stage351.json'

NUM = {  # entry: (TK, IW, Shamela page) -- live map, re-verified live
    5145: (4481, 5577, 355), 5146: (4482, 5578, 355),
    5147: (4483, 5579, 355), 5149: (4485, 5581, 355),
    5153: (4488, 5584, 355), 5155: (4490, 5586, 355),
    5156: (4491, 5587, 355), 5158: (4493, 5589, 355),
    5159: (4494, 5590, 355), 5160: (4495, 5591, 356),
    5161: (4496, 5592, 356), 5164: (4498, 5594, 356),
    5165: (4499, 5595, 356), 5166: (4500, 5596, 356),
    5167: (4501, 5597, 356), 5169: (4503, 5599, 356),
}
OFF = {  # (TK offset, IW offset): TK = entry - 664 (5145-5149), - 665
    # (5153-5161, after deferred 5151), - 666 (5164-5169, after deferred
    # 5162); IW = TK + 1096 throughout (no break in this sweep)
    5145: (664, 1096), 5146: (664, 1096), 5147: (664, 1096),
    5149: (664, 1096),
    5153: (665, 1096), 5155: (665, 1096), 5156: (665, 1096),
    5158: (665, 1096), 5159: (665, 1096), 5160: (665, 1096),
    5161: (665, 1096),
    5164: (666, 1096), 5165: (666, 1096), 5166: (666, 1096),
    5167: (666, 1096), 5169: (666, 1096),
}
ORDER = [5145, 5146, 5147, 5149, 5153, 5155, 5156, 5158, 5159, 5160, 5161,
         5164, 5165, 5166, 5167, 5169]
N0 = 5684

FULL_FIX = {}  # no full correction - verify351.py step 7 checks all 16
NAME_FIX = {}  # no name fix - all 16 names match the live Taqrib heads
HI_FIX = {}  # no hi fix - 15 records hi=1, 5165 hi=2 (decision (e))
CHAIN_HEAD_FIX = {}
BOX_NAME_FIX = {}  # no box-name fix - lists verified against live reads
HADITH_FIX = {}  # no hadith enrichment - every بنصه field quotes its matn
KEEPS = {}  # records arrive pre-trimmed; drops computed from full_lists

# bracket alerts (decision (c)): Taqrib-verbatim bracket pairs in `full`
ALERTS_ADD = {
 5156: [{'name': 'أقواس معقوفة في نص التقريب',
         'note': 'في متن التقريب زوج من الأقواس المعقوفة حول قوله التغلبي تصحيحا لنسبته وهو من نص التقريب نفسه فيبقى في حقل النص الكامل حرفيا ويظهر مربع توفو في رأس الصفحة عند التصيير'}],
 5161: [{'name': 'أقواس معقوفة في نص التقريب',
         'note': 'في متن التقريب زوج من الأقواس المعقوفة حول قوله ثقة وهو من نص التقريب نفسه فيبقى في حقل النص الكامل حرفيا ويظهر مربع توفو في رأس الصفحة عند التصيير'}],
 5166: [{'name': 'أقواس معقوفة في نص التقريب',
         'note': 'في متن التقريب زوج من الأقواس المعقوفة حول قوله وقد ينسب إلى جد أبيه وهو من نص التقريب نفسه فيبقى في حقل النص الكامل حرفيا ويظهر مربع توفو في رأس الصفحة عند التصيير'}],
}

# scout-artifact alert dropped (decision (d)): 5146 "نهاية هذا المدى"
ALERT_DROP = {5146: {'نهاية هذا المدى'}}

ALERT_FIX = {}
AQRAN_ADD = {}  # 5169 already carries طلحة بن مصرف in aqran (staged)

# numbering-note suffixes (adjacent covered / deferred / next batch)
# -- 5161/5164 use the CORRECTED 5162/5163 order (decision (a))
NOTE_SUFFIX = {
 5145: '، وقبله المدخل 5144 مادة الدفعة 350، وبعده المدخل 5146 مادة هذه '
       'الدفعة',
 5146: '، وقبله المدخل 5145 مادة هذه الدفعة، وبعده المدخل 5147 مادة هذه '
       'الدفعة',
 5147: '، وقبله المدخل 5146 مادة هذه الدفعة، وبعده المدخل 5148 مغطى '
       'بالسجل 935',
 5149: '، وقبلها المدخل 5148 مغطى بالسجل 935، وبعدها المدخل 5150 مغطى '
       'بالسجل 279 والمدخل 5151 مؤجل بالاسم لعدم وجود ترجمة له عند المزي',
 5153: '، وقبله المدخل 5152 مغطى بالسجل 579، وبعده المدخل 5154 مغطى '
       'بالسجل 1000',
 5155: '، وقبله المدخل 5154 مغطى بالسجل 1000، وبعده المدخل 5156 مادة هذه '
       'الدفعة',
 5156: '، وقبله المدخل 5155 مادة هذه الدفعة، وبعده المدخل 5157 مغطى '
       'بالسجل 620',
 5158: '، وقبله المدخل 5157 مغطى بالسجل 620، وبعده المدخل 5159 مادة هذه '
       'الدفعة',
 5159: '، وقبله المدخل 5158 مادة هذه الدفعة، وبعده المدخل 5160 مادة هذه '
       'الدفعة',
 5160: '، وقبله المدخل 5159 مادة هذه الدفعة، وبعده المدخل 5161 مادة هذه '
       'الدفعة',
 5161: '، وقبله المدخل 5160 مادة هذه الدفعة، وبعده المدخل 5162 مؤجل '
       'بالاسم لعدم وجود ترجمة له عند المزي',
 5164: '، وقبلها المدخل 5163 مغطى بالسجل 803، وبعدها المدخل 5165 مادة '
       'هذه الدفعة',
 5165: '، وقبله المدخل 5164 مادة هذه الدفعة، وبعده المدخل 5166 مادة هذه '
       'الدفعة',
 5166: '، وقبله المدخل 5165 مادة هذه الدفعة، وبعده المدخل 5167 مادة هذه '
       'الدفعة',
 5167: '، وقبله المدخل 5166 مادة هذه الدفعة، وبعده المدخل 5168 مغطى '
       'بالسجل 898',
 5169: '، وقبله المدخل 5168 مغطى بالسجل 898، وبعده المدخل 5170 مادة '
       'الدفعة 352',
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

import hashlib
cand_md5_before = hashlib.md5(open(CAND, 'rb').read()).hexdigest()
cand = json.load(open(CAND, encoding='utf-8'))
cand_rec = {r['entry']: r for r in cand['records']}
cand_full = dict(cand['full_lists'])
stage = json.load(open(STAGE, encoding='utf-8'))
stage_rec = {r['entry']: r for r in stage['records']}
stage_full = {int(k): v for k, v in stage['full_lists'].items()}
by_entry = {}
for e in ORDER:
    if e in (5145, 5146, 5147, 5149):
        assert e in cand_rec, e
        by_entry[e] = ('cand', cand_rec[e])
    else:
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
    # cleaned as in batch 350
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
    # drop scout-artifact alerts (decision (d))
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
    if src == 'cand':
        src_full = cand_full[str(e)]
    else:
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

with open(BASE + 'data/full_lists_archive/batch351_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch351.json', 'w', encoding='utf-8') as f:
    json.dump(records, f, ensure_ascii=False, indent=1)

cand_md5_after = hashlib.md5(open(CAND, 'rb').read()).hexdigest()
assert cand_md5_before == cand_md5_after, 'cand file modified!'
print('cand md5 unchanged:', cand_md5_after)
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
