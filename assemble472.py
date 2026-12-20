#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble472.py — assembles data/batch472.json + data/full_lists_archive/batch472_full.json
from the four part drafts (A: 7622-7625, B: 7626-7629, C: 7630-7633, D: 7634-7637).
Composition (tmp/472/survey472.md): entries 7625-7648 (24 entries)
= 16 new (7622-7637) + 6 covered (7629<-1261, 7631<-1262, 7632<-113,
7639<-1178, 7641<-1566, 7645<-796) + 2 deferred in range (269:7625,
270:7627); 269 active, next 271. Offsets: TK entry-724 (7622) then
entry-725; IW TK+1332 to TK 6907, +1333 from 6908 (break 574), +1334
from 6910 (575), +1335 from 6913 (576), +1336 from 6917 (577);
Shamela 521 (7622-7624), 522 (7625-7634), 523 (7635-7637).
Breaks 576 (IW 8247) and 577 (IW 8252) inside range (122 total 456-577).
GATE: batch 471 closed (data/batch471.json present; its merge runs in
parallel — this assembly does not render or merge).
STEP 0: BREAKS_472.json still carries break 525 stale «في الجزء ب»
(correct «في الجزء ج»); drafts already carry «ج». Normalised IN MEMORY.
BREAKS_472 = BREAKS_471 + breaks 576,577 exactly.
Expected tallies: jarh 13 literal / 2 formulated / 1 unmentioned;
hadith 2 text / 0 topic / 14 none; deaths 2 numeric / 2 textual / 12 none;
relations full 124 shuyukh / 136 talamid, boxes 61 / 58, dropped 63 / 78;
alerts 80 (5 each). All relations thabit.
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: 472 is built only after 471 is closed (merge order).
assert os.path.exists(os.path.join(ROOT, "data", "batch471.json")), \
    "GATE: data/batch471.json missing — 471 must be closed before 472 is assembled"
def load(p):
    with open(os.path.join(ROOT, "tmp", "472", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "472", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7622, 7638)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7622, 7638)}, set(full_lists)

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# All four parts carry the 1-covered + deferred clause (asserted via PART_CLAUSE below).
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7629", "1261", "7631", "1262", "7632", "113", "7639", "1178", "7641", "1566", "7645", "796", "7625", "269", "7627", "270"):
        assert _cov in _note, (rec["n"], "covered token missing", _cov)
print("COVERED: 6 covered (7629<-1261, 7631<-1262, 7632<-113, 7639<-1178, 7641<-1566, 7645<-796) + deferred 269/270 in range, in all 16 notes")

# HISTORY_472 = HISTORY_471 (stored) + the two new survey sentences
# (breaks 576/577).
HISTORY_471_STORED = open(os.path.join(ROOT, "tmp", "471", "HISTORY_471.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_472 = 'ثم جسم إسلام ويب 8247 إحالة يحيى بن محمد بن عبد الله بن صيفي إلى يحيى بن عبد الله بن محمد بن صيفي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1335 من الترجمة 6913 ثم جسم إسلام ويب 8252 إحالة يحيى بن محمد أبي محمد البصري هو أبو زكير يحيى بن محمد بن قيس بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1336 من الترجمة 6917'
HISTORY_472 = HISTORY_471_STORED + " " + NEW_SENTENCES_472
HISTORY_472_STORED = open(os.path.join(ROOT, "tmp", "472", "HISTORY_472.txt"), encoding="utf-8").read().strip()
assert HISTORY_472_STORED == HISTORY_472, "HISTORY_472 file must equal HISTORY_471 + the two new sentences"
print("HISTORY_472 stored == canonical (HISTORY_471 + the two new sentences)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
# Canonical fracture clauses from BREAKS_472.json, with break 525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering471.py scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num472D', os.path.join(ROOT, "tmp", "472", "D", "numbering472.py"))
num472D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num472D)
dist_phrase = num472D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "472", "BREAKS_472.json"), encoding="utf-8"))
_BREAKS_471 = json.load(open(os.path.join(ROOT, "tmp", "471", "BREAKS_471.json"), encoding="utf-8"))
assert len(_BREAKS) == 122 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 577
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_472['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 575} == _BREAKS_471, \
    "BREAKS_472 must extend BREAKS_471 with exactly breaks 576 and 577"
assert "صفحة إسلام ويب 8247" in _BREAKS["576"] and "صفحة إسلام ويب 8252" in _BREAKS["577"]
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break 525 normalised ب->ج in memory (BREAKS_472.json left untouched)")
# «لم يكتب بعد» survives ONLY in breaks 476, 480 and 520 (as in 471).
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))))
assert len(FRACTURES) == 122 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 577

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

# Covered clause (6 covered) + deferred clause (269/270 in range;
# 269 active, next 271) — exact clause per part.
PART_CLAUSE = {
    'A': 'والمداخل المغطاة في الدفعة 7629 يحيى بن كثير بن درهم مغطى بالراوي 1261 و7631 يحيى بن كثير أبو النضر مغطى بالراوي 1262 و7632 يحيى بن أبي كثير الطائي مغطى بالراوي 113 و7639 يحيى بن محمد بن قيس المحاربي أبو زكير مغطى بالراوي 1178 و7641 يحيى بن محمد بن يحيى الذهلي حيكان مغطى بالراوي 1566 و7645 يحيى بن مسلم البكاء مغطى بالراوي 796 والمدخلان المؤجلان بالاسم داخل مدى الدفعة 7625 يحيى بن فلان عن محمد بن كعب مؤجل بالاسم 269 و7627 يحيى بن قيس الكندي مؤجل بالاسم 270 والمؤجلون الفعالون 269 والتالي 271',
    'B': 'والمداخل المغطاة في الدفعة ستة المدخل 7629 يحيى بن كثير بن درهم مغطى بالراوي 1261 والمدخل 7631 يحيى بن كثير أبو النضر مغطى بالراوي 1262 والمدخل 7632 يحيى بن أبي كثير الطائي مغطى بالراوي 113 والمدخل 7639 يحيى بن محمد بن قيس المحاربي أبو زكير مغطى بالراوي 1178 والمدخل 7641 يحيى بن محمد بن يحيى الذهلي حيكان مغطى بالراوي 1566 والمدخل 7645 يحيى بن مسلم البكاء مغطى بالراوي 796 والجديد السادس عشر المدخل 7648 يحيى بن مسلم بصري مكتوب بالراوي 7637 في الجزء د والمؤجلان بالاسم داخل المدى المدخل 7625 يحيى بن فلان وهو المؤجل 269 والمدخل 7627 يحيى بن قيس الكندي وهو المؤجل 270 والمؤجلون الفعالون 269 والمؤجل التالي 271',
    'C': 'والمغطاة في مدى الدفعة ستة المدخل 7629 يحيى بن كثير بن درهم مغطى بالراوي 1261 والمدخل 7631 يحيى بن كثير أبو النضر مغطى بالراوي 1262 والمدخل 7632 يحيى بن أبي كثير الطائي مغطى بالراوي 113 والمدخل 7639 يحيى بن محمد بن قيس المحاربي أبو زكير مغطى بالراوي 1178 والمدخل 7641 يحيى بن محمد بن يحيى الذهلي حيكان مغطى بالراوي 1566 والمدخل 7645 يحيى بن مسلم البكاء مغطى بالراوي 796 والمؤجلون بالاسم في الدفعة 472 اثنان المدخل 7625 يحيى بن فلان عن محمد بن كعب المؤجل 269 والمدخل 7627 يحيى بن قيس الكندي المؤجل 270 والمؤجلون الفعّالون 269 والتالي 271',
    'D': 'والمداخل المغطاة في الدفعة 7629 يحيى بن كثير بن درهم مغطى بالراوي 1261 و7631 يحيى بن كثير أبو النضر مغطى بالراوي 1262 و7632 يحيى بن أبي كثير الطائي مغطى بالراوي 113 و7639 يحيى بن محمد بن قيس المحاربي أبو زكير مغطى بالراوي 1178 و7641 يحيى بن محمد بن يحيى الذهلي حيكان مغطى بالراوي 1566 و7645 يحيى بن مسلم البكاء مغطى بالراوي 796 والمؤجلان بالاسم داخل مدى الدفعة المؤجل 269 المدخل 7625 يحيى بن فلان عن محمد بن كعب والمؤجل 270 المدخل 7627 يحيى بن قيس الكندي بلا ترجمة مرقمة في تهذيب الكمال فالمؤجلون الفعالون مئتين وتسعة وستين والتالي 271',
}
TAIL_BY_N = {}
for _n in range(7622, 7625):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 471 و472 ونص التقريب حي من الشاملة 521"
for _n in range(7625, 7635):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 471 و472 ونص التقريب حي من الشاملة 522"
for _n in range(7635, 7638):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 471 و472 ونص التقريب حي من الشاملة 523"
ORDINAL = {
    7622: 'الأول', 7623: 'الثاني', 7624: 'الثالث', 7625: 'الرابع',
    7626: 'الخامس', 7627: 'السادس', 7628: 'السابع', 7629: 'الثامن',
    7630: 'التاسع', 7631: 'العاشر', 7632: 'الحادي عشر', 7633: 'الثاني عشر',
    7634: 'الثالث عشر', 7635: 'الرابع عشر', 7636: 'الخامس عشر', 7637: 'السادس عشر',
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
    assert ("269" in _seg or "مئتين وتسعة وستين" in _seg) and "271" in _seg, \
        (rec["n"], "deferred clause missing/incomplete", _seg)
print("COVERED/DEFERRED: covered clause (6 covered) + deferred clause (269/270 in range; 269 active, next 271) in all 16 notes")

# النبي محمد is shaykh of none of 7622-7637.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "النبي محمد" not in _names, (rec["n"], _names)
    assert "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7622: (7626, 6902, 8234, 521, 724, 1332),
    7623: (7628, 6903, 8235, 521, 725, 1332),
    7624: (7630, 6905, 8237, 521, 725, 1332),
    7625: (7633, 6908, 8241, 522, 725, 1333),
    7626: (7634, 6909, 8242, 522, 725, 1333),
    7627: (7635, 6910, 8244, 522, 725, 1334),
    7628: (7636, 6911, 8245, 522, 725, 1334),
    7629: (7637, 6912, 8246, 522, 725, 1334),
    7630: (7638, 6913, 8248, 522, 725, 1335),
    7631: (7640, 6915, 8250, 522, 725, 1335),
    7632: (7642, 6917, 8253, 522, 725, 1336),
    7633: (7643, 6918, 8254, 522, 725, 1336),
    7634: (7644, 6919, 8255, 522, 725, 1336),
    7635: (7646, 6921, 8257, 523, 725, 1336),
    7636: (7647, 6922, 8258, 523, 725, 1336),
    7637: (7648, 6923, 8259, 523, 725, 1336),
}

# No assemble fix unless a check below prints SPAN/BOX-ORDER/DESLASH (documented in audit).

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
    assert note[s:e].rstrip() == HISTORY_472 + " و" or note[s:e].rstrip() == HISTORY_472, (n, "draft history is not canonical HISTORY_472")
    # Rebuild the break span from BREAKS_472.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_472.json canonical text")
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
    assert sorted(_nums) == list(range(456, 578)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 578)), (n, "breaks not sorted")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off), str(iwoff)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_472 in note, (n, "no new history sentences")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 122, (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert ("269" in _seg or "مئتين وتسعة وستين" in _seg) and "271" in _seg, (n, "deferred clause missing", _seg)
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
assert len(spans) == 1, f"HISTORY_472 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_472 + " و" or list(spans)[0].rstrip() == HISTORY_472, "history span is not canonical"
print("HISTORY_472 identical in all 16 (HISTORY_471 + the two new sentences)")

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
JARH_LITERAL = {7623, 7624, 7625, 7626, 7627, 7628, 7629, 7630, 7631, 7633, 7634, 7636, 7637}
JARH_FORMULATED = {7622, 7635}  # Ibn Hibban alone
JARH_UNKNOWN = {7632}
HADITH_TEXT = {7627, 7632}
HADITH_TOPIC = set()
HADITH_NONE = set(range(7622, 7638)) - HADITH_TEXT - HADITH_TOPIC
DEATH_NUMERIC = {7625, 7631}
DEATH_TEXTUAL = {7626, 7628}
DEATH_UNKNOWN = set(range(7622, 7638)) - DEATH_NUMERIC - DEATH_TEXTUAL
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
print("TALLY jarh literal/formulated/unmentioned:", _jarh["literal"], _jarh["formulated"], _jarh["unmentioned"], "(expected 13/2/1)")
print("TALLY hadith text/topic/none:", _hadith["text"], _hadith["topic"], _hadith["none"], "(expected 2/0/14)")
print("TALLY deaths numeric/textual/none:", _deaths["numeric"], _deaths["textual"], _deaths["none"], "(expected 2/2/12)")
print("TALLY relations full sh/ta:", _full_sh, _full_ta, "boxes:", _box_sh, _box_ta,
      "dropped:", _full_sh - _box_sh, _full_ta - _box_ta, "(expected full 124/136, boxes 61/58, dropped 63/78)")
print("TALLY alerts:", _alerts, "(expected 80)")
assert (_jarh["literal"], _jarh["formulated"], _jarh["unmentioned"]) == (13, 2, 1), _jarh
assert (_hadith["text"], _hadith["topic"], _hadith["none"]) == (2, 0, 14), _hadith
assert (_deaths["numeric"], _deaths["textual"], _deaths["none"]) == (2, 2, 12), _deaths
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (124, 136, 61, 58), (_full_sh, _full_ta, _box_sh, _box_ta)
assert _alerts == 80, _alerts

out = os.path.join(ROOT, "data", "batch472.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch472_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE472 OK")
