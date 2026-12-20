#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble461.py — assembles data/batch461.json + data/full_lists_archive/batch461_full.json
from the four part drafts (A: 7446-7449, B: 7450-7453, C: 7454-7457, D: 7458-7461).

Composition (tmp/461/survey461.md, verify461_independent.md):
entries 7391-7410 (20 named entries) = 16 new (7446-7461) + 4 covered
(7392 واهب بن عبد الله <-860, 7393 وائل بن حجر <-340, 7403 ورقاء بن عمر
<-1057, 7407 وضاح بن عبد الله اليشكري <-240) + 0 deferred by name.
Deferrals after 461: 259 active, next #262 (unchanged).
Offsets from live heads: TK = entry-719 throughout; IW = TK+1303 (7446),
+1304 (7447), +1305 from 7448 (break #545, IW 7980 wahm وائل بن علقمة);
Shamela 505 (7446), 506 (7447-7458), 507 (7459-7461).
GATE: do NOT run before batch 460 is closed (data/batch460.json
delivered, live pair _7445) — the merge order is 460 before 461.

STEP 0 (already done by the coordinator before assembly, 456 FIX 1
precedent): tmp/461/BREAKS_461.json #525 carried the stale «في الجزء ب»
(copied from an older base; BREAKS_460.json already carried the
corrected «في الجزء ج»). The one word was corrected in the file itself,
so BREAKS_461 == BREAKS_460 on 456-544 + new #545 exactly. This script
ASSERTS the corrected text and rebuilds every break span from the file.
The B/C/D numbering461.py assertions that required the stale «ب» in the
file were patched by the coordinator (458 precedent); all 8 part
scripts re-ran rc=0 and the drafts reproduced byte-identical.

FIX 1 (verify461 §8 — the only data correction at assembly, 460 FIX 2
pattern): 7454's dropped talmid سعيد بن عمرو بن أشوع — the live body
IW 7987 says «والصحيح أن بينهما الشعبي» but full_lists.json carries him
thabit. He is dropped from the boxes, so no rendered arrow is wrong;
his status is corrected to mukhtalaf in the FULL-LISTS ARCHIVE copy
only. The alert «والصحيح أن بينهما الشعبي» already documents it.

Coordinator notes (for the audit, NOT assembly blockers):
- Expected audit tallies (verify461_independent §6, recounted from the
  full fields): jarh 8 literal / 5 formulated (7448, 7454, 7458, 7460,
  7461) / 3 not mentioned (7451, 7453, 7457); hadith 5 with text (7446,
  7455, 7456, 7457, 7461) / 3 by topic (7448, 7452, 7460) / 8 without;
  deaths 2 numeric (7450: 116, 7459: 156) / 1 textual (7453: «مات
  بحمص») / 13 not mentioned; relations full 72 shuyukh / 120 talamid
  (boxes 47/63, dropped 82); alerts 89 (A 21, B 24, C 24, D 20).
- Numbering notes carry 90 breaks (#456-#545); history is the canonical
  HISTORY_461 in all 16. Covered clauses vary by part (A: 7392+7393;
  B: 7403; C: 7407; D: all four); deferred clause in every note (0 new;
  259 active, next #262).
- 7453 is the only record with النبي محمد as a shaykh (thabit; a Sahabi
  narrating from the Prophet). No record carries رسول الله as a shaykh.
- 7459's death is 156 (Taqrib) vs 147/149 (live body) — the «سنة
  الوفاة» alert documents all, unresolved by design (verify461 §7.12).
  7460's tabaqa is السادسة with [الثالثة] documented (verify461 §7.13).
- Visible-field scan: the only hits are 32 ASCII `"` (2 per numbering
  note) from «من كتاب " الزينة " للنسائي» in break #535 — inherited
  text, NOT a tofu defect; and the Taqrib-verbatim brackets in `full`
  of 7453 ([الحمصي]) and 7460 ([الثالثة]) — systemic display defect,
  data correct, never edited.
- Tails: all four parts «والأجسام حية من مسح 460 و461 ونص التقريب حي
  من الشاملة 505 و506 و507».
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: 461 is built only after 460 is closed (merge order).
assert os.path.exists(os.path.join(ROOT, "data", "batch460.json")), \
    "GATE: data/batch460.json missing — 460 must be closed before 461 is assembled"

def load(p):
    with open(os.path.join(ROOT, "tmp", "461", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "461", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7446, 7462)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7446, 7462)}, set(full_lists)

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# ---------------------------------------------------------------- FIX 1
# 7454: سعيد بن عمرو بن أشوع thabit -> mukhtalaf in the full-lists
# archive copy (body IW 7987: «والصحيح أن بينهما الشعبي»). He is dropped
# from the boxes, so the trimmed output is untouched.
_said = [x for x in full_lists["7454"]["talamid"] if x["name"] == "سعيد بن عمرو بن أشوع"]
assert len(_said) == 1 and _said[0]["status"] == "thabit", (_said, "سعيد must be thabit in the draft full list")
assert "سعيد بن عمرو بن أشوع" not in [x["name"] for x in rec_by_n(7454)["talamid"]], \
    "سعيد must be dropped from the 7454 box (else FIX 1 would change a rendered arrow)"
_said[0]["status"] = "mukhtalaf"
print("FIX1 7454: سعيد بن عمرو بن أشوع thabit -> mukhtalaf (archive full list only)")

# HISTORY_461 = HISTORY_460 (stored) + 1 new sentence (break #545).
HISTORY_460_STORED = open(os.path.join(ROOT, "tmp", "460", "HISTORY_460.txt"), encoding="utf-8").read().strip()
NEW_SENTENCE_7980 = ("ثم في الدفعة 461 جسم إسلام ويب 7980 وهم وائل بن علقمة عن وائل بن حجر وعنه عبد الجبار بن وائل "
                     "صوابه عن عبد الجبار عن علقمة بن وائل عن أبيه بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا "
                     "فصارت إسلام ويب تساوي الترجمة زائد 1305 من الترجمة 6676")
HISTORY_461 = HISTORY_460_STORED + " " + NEW_SENTENCE_7980
HISTORY_461_STORED = open(os.path.join(ROOT, "tmp", "461", "HISTORY_461.txt"), encoding="utf-8").read().strip()
assert HISTORY_461_STORED == HISTORY_461, "HISTORY_461 file must equal HISTORY_460 + the #545 sentence"
print("HISTORY_461 stored == canonical (HISTORY_460 + 1 sentence)")

# ---------------------------------------------------------------- STEP 0 assert
# Canonical fracture clauses from BREAKS_461.json directly. #525 MUST
# already read «في الجزء ج» in the file (coordinator corrected the one
# word before assembly — STEP 0).
_spec = importlib.util.spec_from_file_location(
    'num461D', os.path.join(ROOT, "tmp", "461", "D", "numbering461.py"))
num461D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num461D)
dist_phrase = num461D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "461", "BREAKS_461.json"), encoding="utf-8"))
_BREAKS_460 = json.load(open(os.path.join(ROOT, "tmp", "460", "BREAKS_460.json"), encoding="utf-8"))
assert len(_BREAKS) == 90 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 545
assert "في الجزء ج" in _BREAKS["525"] and "في الجزء ب" not in _BREAKS["525"], \
    "STEP 0: BREAKS_461['525'] must carry the corrected الجزء ج text — correct the file first (one word)"
assert _BREAKS["525"] == _BREAKS_460["525"], "STEP 0: corrected BREAKS_461['525'] must equal BREAKS_460['525']"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 544} == _BREAKS_460, \
    "BREAKS_461 must extend BREAKS_460 with exactly #545"
assert "وائل بن علقمة" in _BREAKS["545"], "BREAKS_461['545'] must be the وائل بن علقمة wahm"
# «لم يكتب بعد» survives ONLY in #476/#480 (target عبيد الله بن مسلم,
# a later ع-section entry not yet written) and in #520 (target أبو غالب
# في الكنى, not yet written).
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))))
assert len(FRACTURES) == 90 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 545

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

# Covered clause (4 covered; wording varies by part) + deferred clause
# (0 new) — the exact clause per part is asserted below.
PART_CLAUSE = {
    "A": ("والمداخل المغطاة في الدفعة 7392 واهب بن عبد الله مغطى بالراوي 860 و7393 وائل بن حجر مغطى بالراوي 340 "
          "والمداخل المؤجلة بالاسم في الدفعة بلا جديد والمؤجلون الفعالون 259 والتالي 262"),
    "B": ("والمدخل المغطى في الدفعة 7403 ورقاء بن عمر مغطى بالراوي 1057 "
          "ولا مؤجل جديد بالاسم في الدفعة والمؤجلون الفعالون 259 والمؤجل التالي 262"),
    "C": ("والمدخل المغطى في الدفعة 7407 وضاح بن عبد الله اليشكري مغطى بالراوي 240 "
          "ولا مؤجل جديد بالاسم في الدفعة 461 والمؤجلون الفعّالون 259 والتالي 262"),
    "D": ("والمداخل المغطاة في الدفعة 7392 واهب بن عبد الله مغطى بالراوي 860 و7393 وائل بن حجر مغطى بالراوي 340 "
          "و7403 ورقاء بن عمر مغطى بالراوي 1057 و7407 وضاح بن عبد الله اليشكري مغطى بالراوي 240 "
          "ولا مؤجل جديد بالاسم في الدفعة 461 والمؤجلون الفعالون مئتان وتسعة وخمسون والتالي 262"),
}
PART_TAIL = {p: "والأجسام حية من مسح 460 و461 ونص التقريب حي من الشاملة 505 و506 و507" for p in PARTS}
ORDINAL = {
    7446: "الأول", 7447: "الثاني", 7448: "الثالث", 7449: "الرابع",
    7450: "الخامس", 7451: "السادس", 7452: "السابع", 7453: "الثامن",
    7454: "التاسع", 7455: "العاشر", 7456: "الحادي عشر", 7457: "الثاني عشر",
    7458: "الثالث عشر", 7459: "الرابع عشر", 7460: "الخامس عشر", 7461: "السادس عشر",
}
for rec in records:
    _num = rec["alerts"][0]
    p = part_of[rec["n"]]
    assert PART_TAIL[p] in _num["note"] and _num["note"].endswith(PART_TAIL[p]), \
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
    assert ("259" in _seg or "مئتان وتسعة وخمسون" in _seg) and "262" in _seg, \
        (rec["n"], "deferred clause missing/incomplete", _seg)
print("COVERED/DEFERRED: covered clauses (7392 <-860, 7393 <-340, 7403 <-1057, 7407 <-240 by part) + deferred clause (0 new; 259 active, next #262) in all 16 notes")

# النبي محمد as a shaykh: ONLY 7453 carries him, thabit (a Sahabi who
# narrated from the Prophet). No record has رسول الله as a shaykh.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "رسول الله" not in _names, (rec["n"], _names)
    if rec["n"] == 7453:
        _hits = [x for x in rec["shuyukh"] if x["name"] == "النبي محمد"]
        assert len(_hits) == 1 and _hits[0]["status"] == "thabit", (rec["n"], _hits)
    else:
        assert "النبي محمد" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7446: (7391, 6672, 7975, 505, 719, 1303), 7447: (7394, 6675, 7979, 506, 719, 1304),
    7448: (7395, 6676, 7981, 506, 719, 1305), 7449: (7396, 6677, 7982, 506, 719, 1305),
    7450: (7397, 6678, 7983, 506, 719, 1305), 7451: (7398, 6679, 7984, 506, 719, 1305),
    7452: (7399, 6680, 7985, 506, 719, 1305), 7453: (7400, 6681, 7986, 506, 719, 1305),
    7454: (7401, 6682, 7987, 506, 719, 1305), 7455: (7402, 6683, 7988, 506, 719, 1305),
    7456: (7404, 6685, 7990, 506, 719, 1305), 7457: (7405, 6686, 7991, 506, 719, 1305),
    7458: (7406, 6687, 7992, 506, 719, 1305), 7459: (7408, 6689, 7994, 507, 719, 1305),
    7460: (7409, 6690, 7995, 507, 719, 1305), 7461: (7410, 6691, 7996, 507, 719, 1305),
}

trimmed, full = [], []
for rec0 in records:
    rec = copy.deepcopy(rec0)
    n = rec["n"]
    entry, tk, iw, sh, off = MAP[n][0], MAP[n][1], MAP[n][2], MAP[n][3], MAP[n][4]
    iwoff = MAP[n][5]
    assert rec["gauge"] == 0, (n, "gauge")
    assert len(rec["shuyukh"]) <= 6 and len(rec["talamid"]) <= 6, (n, "box > 6")
    assert len(rec["alerts"]) <= 6, (n, "alerts > 6")
    if len(rec["alerts"]) == 6:
        assert rec["alerts"][-1]["name"] == "وفيات الصناديق", (n, "6th alert must be generic")
    assert rec["chain"][rec["hi"]] == rec["name"], (n, "chain centre")
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_461 + " و" or note[s:e].rstrip() == HISTORY_461, (n, "draft history is not canonical HISTORY_461")
    # Rebuild the break span from BREAKS_461.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_461.json canonical text")
    note = _head + _new_span + _tail
    assert "مكتوب بالراوي 7311 في الجزء ب" not in note, (n, "stale #525 الجزء ب survives")
    assert "مكتوب بالراوي 7311 في الجزء ج" in note, (n, "#525 الجزء ج missing")
    # Break clauses in numeric order.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 546)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 546)), (n, "breaks not sorted")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCE_7980 in note, (n, "no #545 history sentence")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 90, (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert ("259" in _seg or "مئتان وتسعة وخمسون" in _seg) and "262" in _seg, (n, "deferred clause missing", _seg)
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
assert len(spans) == 1, f"HISTORY_461 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_461 + " و" or list(spans)[0].rstrip() == HISTORY_461, "history span is not canonical"
print("HISTORY_461 identical in all 16 (HISTORY_460 + 1 sentence)")

out = os.path.join(ROOT, "data", "batch461.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch461_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE461 OK")
