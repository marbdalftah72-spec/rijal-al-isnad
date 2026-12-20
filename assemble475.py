#!/usr/bin/env python3
"""assemble475.py — assembles data/batch475.json + data/full_lists_archive/batch475_full.json
from the four part drafts (A: 7670-7673, B: 7674-7677, C: 7678-7681, D: 7682-7685).
Composition (tmp/475/survey475.md): entries 7691-7708 (18) = 16 new
(7670-7685) + 2 covered (7701<-234, 7704<-769) + 0 deferred by name;
deferred 271 (entry 7669) and 272 (entry 7689) both remaining, 262/270
closed in 474; 269 active, next 273.
Offsets: TK entry-726 and IW TK+1339 for all 16; Shamela 525
(7670-7672), 526 (7673-7685).
Breaks 584 (IW 8357), 585 (IW 8363), 586 (IW 8365), 587 (IW 8377),
588 (IW 8378) recorded in 475, positions in the 477/478 range
(133 total 456-588); breaks 581-583 recorded in 474, not renumbered.
GATE: batch 474 assembled (data/batch474.json present; no render/merge here).
STEP 0: BREAKS_475.json still carries break 525 stale «في الجزء ب»
(correct «في الجزء ج»); drafts already carry «ج». Normalised IN MEMORY.
BREAKS_475 = BREAKS_474 + breaks 584-588 exactly.
STEP 0b: HISTORY_475.txt carries two hash signs (#270, #262, inherited)
and «(TK 6947)» with parens/Latin, all tofu in visible fields (343 lesson);
drafts carry them normalised. Parts A/B normalised «(TK 6947)» as
«ترجمته 6947», parts C/D as «برقم الترجمة 6947» — FIX 1 unifies
parts A/B to the C/D form in memory; stored file untouched.
FIX 1 (coordinator): history-span variant in parts A/B (7670-7677)
«ترجمة المدخل 7673 ترجمته 6947» -> «ترجمة المدخل 7673 برقم الترجمة 6947»
(the C/D canonical form), so HISTORY_475 is identical in all 16.
SPAN: break spans rebuilt from BREAKS_475.json with distances recomputed
per narrator using part D dist_phrase (genitive tens «قبل خمسين»);
drafts with nominative tens are unified (documented in audit).
Chain ends: 7670 (shuyukh 0, chain starts at himself, hi 0) and 7677
(shaykh al-Nabi Muhammad in his box) — no implicit-isnad exemption needed.
Expected tallies: jarh 9 literal / 3 formulated / 4 unmentioned;
hadith 6 text / 0 topic / 10 none;
deaths 2 numeric / 2 textual / 12 none;
relations full 69 shuyukh / 89 talamid, boxes 46 / 47, dropped 23 / 42;
alerts 80 (5 each). Non-thabit 4 (7672 mursal, 7676/7677/7682 mukhtalaf),
all displayed, none dropped.
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: 475 is built only after 474 is assembled (merge order).
assert os.path.exists(os.path.join(ROOT, "data", "batch474.json")), \
    "GATE: data/batch474.json missing — 474 must be assembled before 475 is assembled"
def load(p):
    with open(os.path.join(ROOT, "tmp", "475", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "475", p, "full_lists.json"), encoding="utf-8") as f:
        fl = json.load(f)
    out = {}
    for k, v in fl.items():
        nd = {}
        for kind in ("shuyukh", "talamid"):
            items = []
            for x in v[kind]:
                assert isinstance(x, dict), (p, k, kind, x, "bare string full-list item")
                items.append(x)
            nd[kind] = items
        out[k] = nd
    return out

records = []
full_lists = {}
part_of = {}
for p in PARTS:
    draft = load(p)
    assert isinstance(draft, list) and len(draft) == 4, (p, len(draft))
    for r in draft:
        part_of[r["n"]] = p
    records.extend(draft)
    fl = load_full(p, draft)
    for k, v in fl.items():
        assert k not in full_lists, f"duplicate full list {k}"
        full_lists[k] = v

records.sort(key=lambda r: r["n"])
assert [r["n"] for r in records] == list(range(7670, 7686)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7670, 7686)}, set(full_lists)

# FIX 1 (coordinator): parts A/B history variant «ترجمته 6947» unified to
# the C/D canonical «برقم الترجمة 6947» (see docstring STEP 0b).
for _r in records:
    if part_of[_r["n"]] in ("A", "B"):
        _note = _r["alerts"][0]["note"]
        assert _note.count("ترجمة المدخل 7673 ترجمته 6947") == 1, _r["n"]
        _r["alerts"][0]["note"] = _note.replace(
            "ترجمة المدخل 7673 ترجمته 6947", "ترجمة المدخل 7673 برقم الترجمة 6947")
print("FIX 1: parts A/B history variant ترجمته 6947 -> برقم الترجمة 6947 (7670-7677)")

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# All four parts carry the 2-covered + deferred clause (asserted via PART_CLAUSE below).
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7701", "234", "7704", "769", "7669", "271", "7689", "272", "7502", "262", "7627", "270", "269", "273"):
        assert _cov in _note, (rec["n"], "covered token missing", _cov)
print("COVERED: 2 covered (7701<-234, 7704<-769) + deferred 271/272 remaining / 262 closed covered / 270 closed new / no new deferral, in all 16 notes")

# HISTORY_475 = HISTORY_474 (stored, hashes/TK normalised) + the new survey
# sentences (breaks 584/585/586/587+588), with the stored file's two hash
# signs and «(TK 6947)» normalised away in memory (STEP 0b; drafts already
# carry the normalised form, parts A/B unified by FIX 1 above).
HISTORY_474_STORED = open(os.path.join(ROOT, "tmp", "474", "HISTORY_474.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_475 = 'ثم جسم إسلام ويب 8357 وهم يزيد بن عبد الله بن عمير مولى آبي اللحم بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1343 من الترجمة 7015 ثم جسم إسلام ويب 8363 إحالة يزيد بن عبد الرحمن بن أذينة أبو كثير السحيمي يأتي في الكنى بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1344 من الترجمة 7020 ثم جسم إسلام ويب 8365 إحالة يزيد بن عبد الرحمن بن أبي سلامة أبو خالد الدالاني يأتي في الكنى بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1345 من الترجمة 7021 ثم جسما إسلام ويب 8377 إحالة يزيد بن عطارد أبو البزري يأتي في الكنى و8378 إحالة يزيد بن عمر أبو عبد الله التميمي يأتي في الكنى بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1347 من الترجمة 7032'
HISTORY_475 = HISTORY_474_STORED.replace("المؤجل #270", "المؤجل 270").replace("المؤجل #262", "المؤجل 262").replace("(TK 6947)", "برقم الترجمة 6947") + " " + NEW_SENTENCES_475
HISTORY_475_STORED = open(os.path.join(ROOT, "tmp", "475", "HISTORY_475.txt"), encoding="utf-8").read().strip()
assert HISTORY_475_STORED.count("#") == 2 and "المؤجل #270" in HISTORY_475_STORED and "المؤجل #262" in HISTORY_475_STORED and "(TK 6947)" in HISTORY_475_STORED, "STEP 0b: stored HISTORY_475 expected to carry two hashes + (TK 6947) (normalised in memory)"
assert HISTORY_475_STORED.startswith(HISTORY_474_STORED), "HISTORY_475 must start with HISTORY_474 verbatim"
assert HISTORY_475_STORED.replace("المؤجل #270", "المؤجل 270").replace("المؤجل #262", "المؤجل 262").replace("(TK 6947)", "برقم الترجمة 6947") == HISTORY_475, "HISTORY_475 file (normalised) must equal HISTORY_474 (normalised) + the new sentences"
print("HISTORY_475 stored (hashes + TK parens normalised in memory) == canonical (HISTORY_474 + the new sentences)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
# Canonical fracture clauses from BREAKS_475.json, with break 525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering475.py scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num475D', os.path.join(ROOT, "tmp", "475", "D", "numbering475.py"))
num475D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num475D)
dist_phrase = num475D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "475", "BREAKS_475.json"), encoding="utf-8"))
_BREAKS_474 = json.load(open(os.path.join(ROOT, "tmp", "474", "BREAKS_474.json"), encoding="utf-8"))
assert len(_BREAKS) == 133 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 588
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_475['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 583} == _BREAKS_474, \
    "BREAKS_475 must extend BREAKS_474 with exactly breaks 584-588"
assert "صفحة إسلام ويب 8357" in _BREAKS["584"] and "صفحة إسلام ويب 8363" in _BREAKS["585"] and "صفحة إسلام ويب 8365" in _BREAKS["586"] and "صفحة إسلام ويب 8377" in _BREAKS["587"] and "صفحة إسلام ويب 8378" in _BREAKS["588"]
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break 525 normalised ب->ج in memory (BREAKS_475.json left untouched)")
# «لم يكتب بعد» survives ONLY in breaks 476, 480 and 520 (as in 474).
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))))
assert len(FRACTURES) == 133 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 588

def fracture_span(entry):
    parts = []
    for num, iw, text, ba, bb in FRACTURES:
        if entry <= ba:
            ph = dist_phrase('بعد', ba - entry)
        elif entry < bb:
            ph = dist_phrase('قبل', 0)
        else:
            ph = dist_phrase('قبل', entry - bb)
        parts.append('والكسر %d صفحة إسلام ويب %d %s %s بين المدخلين %d و%d'
                     % (num, iw, text, ph, ba, bb))
    return ' '.join(parts)

# Box-order step (458 FIX 6): reorder boxes to al-Mizzi (full-list)
# order where a part ordered them by fame; patch the kept-names
# enumerations in the «القائمتان» note to match.
for rec in records:
    n = rec["n"]
    fl = full_lists[str(n)]
    for kind in ("shuyukh", "talamid"):
        full_names = [x["name"] for x in fl[kind]]
        box = rec[kind]
        idx = [full_names.index(x["name"]) for x in box]
        if idx != sorted(idx):
            old_names = [x["name"] for x in box]
            box.sort(key=lambda x: full_names.index(x["name"]))
            new_names = [x["name"] for x in box]
            print(f"BOX-ORDER {n} {kind}: box reordered to al-Mizzi order")
            q = [a for a in rec["alerts"] if a["name"] == "القائمتان"]
            assert q, (n, "no القائمتان alert for box-order fix")
            qnote = q[0]["note"]
            old_join, new_join = " و".join(old_names), " و".join(new_names)
            assert qnote.count(old_join) == 1, (n, kind, "kept enumeration not found once")
            q[0]["note"] = qnote.replace(old_join, new_join)
            print(f"BOX-ORDER {n} {kind}: القائمتان kept-names enumeration reordered to match")

# Covered clause (2 covered) + deferred clause (271/272 remaining,
# 262 closed covered, 270 closed new; 269 active, next 273) — exact per part.
PART_CLAUSE = {
    'A': 'والمدخلان المغطيان في الدفعة 7701 يزيد بن أبي حبيب مغطى بالراوي 234 و7704 يزيد بن حميد الضبعي مغطى بالراوي 769 ولا مؤجل جديد في المدى والمؤجل 271 يحيى بن يحيى بن كثير الليثي القرطبي مدخله 7669 باق والمؤجل 272 يزيد بن أمية آخر مدخله 7689 باق وأغلق المؤجل 262 يحيى بن أبي إسحاق الهنائي مدخله 7502 مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 يحيى بن قيس الكندي مدخله 7627 جديدا بالراوي 7663 والمؤجلون الفعالون 269 والتالي 273',
    'B': 'والمدخلان المغطيان في الدفعة المدخل 7701 يزيد بن أبي حبيب مغطى بالراوي 234 والمدخل 7704 يزيد بن حميد الضبعي أبو التياح مغطى بالراوي 769 والجديد السادس عشر المدخل 7708 يزيد بن خالد بن يزيد بن موهب مكتوب بالراوي 7685 في الجزء د ولا مؤجل جديد في هذه الدفعة والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باق والمؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي أغلق مغطى بالراوي 7657 والمؤجل 270 المدخل 7627 يحيى بن قيس الكندي أغلق جديدا بالراوي 7663 في الجزء ج في موضعه بين المدخلين 7681 و7682 والمؤجلون الفعالون 269 والمؤجل التالي 273',
    'C': 'والمغطاة في مدى الدفعة اثنتان المدخل 7701 يزيد بن أبي حبيب مغطى بالراوي 234 والمدخل 7704 يزيد بن حميد أبو التياح الضبعي مغطى بالراوي 769 ولا مؤجل جديد بالاسم في الدفعة 475 والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باقيا والمؤجل 272 المدخل 7689 يزيد بن أمية آخر جديدا في الدفعة 474 والمؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي أغلق مغطى بالراوي 7657 يحيى بن يزيد الهنائي والمؤجل 270 المدخل 7627 يحيى بن قيس الكندي أغلق جديدا بالراوي 7663 في موضعه بين المدخلين 7681 و7682 والمؤجلون الفعّالون 269 والتالي 273',
    'D': 'والمدخلان المغطيان في الدفعة المدخل 7701 يزيد بن أبي حبيب مغطى بالراوي 234 والمدخل 7704 يزيد بن حميد الضبعي أبو التياح مغطى بالراوي 769 ولا مؤجل جديد بالاسم في هذا المدى إذ رؤوس التراجم متسلسلة بلا فجوة وبلا جسم بلا رقم بينها والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق مؤجلا والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال وأغلق المؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 المدخل 7627 يحيى بن قيس الكندي جديدا بالراوي 7663 في الجزء ج فالمؤجلون الفعالون 269 والتالي 273',
}
TAIL_BY_N = {
    7670: 'والأجسام حية من مسح 474 ونص التقريب حي من الشاملة 525',
    7671: 'والأجسام حية من مسح 474 ونص التقريب حي من الشاملة 525',
    7672: 'والأجسام حية من مسح 474 ونص التقريب حي من الشاملة 525',
    7673: 'والأجسام حية من مسح 474 ونص التقريب حي من الشاملة 526',
    7674: 'والأجسام حية من مسح 474 ونص التقريب حي من الشاملة 526',
    7675: 'والأجسام حية من مسح 474 ونص التقريب حي من الشاملة 526',
    7676: 'والأجسام حية من مسح 474 ونص التقريب حي من الشاملة 526',
    7677: 'والأجسام حية من مسح 474 ونص التقريب حي من الشاملة 526',
    7678: 'والأجسام حية من مسح 474 ونص التقريب حي من الشاملة 526',
    7679: 'والأجسام حية من مسح 474 ونص التقريب حي من الشاملة 526',
    7680: 'والأجسام حية من مسح 474 ونص التقريب حي من الشاملة 526',
    7681: 'والأجسام حية من مسح 474 ونص التقريب حي من الشاملة 526',
    7682: 'والأجسام حية من مسح 474 ونص التقريب حي من الشاملة 526',
    7683: 'والأجسام حية من مسح 474 ونص التقريب حي من الشاملة 526',
    7684: 'والأجسام حية من مسح 474 ونص التقريب حي من الشاملة 526',
    7685: 'والأجسام حية من مسح 474 ونص التقريب حي من الشاملة 526',
}
ORDINAL = {
    7670: 'الأول',
    7671: 'الثاني',
    7672: 'الثالث',
    7673: 'الرابع',
    7674: 'الخامس',
    7675: 'السادس',
    7676: 'السابع',
    7677: 'الثامن',
    7678: 'التاسع',
    7679: 'العاشر',
    7680: 'الحادي عشر',
    7681: 'الثاني عشر',
    7682: 'الثالث عشر',
    7683: 'الرابع عشر',
    7684: 'الخامس عشر',
    7685: 'السادس عشر',
}
for rec in records:
    _num = rec["alerts"][0]
    p = part_of[rec["n"]]
    assert TAIL_BY_N[rec["n"]] in _num["note"] and _num["note"].endswith(TAIL_BY_N[rec["n"]]), \
        (rec["n"], "batch tail missing/wrong")
    assert PART_CLAUSE[p] in _num["note"], (rec["n"], "covered/deferred clause missing")
    assert "هذا هو الجديد %s في الدفعة" % ORDINAL[rec["n"]] in _num["note"], \
        (rec["n"], "ordinal marker wrong")

# Deslash guard (458 FIX 7).
_SLASH_RE = re.compile(r'(\d+)/(\d+)')
def _deslash(note):
    while _SLASH_RE.search(note):
        note = _SLASH_RE.sub(r'\1 و\2', note)
    return note
for rec in records:
    _num = rec["alerts"][0]
    assert _num["name"] == "ترقيم تراجم المزي والتقريب", (rec["n"], _num["name"])
    if "/" in _num["note"]:
        _num["note"] = _deslash(_num["note"])
        print(f"DESLASH {rec['n']}: numbering-note tail deslashed")

# Covered/deferred clauses present in every note.
for rec in records:
    _num = rec["alerts"][0]
    p = part_of[rec["n"]]
    assert PART_CLAUSE[p] in _num["note"], (rec["n"], "covered/deferred clause missing")
    _ci = _num["note"].find(PART_CLAUSE[p]) + len(PART_CLAUSE[p])
    _ni = _num["note"].find("هذا هو الجديد", _ci)
    assert _ni > _ci, (rec["n"], "new-number marker missing after covered clause")
    _seg = _num["note"][_num["note"].find(PART_CLAUSE[p]):_ni]
    assert "269" in _seg and "273" in _seg, \
        (rec["n"], "deferred clause missing/incomplete", _seg)
print("COVERED/DEFERRED: covered clause (2 covered) + deferred clause (271/272 remaining, 262 closed covered, 270 closed new; 269 active, next 273) in all 16 notes")

# النبي محمد is shaykh of 7677 alone (صحابي); of none of the other fifteen.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert ("النبي محمد" in _names) == (rec["n"] == 7677), (rec["n"], _names)
    assert "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset); all TK entry-726, IW TK+1339
MAP = {
    7670: (7691, 6965, 8304, 525, 726, 1339),
    7671: (7692, 6966, 8305, 525, 726, 1339),
    7672: (7693, 6967, 8306, 525, 726, 1339),
    7673: (7694, 6968, 8307, 526, 726, 1339),
    7674: (7695, 6969, 8308, 526, 726, 1339),
    7675: (7696, 6970, 8309, 526, 726, 1339),
    7676: (7697, 6971, 8310, 526, 726, 1339),
    7677: (7698, 6972, 8311, 526, 726, 1339),
    7678: (7699, 6973, 8312, 526, 726, 1339),
    7679: (7700, 6974, 8313, 526, 726, 1339),
    7680: (7702, 6976, 8315, 526, 726, 1339),
    7681: (7703, 6977, 8316, 526, 726, 1339),
    7682: (7705, 6979, 8318, 526, 726, 1339),
    7683: (7706, 6980, 8319, 526, 726, 1339),
    7684: (7707, 6981, 8320, 526, 726, 1339),
    7685: (7708, 6982, 8321, 526, 726, 1339),
}

# FIX 1 above; SPAN unification expected (tens grammar, see docstring);
# no other assemble fix unless BOX-ORDER/DESLASH prints (documented in audit).

trimmed, full = [], []
for rec0 in records:
    rec = copy.deepcopy(rec0)
    n = rec["n"]
    entry, tk, iw, sh, off = MAP[n][0], MAP[n][1], MAP[n][2], MAP[n][3], MAP[n][4]
    iwoff = MAP[n][5]
    assert (off is None or entry - off == tk) and tk + iwoff == iw, (n, "offset arithmetic")
    assert rec["gauge"] == 0, (n, "gauge")
    assert len(rec["shuyukh"]) <= 6 and len(rec["talamid"]) <= 6, (n, "box > 6")
    assert len(rec["alerts"]) == 5, (n, "alerts != 5")
    assert rec["chain"][rec["hi"]] == rec["name"], (n, "chain centre")
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_475 + " و" or note[s:e].rstrip() == HISTORY_475, (n, "draft history is not canonical HISTORY_475")
    # Rebuild the break span from BREAKS_475.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_475.json canonical text")
    note = _head + _new_span + _tail
    assert "مكتوب بالراوي 7311 في الجزء ب" not in note, (n, "stale 525 الجزء ب survives")
    assert "مكتوب بالراوي 7311 في الجزء ج" in note, (n, "525 الجزء ج missing")
    # Break clauses in numeric order.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 589)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 589)), (n, "breaks not sorted")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(iwoff)) + (() if off is None else (str(off),)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_475 in note, (n, "no new history sentences")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 133, (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert "269" in _seg and "273" in _seg, (n, "deferred clause missing", _seg)
    _sh = [x["name"] for x in rec["shuyukh"]]
    _ta = [x["name"] for x in rec["talamid"]]
    if rec["hi"] > 0:
        prev = rec["chain"][rec["hi"] - 1]
        assert prev in _sh or prev == "رسول الله" or prev == "النبي محمد", (n, "chain head not in shuyukh")
    if rec["hi"] < len(rec["chain"]) - 1:
        assert rec["chain"][rec["hi"] + 1] in _ta, (n, "chain next not in talamid")
    _first, _last = rec["chain"][0], rec["chain"][-1]
    assert _first in _sh or _first == "رسول الله" or _first == "النبي محمد" or _first == rec["name"], (n, "chain first not in shuyukh")
    assert _last in _ta or _last == rec["name"] or _last == "رسول الله" or _last == "النبي محمد", (n, "chain last not in talamid")
    for s_ in rec["shuyukh"] + rec["talamid"]:
        assert s_["status"] in ("thabit", "mukhtalaf", "mursal"), (n, s_)
    fl = full_lists[str(n)]
    rec["shuyukh_full"] = copy.deepcopy(fl["shuyukh"])
    rec["talamid_full"] = copy.deepcopy(fl["talamid"])
    full_sh = [s["name"] for s in rec["shuyukh_full"]]
    full_ta = [t["name"] for t in rec["talamid_full"]]
    for kind, flist, bx in (("shuyukh", full_sh, _sh), ("talamid", full_ta, _ta)):
        idx = [flist.index(b) for b in bx]
        assert idx == sorted(idx), (n, kind, "box order violates al-Mizzi order")
    drop_sh = [x for x in full_sh if x not in _sh]
    drop_ta = [x for x in full_ta if x not in _ta]
    dropped_status = {s["name"]: s["status"] for s in rec["shuyukh_full"] + rec["talamid_full"]}
    nonthabit_dropped = [x for x in drop_sh + drop_ta if dropped_status[x] != "thabit"]
    if nonthabit_dropped:
        print(f"  NOTE {n}: dropped non-thabit (documented): {[(x, dropped_status[x]) for x in nonthabit_dropped]}")
    q = [a for a in rec["alerts"] if a["name"] == "القائمتان"]
    assert q, (n, "no القائمتان alert")
    qnote = q[0]["note"]
    if len(full_sh) >= 2 and len(full_ta) >= 2:
        assert str(len(full_sh)) in qnote and str(len(full_ta)) in qnote, (n, "counts missing in القائمتان")
    for x in drop_sh + drop_ta:
        assert x in qnote, (n, "dropped name not documented:", x)
    assert not re.search(r"أبا(?![\u0600-\u06FF])", qnote), (n, "أبا in القائمتان")
    for a in rec["alerts"]:
        for field in ("name", "note"):
            v = a[field]
            assert "=" not in v and "#" not in v and "/" not in v, (n, a["name"], field)
        assert a["name"] and a["note"], (n, "empty alert")
    assert rec["alerts"][-1]["name"] == "وفيات الصناديق", (n, rec["alerts"][-1]["name"])
    trec = copy.deepcopy(rec)
    del trec["shuyukh_full"], trec["talamid_full"]
    trimmed.append(trec)
    frec = copy.deepcopy(rec)
    frec["shuyukh"] = frec.pop("shuyukh_full")
    frec["talamid"] = frec.pop("talamid_full")
    full.append(frec)
    print(f"{n}: entry {entry} TK {tk} IW {iw} Shamela {sh} | sh {len(_sh)}/{len(full_sh)} "
          f"ta {len(_ta)}/{len(full_ta)} dropped {len(drop_sh)+len(drop_ta)} alerts {len(rec['alerts'])} "
          f"hi {rec['hi']} chain {len(rec['chain'])}")

def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_475 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_475 + " و" or list(spans)[0].rstrip() == HISTORY_475, "history span is not canonical"
print("HISTORY_475 identical in all 16 (HISTORY_474 + the new sentences, hashes normalised)")

# Visible-field scan: no equals sign and no hash sign in any string value.
def _scan(o, path):
    if isinstance(o, str):
        assert "=" not in o and "#" not in o, (path, o[:120])
    elif isinstance(o, dict):
        for k, v in o.items():
            _scan(v, path + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            _scan(v, "%s[%d]" % (path, i))
for r in trimmed + full:
    _scan(r, str(r["n"]))
print("SCAN: no equals sign and no hash sign in any string value of the 16 records")

# Tallies against the survey expectation (printed, and asserted here so a
# silent drift cannot pass assembly).
_jarh = {"literal": 0, "formulated": 0, "unmentioned": 0}
_hadith = {"text": 0, "topic": 0, "none": 0}
_deaths = {"numeric": 0, "textual": 0, "none": 0}
JARH_LITERAL = {7671, 7673, 7675, 7676, 7678, 7679, 7681, 7683, 7684}
JARH_FORMULATED = {7672, 7674, 7685}  # Ibn Hibban alone (7685 + خشوع description)
JARH_UNKNOWN = {7670, 7677, 7680, 7682}
HADITH_TEXT = {7670, 7674, 7676, 7677, 7678, 7679}
HADITH_TOPIC = set()
HADITH_NONE = set(range(7670, 7686)) - HADITH_TEXT - HADITH_TOPIC
DEATH_NUMERIC = {7679, 7685}
DEATH_TEXTUAL = {7677, 7681}
DEATH_UNKNOWN = set(range(7670, 7686)) - DEATH_NUMERIC - DEATH_TEXTUAL
for r in trimmed:
    if r["n"] in JARH_UNKNOWN:
        assert r["jarh"].startswith("غير مذكور"), r["n"]
        _jarh["unmentioned"] += 1
    elif r["n"] in JARH_FORMULATED:
        _jarh["formulated"] += 1
    else:
        assert r["n"] in JARH_LITERAL, r["n"]
        _jarh["literal"] += 1
    if r["n"] in HADITH_NONE:
        assert r["hadith"].startswith("لم يرد في ترجمته عند المزي حديث"), (r["n"], r["hadith"][:80])
        _hadith["none"] += 1
    elif r["n"] in HADITH_TOPIC:
        _hadith["topic"] += 1
    else:
        assert r["n"] in HADITH_TEXT, r["n"]
        _hadith["text"] += 1
    if r["n"] in DEATH_UNKNOWN:
        assert r["death"] == "غير مذكورة", (r["n"], r["death"])
        _deaths["none"] += 1
    elif r["n"] in DEATH_NUMERIC:
        assert re.search(r"\d", r["death"]), (r["n"], r["death"])
        _deaths["numeric"] += 1
    else:
        _deaths["textual"] += 1
_full_sh = sum(len(r["shuyukh"]) for r in full)
_full_ta = sum(len(r["talamid"]) for r in full)
_box_sh = sum(len(r["shuyukh"]) for r in trimmed)
_box_ta = sum(len(r["talamid"]) for r in trimmed)
_alerts = sum(len(r["alerts"]) for r in trimmed)
print("TALLY jarh literal/formulated/unmentioned:", _jarh["literal"], _jarh["formulated"], _jarh["unmentioned"], "(expected 9/3/4)")
print("TALLY hadith text/topic/none:", _hadith["text"], _hadith["topic"], _hadith["none"], "(expected 6/0/10)")
print("TALLY deaths numeric/textual/none:", _deaths["numeric"], _deaths["textual"], _deaths["none"], "(expected 2/2/12)")
print("TALLY relations full sh/ta:", _full_sh, _full_ta, "boxes:", _box_sh, _box_ta,
      "dropped:", _full_sh - _box_sh, _full_ta - _box_ta, "(expected full 69/89, boxes 46/47, dropped 23/42)")
print("TALLY alerts:", _alerts, "(expected 80)")
assert (_jarh["literal"], _jarh["formulated"], _jarh["unmentioned"]) == (9, 3, 4), _jarh
assert (_hadith["text"], _hadith["topic"], _hadith["none"]) == (6, 0, 10), _hadith
assert (_deaths["numeric"], _deaths["textual"], _deaths["none"]) == (2, 2, 12), _deaths
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (69, 89, 46, 47), (_full_sh, _full_ta, _box_sh, _box_ta)
assert _alerts == 80, _alerts

out = os.path.join(ROOT, "data", "batch475.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch475_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE475 OK")
