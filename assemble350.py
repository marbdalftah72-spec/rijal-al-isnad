# -*- coding: utf-8 -*-
"""Assemble batch 350 from the race-feed file cand_5120_5151.json (the
remaining new records of the slice: entries 5129-5144, 16 new narrators
5668-5683 in entry order; the sweep 5129-5144 holds 16 new + 0 covered
+ 0 deferred by name + 2 new breaks (325: IW 5573 wahm Amr al-Ansari;
326: IW 5574 wahm Amr al-Sini - both between entries 5142 and 5143,
documented in the cand `breaks` key and re-verified live this run);
next break 327; next name-deferral 187. Resume batch 351 from entry 5145.
LIVE-NUMBERS MAP (task brief + cand file, re-opened LIVE by the
assembler this run: every IW page 5559-5576 fetched with direct urllib
+ a browser User-Agent, no reCAPTCHA, heads + TK numbers + shuyukh/
talamid lists + jarh/hadith phrases checked against the saved bodies
in tmp/350/iw_*.html; Shamela book 8609 p. 354 fetched live with curl
after urllib failed (IncompleteRead), tmp/350/sh_354.html, and every
Taqrib entry 5129-5144 read verbatim; tmp/check350_pre.py):
TK = entry - 664 throughout (no TK-consuming break in this sweep);
IW = TK + 1094 (5129-5142), then + 1096 (5143-5144, breaks 325-326).
Shamela 354 for all 16 entries. The cand file was NOT modified
(md5 8a2b603ac1f73dc095bab4978afe9737 before assembly and after).
The numbering-note format is the same single format as batches
346-349 - the assembler replaces it with the central numbering note.
The cut alerts are named like the batch-345 central cut alert - the
assembler filter drops any alert whose name contains cut-words before
appending the central cut alert, so no record carries the cut twice.
DECISIONS (assembler):
(a) NO full CORRECTION: the assembler re-checked every full against
tmp/taqrib_norm.txt with the verify341 parser (tmp/check350_pre.py step 4):
16/16 tokens and symbols match, 0 fails - and against the LIVE Shamela
p. 354 read this run, verbatim (step 8: all full tokens on the live page).
FULL_FIX is empty, and verify350.py step 7 confirms it on the assembled
file itself.
(b) NO HI DEFECT: all 16 records carry hi=1 with chain[hi] the narrator's
own name (same-person match, tmp/check350_pre.py step 6).
(c) ONE NON-THABIT RELATION, PRESERVED IN ITS BOX: 5131s talamid
Ishaq ibn Rashid, mukhtalaf (al-Mizzi: "فيما قيل" - live IW 5561 and
the records alert "إسحاق بن راشد فيما قيل"), in his 4-talamid box, no
trim on 5131 at all. DROPPED_NONTHABIT_OK stays empty in verify350.py
and no trim drops a non-thabit relation (all 122 dropped names are thabit).
(d) BRACKET ALERT (batch 345/347/349 precedent): 5131s `full` carries
one bracket pair "[بفتحتين]" (cand record has NO bracket alert) - the
assembler adds one (ALERTS_ADD). It is Taqrib-verbatim, kept in `full`,
documented in the audit; it renders as a tofu box in the page header
(known render defect, data correct, never sanitized). No other bracket,
colon, equals or hash in any `full` in this batch.
(e) 5139 QARIN CORRECTION: the cand alert "يحيى بن أبي كثير قرينه"
claims "فأبقي في صندوق التلاميذ كما أدرجه المزي" - FALSE against the
cand record itself: Yahya ibn Abi Kathir is listed among the DROPPED
talamid in the same record's "القائمتان" alert and is NOT in the 6-name
talamid box (the fame trim kept Hammad ibn Zayd, Hammad ibn Salama,
Sufyan al-Thawri, Sufyan ibn Uyayna, Shuba, Malik). The assembler
corrects the alert note to the truth (ALERT_FIX) and preserves the peer
relation the scout documented by putting "يحيى بن أبي كثير" in the
`aqran` field (AQRAN_ADD, batch-349 precedent 5659: the qarin in `aqran`;
here in `aqran` only, since the box is full) - the render draws aqran
side boxes and lists them on the details page.
(f) NUMBERING-NOTE CORRECTION (5142): the cand note states IW offset
+1096 for 5142, but live it is +1094 (TK 4478, IW 5572; the two break
pages 5573/5574 come AFTER 5142, so the offset steps only at 5143).
The assembler replaces every numbering note with the live-verified one,
so the assembled note is correct; documented here and in the audit.
(g) WEAK JARH/HADITH FLAGS (tmp/check350_pre.py step 5) - all are
checker artifacts (framing words) or بخ-expansions, substance confirmed
live: 5131 ("ولم يرد نصه في ترجمته عند المزي" framing - live IW 5561
says "روى له أبو داود حديثا واحدا يأتي في ترجمة القاسم بن غزوان إن شاء
الله" verbatim); 5133 (framing "ولم يرد نص الحديث كاملا" - live IW 5563
says "أن النبي صلى الله عليه وسلم بشر بحاجة فخر ساجدا" verbatim, so the
hadith is counted بنصه, a partial matn quote, with the incompleteness
noted); 5136 ("المفرد" - live IW 5566 says "روى له البخاري في الأدب",
expansion of the symbol, same as batch 348/349 decisions); 5142
("حديث مناشدة علي بن أبي طالب" - live IW 5572 says "عن علي في مناشدته
أصحاب محمد صلى الله عليه وسلم قصة غدير خم وغير ذلك" and "روى له
النسائي في خصائص علي، وفي مسنده" - faithful paraphrase, counted
بموضوعه since no matn is quoted).
(h) 5133 HADITH counted بنصه: the field quotes a fragment of the marfu
matn ("بشر بحاجة فخر ساجدا") verbatim from live IW 5563, while noting
itself "ولم يرد نص الحديث كاملا" - a partial matn quote, not a subject
summary (contrast 5142, counted بموضوعه: no matn quoted at all).
(i) EMPTY BOX DEATH: none in this batch (no empty death in any full list).
(j) FAME-FIRST trims (cand records arrive pre-trimmed; drops computed
from full_lists by EXACT name diff): 5129 (11+17 -> 6+6), 5130 (13+21 ->
6+6), 5132 (14+7 -> 6+6), 5137 (shuyukh 7 -> 6), 5138 (talamid 16 -> 6),
5139 (18+27 -> 6+6), 5140 (talamid 10 -> 6), 5141 (17+10 -> 6+6), 5143
(14+10 -> 6+6); 122 dropped, all thabit, all documented by name in the
central cut alerts.
"""


import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
CAND = BASE + 'data/ahead_candidates/cand_5120_5151.json'

NUM = {  # entry: (TK, IW, Shamela page) -- live map, re-verified live this run
    5129: (4465, 5559, 354), 5130: (4466, 5560, 354),
    5131: (4467, 5561, 354), 5132: (4468, 5562, 354),
    5133: (4469, 5563, 354), 5134: (4470, 5564, 354),
    5135: (4471, 5565, 354), 5136: (4472, 5566, 354),
    5137: (4473, 5567, 354), 5138: (4474, 5568, 354),
    5139: (4475, 5569, 354), 5140: (4476, 5570, 354),
    5141: (4477, 5571, 354), 5142: (4478, 5572, 354),
    5143: (4479, 5575, 354), 5144: (4480, 5576, 354),
}
OFF = {  # (TK offset, IW offset): TK = entry - 664 throughout;
    # IW = TK + 1094 (5129-5142), then + 1096 (5143-5144, breaks 325-326)
    e: (664, 1094) for e in range(5129, 5143)
}
OFF.update({5143: (664, 1096), 5144: (664, 1096)})
ORDER = list(range(5129, 5145))
N0 = 5668

# `full` corrections to the norm file (tmp/taqrib_norm.txt) + live Shamela
# 8609 p. 354: none - all 16 cand `full` fields match the norm
# verbatim (tokens + symbols) and the live Shamela page read this run,
# checked by the assembler with the verify341 parser, tmp/check350_pre.py
# step 4 and step 8: 0 fails on full tokens/symbols (decision (a))
FULL_FIX = {}

NAME_FIX = {}  # no name fix - all 16 names match the live Taqrib heads

# HI DEFECT: none - all 16 records carry hi=1 (decision (b))
HI_FIX = {}
CHAIN_HEAD_FIX = {}

BOX_NAME_FIX = {}  # no box-name fix - lists verified against the live reads

HADITH_FIX = {}  # no hadith enrichment - every «بنصه» field quotes its matn

KEEPS = {}  # cand records arrive pre-trimmed; drops computed from full_lists

# bracket alert (decision (d), batch 345/347/349 precedent): 5131s `full`
# carries one bracket pair "[بفتحتين]" with no bracket alert in the cand
# record, so the assembler adds one
ALERTS_ADD = {5131: [{'name': 'أقواس معقوفة في نص التقريب',
                      'note': 'في متن التقريب زوج من الأقواس المعقوفة حول لفظ الضبط في اسمه وهو من نص التقريب نفسه فيبقى في حقل النص الكامل حرفيا ويظهر مربع توفو في رأس الصفحة عند التصيير'}]}

# qarin correction (decision (e)): 5139s cand alert claims Yahya ibn Abi
# Kathir was kept in the talamid box - false (he is among the dropped);
# the note is corrected to the truth and he is listed as a qarin
ALERT_FIX = {5139: {'يحيى بن أبي كثير قرينه':
    'أدرج المزي يحيى بن أبي كثير في تلاميذه وقال وهو من أقرانه، وأسقطه القطع بالشهرة من صندوق التلاميذ فبقي في القائمة الكاملة وأدرج قرينًا في حقل الأقران'}}
AQRAN_ADD = {5139: ['يحيى بن أبي كثير']}

# numbering-note suffixes (adjacent covered / next batch)
# NOTE: no deferral numbers in this batch (0 new deferrals); none written
NOTE_SUFFIX = {
 5129: '، وقبله المدخل 5128 مادة الدفعة 349، وبعده المدخل 5130 مادة هذه '
       'الدفعة',
 5130: '، وقبله المدخل 5129 مادة هذه الدفعة، وبعده المدخل 5131 مادة هذه '
       'الدفعة',
 5131: '، وقبله المدخل 5130 مادة هذه الدفعة، وبعده المدخل 5132 مادة هذه '
       'الدفعة',
 5132: '، وقبله المدخل 5131 مادة هذه الدفعة، وبعده المدخل 5133 مادة هذه '
       'الدفعة',
 5133: '، وقبله المدخل 5132 مادة هذه الدفعة، وبعده المدخل 5134 مادة هذه '
       'الدفعة',
 5134: '، وقبله المدخل 5133 مادة هذه الدفعة، وبعده المدخل 5135 مادة هذه '
       'الدفعة',
 5135: '، وقبله المدخل 5134 مادة هذه الدفعة، وبعده المدخل 5136 مادة هذه '
       'الدفعة',
 5136: '، وقبله المدخل 5135 مادة هذه الدفعة، وبعده المدخل 5137 مادة هذه '
       'الدفعة',
 5137: '، وقبله المدخل 5136 مادة هذه الدفعة، وبعده المدخل 5138 مادة هذه '
       'الدفعة',
 5138: '، وقبله المدخل 5137 مادة هذه الدفعة، وبعده المدخل 5139 مادة هذه '
       'الدفعة',
 5139: '، وقبله المدخل 5138 مادة هذه الدفعة، وبعده المدخل 5140 مادة هذه '
       'الدفعة',
 5140: '، وقبله المدخل 5139 مادة هذه الدفعة، وبعده المدخل 5141 مادة هذه '
       'الدفعة',
 5141: '، وقبله المدخل 5140 مادة هذه الدفعة، وبعده المدخل 5142 مادة هذه '
       'الدفعة',
 5142: '، وقبله المدخل 5141 مادة هذه الدفعة، وبعدها صفحتا الوهم إسلام '
       'ويب 5573 عمرو الأنصاري و5574 عمرو الصيني الكسران 325 و326 ثم '
       'المدخل 5143 مادة هذه الدفعة',
 5143: '، وقبلها صفحتا الوهم إسلام ويب 5573 عمرو الأنصاري و5574 عمرو '
       'الصيني الكسران 325 و326، وبعدها المدخل 5144 مادة هذه الدفعة',
 5144: '، وقبلها المدخل 5143 مادة هذه الدفعة، وبعدها المدخل 5145 مادة '
       'الدفعة 351',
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
            # (assembler, batch 347, decision (e)): an empty box death is
            # not a value - no delivered batch has one; the book's standard
            # placeholder for an unestablished box death is 'غير مذكورة'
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

cand = json.load(open(CAND, encoding='utf-8'))
cand_rec = {r['entry']: r for r in cand['records']}
cand_full = dict(cand['full_lists'])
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

with open(BASE + 'data/full_lists_archive/batch350_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch350.json', 'w', encoding='utf-8') as f:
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
