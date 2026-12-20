#!/usr/bin/env python3
"""assemble473.py — assembles data/batch473.json + data/full_lists_archive/batch473_full.json
from the four part drafts (A: 7638-7641, B: 7642-7645, C: 7646-7649, D: 7650-7653).
Composition (tmp/473/survey473.md): entries 7649-7667 (19 entries)
= 16 new (7638-7653) + 3 covered (7651<-57, 7663<-1167, 7664<-624)
+ 0 deferred in range; deferred 270 (entry 7627) closed new by its late
TK 6956 tarjama (written in 474 between entries 7681/7682), deferred 271
(entry 7669) in the 474 boundary; 269 active, next 272.
Offsets: TK entry-725 and IW TK+1336 throughout; Shamela 523 (7638-7650),
524 (7651-7653) — the survey composition table's 524 for 7643-7649 is
superseded by the live pages (523 holds entries 7645-7662).
Breaks 578 (IW 8292), 579 (IW 8293), 580 (IW 8296) recorded in 473,
positions in the 474 range (125 total 456-580).
GATE: batch 472 assembled (data/batch472.json present; no render/merge here).
STEP 0: BREAKS_473.json still carries break 525 stale «في الجزء ب»
(correct «في الجزء ج»); drafts already carry «ج». Normalised IN MEMORY.
BREAKS_473 = BREAKS_472 + breaks 578,579,580 exactly.
STEP 0b: HISTORY_473.txt carries one hash sign («المؤجل #270») which
renders as tofu (343 lesson); drafts carry «المؤجل 270». Normalised
IN MEMORY; the stored file is left untouched.
FIX 1 (coordinator): box death of Yahya ibn al-Mutawakkil al-Bahili in
7653 talamid was «غير مذكورة» in part D (no governing record then);
his governing record 7626 in the now-assembled batch472 gives
«مات بالمصيصة» — patched in box and full archive, documented in audit.
Expected tallies: jarh 12 literal / 2 formulated / 2 unmentioned;
hadith 5 text / 0 topic / 11 none; deaths 4 numeric / 1 textual / 11 none;
relations full 166 shuyukh / 151 talamid, boxes 66 / 73, dropped 100 / 78;
alerts 80 (5 each). Non-thabit displayed, none dropped: mukhtalaf
7638 al-Irbad, 7645 Wada'a + Wahb ibn Wahb, 7649 Isma'il ibn Raja';
mursal 7649 Abd Allah ibn Mas'ud.
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: 473 is built only after 472 is assembled (merge order).
assert os.path.exists(os.path.join(ROOT, "data", "batch472.json")), \
    "GATE: data/batch472.json missing — 472 must be assembled before 473 is assembled"
def load(p):
    with open(os.path.join(ROOT, "tmp", "473", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "473", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7638, 7654)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7638, 7654)}, set(full_lists)

# FIX 1 (coordinator): governing record 7626 (batch472, now assembled)
# gives Yahya ibn al-Mutawakkil al-Bahili death «مات بالمصيصة»; part D
# left «غير مذكورة» with no governing record at writing time and flagged
# it for the coordinator. Patch box + full archive; nothing else.
_fix_rec = next(r for r in records if r["n"] == 7653)
_fix_box = [x for x in _fix_rec["talamid"] if x["name"] == "يحيى بن المتوكل الباهلي"]
_fix_full = [x for x in full_lists["7653"]["talamid"] if x["name"] == "يحيى بن المتوكل الباهلي"]
assert len(_fix_box) == 1 and len(_fix_full) == 1, (_fix_box, _fix_full)
assert _fix_box[0]["death"] == "غير مذكورة" and _fix_full[0]["death"] == "غير مذكورة", (_fix_box, _fix_full)
_fix_box[0]["death"] = "مات بالمصيصة"
_fix_full[0]["death"] = "مات بالمصيصة"
print("FIX 1: 7653 talmid Yahya ibn al-Mutawakkil al-Bahili box/full death غير مذكورة -> مات بالمصيصة (governing record 7626, batch472)")

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# All four parts carry the 3-covered + deferred clause (asserted via PART_CLAUSE below).
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7651", "57", "7663", "1167", "7664", "624", "7627", "270", "7669", "271", "269", "272"):
        assert _cov in _note, (rec["n"], "covered token missing", _cov)
print("COVERED: 3 covered (7651<-57, 7663<-1167, 7664<-624) + deferred 270 closed new / 271 boundary, in all 16 notes")

# HISTORY_473 = HISTORY_472 (stored) + the four new survey sentences
# (entry 7669 deferral, TK 6956 al-Kindi, breaks 578/579, break 580),
# with the stored file's single hash sign normalised away in memory
# (STEP 0b; drafts already carry «المؤجل 270» without the hash).
HISTORY_472_STORED = open(os.path.join(ROOT, "tmp", "472", "HISTORY_472.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_473 = 'ثم في الدفعة 473 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي تمييز بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 726 من المدخل 7670 ثم الترجمة 6956 يحيى الكندي ترجمة المدخل 7627 يحيى بن قيس الكندي المؤجل 270 في موضعها المتأخر بعد الترجمة 6955 فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 725 من المدخل 7682 ثم جسما إسلام ويب 8292 إحالة يحيى البكاء هو ابن مسلم و8293 إحالة يحيى الجابر هو ابن عبد الله بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1338 من الترجمة 6956 ثم جسم إسلام ويب 8296 إحالة يزداد بن فساءة ويقال أزداد بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1339 من الترجمة 6958'
HISTORY_473 = HISTORY_472_STORED + " " + NEW_SENTENCES_473
HISTORY_473_STORED = open(os.path.join(ROOT, "tmp", "473", "HISTORY_473.txt"), encoding="utf-8").read().strip()
assert HISTORY_473_STORED.count("#") == 1 and "المؤجل #270" in HISTORY_473_STORED, "STEP 0b: stored HISTORY_473 expected to carry the single hash (normalised in memory)"
assert HISTORY_473_STORED.replace("المؤجل #270", "المؤجل 270") == HISTORY_473, "HISTORY_473 file (hash normalised) must equal HISTORY_472 + the four new sentences"
print("HISTORY_473 stored (hash normalised in memory) == canonical (HISTORY_472 + the four new sentences)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
# Canonical fracture clauses from BREAKS_473.json, with break 525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering473.py scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num473D', os.path.join(ROOT, "tmp", "473", "D", "numbering473.py"))
num473D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num473D)
dist_phrase = num473D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "473", "BREAKS_473.json"), encoding="utf-8"))
_BREAKS_472 = json.load(open(os.path.join(ROOT, "tmp", "472", "BREAKS_472.json"), encoding="utf-8"))
assert len(_BREAKS) == 125 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 580
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_473['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 577} == _BREAKS_472, \
    "BREAKS_473 must extend BREAKS_472 with exactly breaks 578, 579 and 580"
assert "صفحة إسلام ويب 8292" in _BREAKS["578"] and "صفحة إسلام ويب 8293" in _BREAKS["579"] and "صفحة إسلام ويب 8296" in _BREAKS["580"]
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break 525 normalised ب->ج in memory (BREAKS_473.json left untouched)")
# «لم يكتب بعد» survives ONLY in breaks 476, 480 and 520 (as in 472).
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))))
assert len(FRACTURES) == 125 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 580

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

# Covered clause (3 covered) + deferred clause (270 closed new,
# 271 boundary; 269 active, next 272) — exact clause per part.
PART_CLAUSE = {
    'A': 'والمداخل المغطاة في الدفعة 7651 يحيى بن معين مغطى بالراوي 57 و7663 يحيى بن واضح مغطى بالراوي 1167 و7664 يحيى بن وثاب الأسدي مغطى بالراوي 624 ولا مؤجل جديد بالاسم داخل مدى الدفعة والمؤجل 270 يحيى بن قيس الكندي مدخله 7627 أغلق جديدا بترجمته المتأخرة 6956 ويكتب في الدفعة 474 بين المدخلين 7681 و7682 والمؤجل 271 يحيى بن يحيى بن كثير الليثي مدخله 7669 في حدودية الدفعة 474 والمؤجلون الفعالون 269 والتالي 272',
    'B': 'والمداخل المغطاة في الدفعة ثلاثة المدخل 7651 يحيى بن معين مغطى بالراوي 57 والمدخل 7663 يحيى بن واضح الأنصاري أبو تميلة مغطى بالراوي 1167 والمدخل 7664 يحيى بن وثاب الأسدي مغطى بالراوي 624 والجديد السادس عشر المدخل 7667 يحيى بن الوليد الطائي مكتوب بالراوي 7653 في الجزء د ولا مؤجل جديد بالاسم داخل المدى والمؤجل 270 أغلق جديدا بترجمة المدخل 7627 يحيى بن قيس الكندي المرقمة 6956 فيكتب في الدفعة 474 في موضعه بين المدخلين 7681 و7682 والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي في حدودية الدفعة 474 والمؤجلون الفعالون 269 والمؤجل التالي 272',
    'C': 'والمغطاة في مدى الدفعة ثلاثة المدخل 7651 يحيى بن معين بن عون الغطفاني مغطى بالراوي 57 والمدخل 7663 يحيى بن واضح الأنصاري أبو تميلة مغطى بالراوي 1167 والمدخل 7664 يحيى بن وثاب الأسدي مغطى بالراوي 624 والمؤجلون بالاسم في الدفعة 473 لا مؤجل جديد في المدى والمؤجل 270 المدخل 7627 يحيى بن قيس الكندي أغلق جديدا بترجمته المتأخرة 6956 ويكتب في الدفعة 474 في موضعه بين المدخلين 7681 و7682 والمدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي المؤجل 271 في حدودية الدفعة 474 والمؤجلون الفعّالون 269 والتالي 272',
    'D': 'والمداخل المغطاة في الدفعة 7651 يحيى بن معين بن عون الغطفاني مغطى بالراوي 57 و7663 يحيى بن واضح الأنصاري أبو تميلة مغطى بالراوي 1167 و7664 يحيى بن وثاب الأسدي مغطى بالراوي 624 ولا مؤجل جديد بالاسم داخل مدى الدفعة والمؤجل 270 المدخل 7627 يحيى بن قيس الكندي أغلق جديدا بترجمته المرقمة 6956 في موضعها المتأخر ويكتب في الدفعة 474 في موضعه بين المدخلين 7681 و7682 والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي في حدودية الدفعة التالية بلا ترجمة مستقلة مرقمة في تهذيب الكمال فالمؤجلون الفعالون 269 والتالي 272',
}
TAIL_BY_N = {
    7638: 'والأجسام حية من مسح 472 و473 ونص التقريب حي من الشاملة 523',
    7639: 'والأجسام حية من مسح 472 و473 ونص التقريب حي من الشاملة 523',
    7640: 'والأجسام حية من مسح 472 و473 ونص التقريب حي من الشاملة 523',
    7641: 'والأجسام حية من مسح 472 و473 ونص التقريب حي من الشاملة 523',
    7642: 'والجسم حي من مسح 472 ونص التقريب حي من الشاملة 523',
    7643: 'والجسم حي من مسح 473 ونص التقريب حي من الشاملة 523',
    7644: 'والجسم حي من مسح 473 ونص التقريب حي من الشاملة 523',
    7645: 'والجسم حي من مسح 473 ونص التقريب حي من الشاملة 523',
    7646: 'والأجسام حية من مسح 473 ونص التقريب حي من الشاملة 523',
    7647: 'والأجسام حية من مسح 473 ونص التقريب حي من الشاملة 523',
    7648: 'والأجسام حية من مسح 473 ونص التقريب حي من الشاملة 523',
    7649: 'والأجسام حية من مسح 473 ونص التقريب حي من الشاملة 523',
    7650: 'والأجسام حية من مسح 472 و473 ونص التقريب حي من الشاملة 523',
    7651: 'والأجسام حية من مسح 472 و473 ونص التقريب حي من الشاملة 524',
    7652: 'والأجسام حية من مسح 472 و473 ونص التقريب حي من الشاملة 524',
    7653: 'والأجسام حية من مسح 472 و473 ونص التقريب حي من الشاملة 524',
}
ORDINAL = {
    7638: 'الأول',
    7639: 'الثاني',
    7640: 'الثالث',
    7641: 'الرابع',
    7642: 'الخامس',
    7643: 'السادس',
    7644: 'السابع',
    7645: 'الثامن',
    7646: 'التاسع',
    7647: 'العاشر',
    7648: 'الحادي عشر',
    7649: 'الثاني عشر',
    7650: 'الثالث عشر',
    7651: 'الرابع عشر',
    7652: 'الخامس عشر',
    7653: 'السادس عشر',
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
    assert "269" in _seg and "272" in _seg, \
        (rec["n"], "deferred clause missing/incomplete", _seg)
print("COVERED/DEFERRED: covered clause (3 covered) + deferred clause (270 closed new, 271 boundary; 269 active, next 272) in all 16 notes")

# النبي محمد is shaykh of none of 7638-7653.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "النبي محمد" not in _names, (rec["n"], _names)
    assert "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7638: (7649, 6924, 8260, 523, 725, 1336),
    7639: (7650, 6925, 8261, 523, 725, 1336),
    7640: (7652, 6927, 8263, 523, 725, 1336),
    7641: (7653, 6928, 8264, 523, 725, 1336),
    7642: (7654, 6929, 8265, 523, 725, 1336),
    7643: (7655, 6930, 8266, 523, 725, 1336),
    7644: (7656, 6931, 8267, 523, 725, 1336),
    7645: (7657, 6932, 8268, 523, 725, 1336),
    7646: (7658, 6933, 8269, 523, 725, 1336),
    7647: (7659, 6934, 8270, 523, 725, 1336),
    7648: (7660, 6935, 8271, 523, 725, 1336),
    7649: (7661, 6936, 8272, 523, 725, 1336),
    7650: (7662, 6937, 8273, 523, 725, 1336),
    7651: (7665, 6940, 8276, 524, 725, 1336),
    7652: (7666, 6941, 8277, 524, 725, 1336),
    7653: (7667, 6942, 8278, 524, 725, 1336),
}

# FIX 1 above; no other assemble fix unless a check below prints SPAN/BOX-ORDER/DESLASH (documented in audit).

trimmed, full = [], []
for rec0 in records:
    rec = copy.deepcopy(rec0)
    n = rec["n"]
    entry, tk, iw, sh, off = MAP[n][0], MAP[n][1], MAP[n][2], MAP[n][3], MAP[n][4]
    iwoff = MAP[n][5]
    assert entry - off == tk and tk + iwoff == iw, (n, "offset arithmetic")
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
    assert note[s:e].rstrip() == HISTORY_473 + " و" or note[s:e].rstrip() == HISTORY_473, (n, "draft history is not canonical HISTORY_473")
    # Rebuild the break span from BREAKS_473.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_473.json canonical text")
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
    assert sorted(_nums) == list(range(456, 581)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 581)), (n, "breaks not sorted")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off), str(iwoff)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_473 in note, (n, "no new history sentences")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 125, (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert "269" in _seg and "272" in _seg, (n, "deferred clause missing", _seg)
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
assert len(spans) == 1, f"HISTORY_473 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_473 + " و" or list(spans)[0].rstrip() == HISTORY_473, "history span is not canonical"
print("HISTORY_473 identical in all 16 (HISTORY_472 + the four new sentences, hash normalised)")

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
JARH_LITERAL = {7638, 7639, 7640, 7642, 7643, 7644, 7645, 7646, 7647, 7649, 7650, 7653}
JARH_FORMULATED = {7641, 7652}  # Ibn Hibban alone
JARH_UNKNOWN = {7648, 7651}
HADITH_TEXT = {7638, 7644, 7645, 7650, 7651}
HADITH_TOPIC = set()
HADITH_NONE = set(range(7638, 7654)) - HADITH_TEXT - HADITH_TOPIC
DEATH_NUMERIC = {7640, 7643, 7645, 7646}
DEATH_TEXTUAL = {7644}
DEATH_UNKNOWN = set(range(7638, 7654)) - DEATH_NUMERIC - DEATH_TEXTUAL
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
print("TALLY jarh literal/formulated/unmentioned:", _jarh["literal"], _jarh["formulated"], _jarh["unmentioned"], "(expected 12/2/2)")
print("TALLY hadith text/topic/none:", _hadith["text"], _hadith["topic"], _hadith["none"], "(expected 5/0/11)")
print("TALLY deaths numeric/textual/none:", _deaths["numeric"], _deaths["textual"], _deaths["none"], "(expected 4/1/11)")
print("TALLY relations full sh/ta:", _full_sh, _full_ta, "boxes:", _box_sh, _box_ta,
      "dropped:", _full_sh - _box_sh, _full_ta - _box_ta, "(expected full 166/151, boxes 66/73, dropped 100/78)")
print("TALLY alerts:", _alerts, "(expected 80)")
assert (_jarh["literal"], _jarh["formulated"], _jarh["unmentioned"]) == (12, 2, 2), _jarh
assert (_hadith["text"], _hadith["topic"], _hadith["none"]) == (5, 0, 11), _hadith
assert (_deaths["numeric"], _deaths["textual"], _deaths["none"]) == (4, 1, 11), _deaths
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (166, 151, 66, 73), (_full_sh, _full_ta, _box_sh, _box_ta)
assert _alerts == 80, _alerts

out = os.path.join(ROOT, "data", "batch473.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch473_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE473 OK")
