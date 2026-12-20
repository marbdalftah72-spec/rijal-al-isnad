# -*- coding: utf-8 -*-
"""Assemble batch 343 from the race-feed cand_4960_4991.json ONLY (entries
4968-4991). 16 new narrators (5556-5571) = Taqrib entries 4968, 4969, 4970,
4971, 4972, 4973, 4975, 4978, 4980, 4981, 4982, 4983, 4985, 4986, 4987, 4991
in entry order; in range 4968-4991 (24 entries): 5 covered (4979 عمر بن
هارون <- 1176 batch73, 4984 عمر بن يونس <- 1219 batch76, 4988 عمرو بن أخطب
<- 380 batch24, 4989 عمرو بن الأسود <- 539 batch34, 4990 عمرو بن أمية <-
363 batch23 - ALL FIVE verified by the assembler directly in their batch
files: name + rank + tabaqa + death match the cand coverage block) + 3
deferred by name (#176 عمر بن نافع الثقفي الكوفي 4974, #177 عمر بن نبهان
4976, #178 عمر بن نبهان الحجازي 4977 - [تمييز] basis confirmed live in the
cand file) + 5 new breaks (302 IW 5381 after 4970, 303 IW 5395 after 4983,
304 IW 5397 after 4984, 305 IW 5398 after 4984, 306 IW 5404 after 4989 -
all pure referral pages, no TK number); next break 307; next name-deferral
#179. Resume batch 344 from entry 4992.
LIVE-NUMBERS MAP (task brief + cand file, cross-checked programmatically
by the assembler this run: every cand record's tk/iw/shamela fields and
its numbering alert's offset match the map exactly; the cand file is
ASSEMBLY-FINAL - Taqrib verified live on Shamela book 8609 pp. 343-344 by
the assembler and Islamweb IW 5370-5406 re-opened live by the TK finisher
on 2026-12-05 via direct urllib fetch with a browser User-Agent, no
reCAPTCHA; the 5 referral pages and the 3 deferral heads [تمييز] read live
and matched their recorded texts verbatim): TK = entry - 662 throughout;
IW = TK + 1072 for entries 4968-4970, +1073 for 4971-4983, +1076 for
4985-4987, +1077 for 4991 (the offset steps up by one after each referral
page: IW 5381, 5395, 5397, 5398, 5404). Shamela 343 for entries 4968-4980,
344 for 4981-4991.
DECISIONS (assembler):
(a) NORM FILE GOVERNS (batches 337-342 lesson): the assembler re-checked
every `full` against tmp/taqrib_norm.txt with the verify341 parser (body
tokens + narration-symbol sequence, tmp/check343_full.py): all 16 match,
symbols identical. NO `full` correction in this batch (FULL_FIX empty).
Subset observation, no correction (same parser standard as 342): the norm
entry 4991 carries «ابن أبي أوس» and «من الهجرة» which the live-verified
full omits («عمرو ابن أوس الثقفي الطائفي ... مات بعد التسعين ع») - the
full's tokens are a subset of the entry's and the symbol sequence matches,
so the parser passes it; the data follows the live-verified record.
(b) CAND RECORDS RE-VERIFIED, NOT MERELY TRUSTED: the assembler checked
every cand numbering alert against the brief map (tmp/check343_pre.py) -
all 16 match exactly; checked every record list is within its full_lists
and every dropped name is documented by name in the record's own cut
wording; checked chain heads/tails are in the trimmed boxes (same-person
matcher) except 5569's chain head the Prophet, who is in no box by the
Companions' rule (see (e)); checked the two aqran alerts against the
trimmed boxes (4978's شريك is in the talamid box, 4991's عروة is in the
shuyukh box - both alerts accurate as written). The cand file
data/ahead_candidates/cand_4960_4991.json was NOT modified - copied from
only.
(c) NO NON-THABIT RELATIONS IN THIS BATCH AT ALL: every relation in every
full list is thabit (tmp/check343_pre.py) - so no non-thabit relation can
be dropped by any trim (verify343 step 5 asserts this). The only
non-thabit-adjacent facts are 4987's disputed companionship (the Prophet
is NOT in his shuyukh box, per his own alert) and 4986's chain head the
Prophet (Companion, chain only).
(d) 4969's `full` carries verbatim Taqrib brackets «[ثم تحتانية]» (the
norm entry shows the same bracketed insertion, bidi-displaced as
«]ثم تحتانیة[») - data correct, cannot be sanitized; verify343.py's
BRACKET_OK excepts it (5557, full field, trimmed + archive). No colons
in any `full` in this batch, so COLON_OK stays empty.
(e) 4986 (عمرو بن الأحوص الجشمي, Companion): his only shaykh is the
Prophet, so by the book's Companions' rule the Prophet is in his chain
only and his shuyukh box is EMPTY (his own «القائمتان» alert states this).
scan_batch.py will flag CHAIN-OUTSIDE-BOX for his chain head - expected,
documented, not an error (verify343 step 5 skips chain members absent
from the full lists).
(f) 4987's «القائمتان» alert contains a colon («عند المزي: 1 من الشيوخ»)
- clean() strips it, as in assemble342's cleaning.
(g) NO COUNT ERRORS: every «القائمتان» alert of an untrimmed record
matches its JSON lists exactly; the six trimmed records' «القائمتان»
alerts are replaced by the central cut alert (assemble342 pattern) because
their «قطعتا إلى ستة وستة» wording is false on the uncut side (4968
shuyukh 2, 4972 shuyukh 5, 4973 shuyukh 2, 4978 shuyukh 4).
(h) FAME-FIRST trims (cand records arrive pre-trimmed; drops computed
from full_lists): 4968 (talamid 7->6), 4972 (talamid 20->6), 4973
(talamid 14->6), 4978 (talamid 12->6), 4983 (21+16->6+6), 4991 (8+9->6+6);
59 dropped, all thabit, all documented by name in the central cut alerts.
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in alert notes («mukhtalaf», «mursal», «thabit») are
replaced with Arabic (visible-field scan forbids Latin); the cand
numbering alerts' Latin «(urllib + browser UA)» disappears with the
numbering-note replacement.
"""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
CAND = BASE + 'data/ahead_candidates/cand_4960_4991.json'

NUM = {  # entry: (TK, IW, Shamela page) -- live map, brief + cand cross-check
    4968: (4306, 5378, 343), 4969: (4307, 5379, 343),
    4970: (4308, 5380, 343), 4971: (4309, 5382, 343),
    4972: (4310, 5383, 343), 4973: (4311, 5384, 343),
    4975: (4313, 5386, 343), 4978: (4316, 5389, 343),
    4980: (4318, 5391, 343), 4981: (4319, 5392, 344),
    4982: (4320, 5393, 344), 4983: (4321, 5394, 344),
    4985: (4323, 5399, 344), 4986: (4324, 5400, 344),
    4987: (4325, 5401, 344), 4991: (4329, 5406, 344),
}
OFF = {  # (TK offset, IW offset): TK = entry - 662 always; IW steps +1072 ->
        # +1073 -> +1076 -> +1077 after the referral pages 5381/5395/5397/5398/5404
    4968: (662, 1072), 4969: (662, 1072), 4970: (662, 1072),
    4971: (662, 1073), 4972: (662, 1073), 4973: (662, 1073),
    4975: (662, 1073), 4978: (662, 1073), 4980: (662, 1073),
    4981: (662, 1073), 4982: (662, 1073), 4983: (662, 1073),
    4985: (662, 1076), 4986: (662, 1076), 4987: (662, 1076),
    4991: (662, 1077),
}
ORDER = [4968, 4969, 4970, 4971, 4972, 4973, 4975, 4978,
         4980, 4981, 4982, 4983, 4985, 4986, 4987, 4991]
N0 = 5556

# `full` corrections to the norm file (tmp/taqrib_norm.txt): NONE in this
# batch - all 16 cand `full` fields match the norm verbatim (body tokens +
# narration-symbol sequence, checked by the assembler with the verify341
# parser, tmp/check343_full.py).
FULL_FIX = {}

NAME_FIX = {}  # no name fix - see decision (b) above

BOX_NAME_FIX = {}  # no box-name fix - lists verified against the live reads

HADITH_FIX = {}  # no hadith enrichment - every «بنصه» field quotes its matn

KEEPS = {}  # cand records arrive pre-trimmed; drops computed from full_lists

ALERTS_ADD = {}  # no added alerts - adjacent covered/deferred/break context
                 # goes in the numbering-note suffixes (decision (g))

ALERT_FIX = {}  # no alert falsified by the trim - both aqran alerts verified
                # against the trimmed boxes (decision (b))

# numbering-note suffixes (adjacent covered / deferred / break / next batch)
NOTE_SUFFIX = {
 4968: '، وقبلها المدخل 4967 مادة الدفعة 342',
 4969: '',
 4970: '، وبعدها صفحة إحالة بلا رقم ترجمة في إسلام ويب 5381 وهي الكسر 302',
 4971: '، وقبلها صفحة إحالة بلا رقم ترجمة في إسلام ويب 5381 وهي الكسر 302',
 4972: '',
 4973: '، وبعدها المدخل 4974 مؤجل بالاسم #176 عمر بن نافع الثقفي الكوفي',
 4975: '، وقبلها المدخل 4974 مؤجل بالاسم #176، وبعدها المدخلان 4976 و4977 '
       'مؤجلان بالاسم #177 و#178',
 4978: '، وقبلها المدخلان 4976 و4977 مؤجلان بالاسم #177 و#178، وبعدها '
       'المدخل 4979 مغطى بالسجل 1176',
 4980: '، وقبلها المدخل 4979 مغطى بالسجل 1176',
 4981: '',
 4982: '',
 4983: '، وبعدها صفحة إحالة بلا رقم ترجمة في إسلام ويب 5395 وهي الكسر 303، '
       'وبعدها المدخل 4984 مغطى بالسجل 1219',
 4985: '، وقبلها المدخل 4984 مغطى بالسجل 1219 وبعده صفحتا إحالة بلا رقم '
       'ترجمة في إسلام ويب 5397 و5398 وهما الكسران 304 و305',
 4986: '',
 4987: '، وبعدها المدخل 4988 مغطى بالسجل 380',
 4991: '، وقبلها المدخلان 4989 و4990 مغطيان بالسجلين 539 و363 وبينهما صفحة '
       'إحالة بلا رقم ترجمة في إسلام ويب 5404 وهي الكسر 306، وبعدها المدخل '
       '4992 مادة الدفعة 344',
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
    # cleaned as in batch 342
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

with open(BASE + 'data/full_lists_archive/batch343_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch343.json', 'w', encoding='utf-8') as f:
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
