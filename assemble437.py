#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble437.py — assembles data/batch437.json + data/full_lists_archive/batch437_full.json
from the four part drafts (A: 7062-7065, B: 7066-7069, C: 7070-7073, D: 7074-7077).

Composition (tmp/437/survey437.md, verified independently by the survey
coordinator with direct reads): entries 6922-6939 = 16 new (7062-7077)
+ 2 covered (6932 مهدي بن ميمون <-1067, batch66 record 1067 + audit66
line 87 «التقريب 6932»; 6937 المهلب بن أبي صفرة <-626, batch39 record
626 + audit39 line 70 «التقريب 6937» — CORRECTING the 436 survey's
prediction that 6937 was new) + 0 deferred by name + 2 new breaks
(#504 IW 7490 referral of مهران أبو المثنى in the tarjama of مسلم بن
المثنى, target covered <-6853, entry 6642 — predicted already in
audit423 line 12 as candidate #479; #505 IW 7495 referral of مهند بن
عبد الرحمن «تقدم», target 6931 new in this batch <-7071).
Offsets from live heads: TK = entry-708 throughout (6922->6214 ...
6939->6231); IW = TK+1261 until TK 6223 (IW 7484), +1263 from TK 6224
(continuation pages IW 7485-7486 of the TK 6223 body, no break), +1264
from TK 6227 (break #504), +1265 from TK 6231 (break #505); Shamela 474
(6922-6932), 475 (6933-6939).

Numbering: HISTORY identical across all 16 notes after FIX 2 below;
fracture bodies identical after normalising per-narrator distance phrases.
50 fractures (#456-#505); arwords covers 3-507 in B (3-503 in A, to 520
in C, to 600 in D) — audit_checks437.py arnum() must carry the 500-forms.

#505 CORRECTION (coordinator, before assembly): the first survey437.md
draft said #505 «يظهر في تنبيهات 438 لا 437» — WRONG: IW 7495 sits
between entries 6938/6939, both new in 437, so per the batch convention
(436: record 7046's note carries fractures #502/#503 although they fall
after it) #505 belongs in ALL 16 numbering notes, and the next fracture
after 437 is #506 (candidate IW 7503). Parts B/C/A were patched by the
coordinator (FRACTURES 49->50, HISTORY_437 +7495 clause, build-script
asserts 49->50, regenerated drafts, verified 50 breaks each); part D
already carried 50. survey437.md was corrected the same way.

FIX 2 (assembler, before assembly): HISTORY_437 is NOT identical across
the four parts as drafted — the inherited HISTORY_436 wording differs
(same class as 436 FIX 2: e.g. B/C drop «الترجمة» after «رأسها» in the
6823 clause, D drops «الترجمة» after «رأسها» in the 6823/6825 clauses).
All 16 notes are unified to Part A's canonical wording
(tmp/437/A/numbering.py HISTORY_437); the facts are identical in all
wordings. The three new 437 clauses are already identical across parts
(the 7485/7486 clause says «مدخلين» everywhere — D's «مدخلا واحدا»
was fixed by the coordinator before assembly). Asserted identical after
assembly.
FIX 2b (assembler): the #504 FRACTURE clause differs across parts: D
«إحالة مهران أبو المثنى جد محمد بن مسلم بن مهران في ترجمة مسلم بن
المثنى هدفه مسلم بن المثنى مغطى بالراوي 6853» / A/B/C «إحالة مهران أبو
المثنى هدفه مسلم بن المثنى مغطى بالراوي 6853». Unified to Part A's
canonical wording. The #505 clause is identical across all four parts
(verified by direct read of the four numbering.py files); asserted, not
changed.
NO FIX 4 (no box-death fix): every disputed box death was verified by
the coordinator's direct read of the governing record in its main batch
file and is already the correct value in the drafts:
  - مسعر بن كدام ت 155 هـ (record 982, batch61; majority said 153)
  - حاتم بن إسماعيل ت 187 هـ (record 1138, batch71; majority said 186)
  - عطاء بن يسار «مات سنة 94 هـ وقيل 103 هـ» (record 636, batch39)
  - إسماعيل بن عياش «ت 181 أو 182 هـ» (record 1104, batch68)
  - ليث بن أبي سليم «ثمان وأربعين ومائة» = 148 (record 881, batch55;
    the famous 138 is not the book's value)
  - حضين بن المنذر ت 100 هـ (record 2779, batch170; majority said 97)
  - سعيد بن زيد بن درهم الأزدي مات 167 هـ (record 3504, batch214;
    tie 4-4 with the Sahabi of 51 settled by the own record «أخو حماد»)
  - أيوب بن سويد 193 (8 vs 202 in 3), الوليد بن مسلم 194 (114 vs 195
    in 38), إبراهيم بن أبي داود 272 (4 vs غير مذكورة in 3): strict
    mains-only majorities, NO governing own record exists for any of
    the three (searched all main batch files) — majority stands.
  - 7074 jarh «جابر بن صبح أحب إلي منه»: literal from the live body
    IW 7491 («سألت يحيى بن سعيد عنه، فقال: جابر بن صبح أحب إلي منه»)
    — kept verbatim per protocol; the «probably جابر بن زيد» guess is
    NOT applied. Noted as a reservation in the audit.

Coordinator notes (for the audit, NOT assembly blockers — verify437 will check):
- 7062: 1+4; jarh ابن حبان وحده; hadith by incipit only («من لبس ثوب شهرة»); no death.
- 7063: 1+1; صحابي (jarh «غير مذكور»); hadith بنصه; death «مات بالبصرة» بلا سنة; full keeps bracketed editor insertions [جذعان] [وقيل: اسمه عمرو] verbatim.
- 7064: 3+7 -> 3+6 (dropped سعيد بن زيد بن درهم); 6 alerts; mursal أبو مسلم الجذمي (المزي: «والصحيح عن أبي العالية عن أبي مسلم»); full keeps [ويقال: أبو خالد].
- 7065: 3+4; 3 alerts; hadith بلا نص.
- 7066: 2+5; 5 alerts; jarh ابن حبان وحده; symbol discrepancy «م ت فق» (Taqrib) vs «م ت ص» (TK head) with note.
- 7067: 9+11 -> 6+6; 4 alerts; «رجل ضخم من الحضرميين» in full list, dropped by trim, with note.
- 7068: 1+2; 5 alerts; hadith بنصه; hometown «هجر» from «الهجري» with note.
- 7069: 13+9 -> 6+6; 5 alerts; death 223.
- 7070: 13+11 -> 6+6; 5 alerts; full follows the body «ابن جيهان بن بهرام» not the Taqrib «ابن حيهان», with note; death 230.
- 7071: 1+1; 5 alerts; jarh «غير مذكور» (ابن منده/المقدسي quotes are about the name, documented in a note); full follows the Taqrib «ابن عبيدة».
- 7072: 15+21 -> 6+6; 5 alerts; death «غير مذكورة» (body: «مات قبل جرير» only, with note).
- 7073: 1+1; 4 alerts; تمييز عن مسلم بن المثنى (6853).
- 7074: 3+2; 5 alerts; jarh literal (see above); hadith بلا نص.
- 7075: 1+1; 5 alerts; hadith بنصه.
- 7076: 1+5; 6 alerts; full keeps [مهنأ] verbatim; تمييز عن أبيه 719.
- 7077: 2+1; 5 alerts; hadith بلا نص.
- ALERTS: 7064 and 7076 have 6 alerts; the 6th is the generic «وفيات الصناديق» boilerplate, which the render [:5] cap hides — all load-bearing alerts sit within the first 5 (381/382 convention). Max 6 elsewhere.
- Numbering notes carry 50 breaks (#456-#505).
"""
import copy
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

def load(p):
    with open(os.path.join(ROOT, "tmp", "437", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "437", p, "full_lists.json"), encoding="utf-8") as f:
        return json.load(f)

records = []
full_lists = {}
part_of = {}
for p in PARTS:
    draft = load(p)
    assert isinstance(draft, list) and len(draft) == 4, (p, len(draft))
    for r in draft:
        part_of[r["n"]] = p
    records.extend(draft)
    fl = load_full(p)
    for k, v in fl.items():
        assert k not in full_lists, f"duplicate full list {k}"
        full_lists[k] = v

records.sort(key=lambda r: r["n"])
assert [r["n"] for r in records] == list(range(7062, 7078)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7062, 7078)}, set(full_lists)

# Canonical HISTORY_437 (Part A wording) — FIX 2.
sys.path.insert(0, os.path.join(ROOT, "tmp", "437", "A"))
import numbering as numA
HISTORY_437 = numA.HISTORY_437
assert HISTORY_437.startswith("وكان في أول الدفعة 417"), "HISTORY_437 head"
assert "ثم المدخل 6824 معن بن يزيد أو أبو يزيد" in HISTORY_437
assert "ثم المدخلان 6830 و6831 يشتركان في رقم الترجمة 6123 بصيغتي باء وجيم" in HISTORY_437
assert "ثم صفحتا إسلام ويب 7378 و7379 ترجمتا التمييز باء وجيم" in HISTORY_437
assert "ثم جسم إسلام ويب 7402 إحالة المغيرة أبو الوليد" in HISTORY_437
assert "ثم الترجمة 6146 المغيرة الأزدي بلا مدخل تقريب" in HISTORY_437
assert "ثم جسم إسلام ويب 7428 إحالة ملحان في ترجمة عبد الملك بن قتادة بن ملحان بلا رقم ترجمة" in HISTORY_437
assert "ثم جسم إسلام ويب 7454 إحالة منصور بن صفية في ترجمة منصور بن عبد الرحمن الحجبي بلا رقم ترجمة" in HISTORY_437
assert "ثم المدخل 6915 منقذ بن قيس المدني بلا ترجمة مستقلة في تهذيب الكمال أصلا" in HISTORY_437
assert "ثم جسم إسلام ويب 7470 إحالة المنهال في ترجمة عبد الملك بن قتادة بلا رقم ترجمة" in HISTORY_437
assert "ثم جسم إسلام ويب 7473 وهم منية أم يعلى بن منية بلا رقم ترجمة" in HISTORY_437
assert "ثم صفحتا إسلام ويب 7485 و7486 تتمة جسم الترجمة 6223 بلا رقم ترجمة فأزاحتا إسلام ويب مدخلين" in HISTORY_437
assert "ثم جسم إسلام ويب 7490 إحالة مهران أبو المثنى في ترجمة مسلم بن المثنى بلا رقم ترجمة" in HISTORY_437
assert "ثم جسم إسلام ويب 7495 إحالة مهند بن عبد الرحمن تقدم في مهدي بلا رقم ترجمة" in HISTORY_437

# FIX 2b — canonical #504/#505 fracture clauses (Part A wording).
F504_CANON = "إحالة مهران أبو المثنى هدفه مسلم بن المثنى مغطى بالراوي 6853"
F504_D = "إحالة مهران أبو المثنى جد محمد بن مسلم بن مهران في ترجمة مسلم بن المثنى هدفه مسلم بن المثنى مغطى بالراوي 6853"
F505_CANON = "إحالة مهند بن عبد الرحمن تقدم في مهدي هدفه مهدي بن عبد الرحمن وهو المدخل 6931 جديد في الدفعة 437 مكتوب بالراوي 7071 في الجزء ج"

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7062: (6922, 6214, 7475, 474, 708, 1261), 7063: (6923, 6215, 7476, 474, 708, 1261),
    7064: (6924, 6216, 7477, 474, 708, 1261), 7065: (6925, 6217, 7478, 474, 708, 1261),
    7066: (6926, 6218, 7479, 474, 708, 1261), 7067: (6927, 6219, 7480, 474, 708, 1261),
    7068: (6928, 6220, 7481, 474, 708, 1261), 7069: (6929, 6221, 7482, 474, 708, 1261),
    7070: (6930, 6222, 7483, 474, 708, 1261), 7071: (6931, 6223, 7484, 474, 708, 1261),
    7072: (6933, 6225, 7488, 475, 708, 1263), 7073: (6934, 6226, 7489, 475, 708, 1263),
    7074: (6935, 6227, 7491, 475, 708, 1264), 7075: (6936, 6228, 7492, 475, 708, 1264),
    7076: (6938, 6230, 7494, 475, 708, 1264), 7077: (6939, 6231, 7496, 475, 708, 1265),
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
    # FIX 2 — unify HISTORY_437 to Part A's canonical wording.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    note = note[:s] + HISTORY_437 + " و" + note[e:]
    # FIX 2b — unify the #504 fracture clause to Part A's canonical wording.
    # (#504: D carries the longer «جد محمد بن مسلم بن مهران» variant;
    #  #505 is identical across all four parts — asserted, not changed.)
    p = part_of[n]
    if p == "D":
        assert F504_D in note and F504_CANON not in note, (n, "D #504 variant not found")
        note = note.replace(F504_D, F504_CANON)
    else:
        assert F504_CANON in note, (n, "canonical #504 clause missing")
    assert F505_CANON in note, (n, "#505 clause missing or variant")
    num["note"] = note
    # numbering alert: first, contains all five numbers + يساوي/تساوي, no '=' or '#'
    assert tk is not None, (n, "437 has no TK-less record")
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert "ثم المدخل 6824 معن بن يزيد أو أبو يزيد" in note, (n, "no 6824 history sentence")
    assert "ثم المدخلان 6830 و6831 يشتركان في رقم الترجمة 6123 بصيغتي باء وجيم" in note, (n, "no 6830/6831 history sentence")
    assert "ثم صفحتا إسلام ويب 7378 و7379 ترجمتا التمييز باء وجيم" in note, (n, "no 7378/7379 history sentence")
    assert "ثم جسم إسلام ويب 7402 إحالة المغيرة أبو الوليد" in note, (n, "no 7402 history sentence")
    assert "ثم الترجمة 6146 المغيرة الأزدي بلا مدخل تقريب" in note, (n, "no 6146 history sentence")
    assert "ثم جسم إسلام ويب 7428 إحالة ملحان في ترجمة عبد الملك بن قتادة بن ملحان بلا رقم ترجمة" in note, (n, "no 7428 history sentence")
    assert "ثم جسم إسلام ويب 7454 إحالة منصور بن صفية في ترجمة منصور بن عبد الرحمن الحجبي بلا رقم ترجمة" in note, (n, "no 7454 history sentence")
    assert "ثم المدخل 6915 منقذ بن قيس المدني بلا ترجمة مستقلة في تهذيب الكمال أصلا" in note, (n, "no 6915 history sentence")
    assert "ثم جسم إسلام ويب 7470 إحالة المنهال في ترجمة عبد الملك بن قتادة بلا رقم ترجمة" in note, (n, "no 7470 history sentence")
    assert "ثم جسم إسلام ويب 7473 وهم منية أم يعلى بن منية بلا رقم ترجمة" in note, (n, "no 7473 history sentence")
    assert "ثم صفحتا إسلام ويب 7485 و7486 تتمة جسم الترجمة 6223 بلا رقم ترجمة فأزاحتا إسلام ويب مدخلين" in note, (n, "no 7485/7486 history sentence")
    assert "ثم جسم إسلام ويب 7490 إحالة مهران أبو المثنى في ترجمة مسلم بن المثنى بلا رقم ترجمة" in note, (n, "no 7490 history sentence")
    assert "ثم جسم إسلام ويب 7495 إحالة مهند بن عبد الرحمن تقدم في مهدي بلا رقم ترجمة" in note, (n, "no 7495 history sentence")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 50, (n, note.count("الكسر"))
    assert "بين المدخلين 6902 و6903" in note, (n, "no #501 (6902, 6903) brackets")
    assert "بين المدخلين 6918 و6919" in note, (n, "no #502 (6918, 6919) brackets")
    assert "بين المدخلين 6920 و6921" in note, (n, "no #503 (6920, 6921) brackets")
    assert "بين المدخلين 6934 و6935" in note, (n, "no #504 (6934, 6935) brackets")
    assert "بين المدخلين 6938 و6939" in note, (n, "no #505 (6938, 6939) brackets")
    # chain head in shuyukh (or the Prophet), next link in talamid.
    _sh = [x["name"] for x in rec["shuyukh"]]
    _ta = [x["name"] for x in rec["talamid"]]
    if rec["hi"] > 0:
        prev = rec["chain"][rec["hi"] - 1]
        assert prev in _sh or (prev == "رسول الله" and "النبي محمد" in _sh), (n, "chain head not in shuyukh")
    if rec["hi"] < len(rec["chain"]) - 1:
        assert rec["chain"][rec["hi"] + 1] in _ta, (n, "chain next not in talamid")
    for s_ in rec["shuyukh"] + rec["talamid"]:
        assert s_["status"] in ("thabit", "mukhtalaf", "mursal"), (n, s_)
    # full lists from the parts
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
    # ASSEMBLE NOTE (no data change): a dropped non-thabit name is
    # permitted when the dispute is documented — the name must appear in
    # the «القائمتان» note (asserted below for every dropped name) and,
    # where a sama' dispute exists, in a dedicated alert. Precedents in
    # delivered batches: 2908 (mukhtalaf), 2926 (mukhtalaf), 2930
    # (mursal), 2934 (mukhtalaf x2), 2944 (mukhtalaf), 3974 (mursal),
    # 4297 (mukhtalaf). In 437: 7064 drops the mursal أبو مسلم الجذمي
    # (documented in the «القائمتان» note and a dedicated alert).
    nonthabit_dropped = [x for x in drop_sh + drop_ta if dropped_status[x] != "thabit"]
    if nonthabit_dropped:
        print(f"  NOTE {n}: dropped non-thabit (documented): {[(x, dropped_status[x]) for x in nonthabit_dropped]}")
    # القائمتان alert is MANDATORY for every narrator
    q = [a for a in rec["alerts"] if a["name"] == "القائمتان"]
    assert q, (n, "no القائمتان alert")
    qnote = q[0]["note"]
    if len(full_sh) >= 2 and len(full_ta) >= 2:
        assert str(len(full_sh)) in qnote and str(len(full_ta)) in qnote, (n, "counts missing in القائمتان")
    for x in drop_sh + drop_ta:
        assert x in qnote, (n, "dropped name not documented:", x)
    # word-boundary check: «أبان» (ibn Aban, a proper name) contains the
    # substring أبا but is not the accusative kunya — the boundary version
    # still catches every real standalone «أبا» (6809 was fixed in the data)
    assert not re.search(r"أبا(?![\u0600-\u06FF])", qnote), (n, "أبا in القائمتان")
    # no '=' or '#' anywhere visible except full
    for a in rec["alerts"]:
        for field in ("name", "note"):
            v = a[field]
            assert "=" not in v and "#" not in v, (n, a["name"], field)
        assert a["name"] and a["note"], (n, "empty alert")
    # last alert is وفيات الصناديق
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

# HISTORY_437 identical in all 16 after FIX 2 (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_437 differs across records: {len(spans)} variants"
print("HISTORY_437 identical in all 16 (canonical Part A wording)")

out = os.path.join(ROOT, "data", "batch437.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch437_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE437 OK")
