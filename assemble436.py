#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble436.py — assembles data/batch436.json + data/full_lists_archive/batch436_full.json
from the four part drafts (A: 7046-7049, B: 7050-7053, C: 7054-7057, D: 7058-7061).

Composition (tmp/436/survey436.md, verified independently by the survey
coordinator with direct reads): entries 6903-6921 = 16 new (7046-7061)
+ 2 covered (6908 منصور بن المعتمر <-74, batch5 record 74; 6918 المنهال
بن عمرو <-727, batch45 record 727 + audit45 line 75 «التقريب 6918») + 1
deferred by name (#248: 6915 منقذ بن قيس المدني — CORRECTING the 435
survey's prediction that 6915 was new: no independent TK tarjama exists,
bodies run TK 6207 then 6208 with nothing between; deferred on the 6671
precedent) + 2 new breaks (#502 IW 7470 referral of المنهال in the
tarjama of عبد الملك بن قتادة, target covered <-4971; #503 IW 7473 wahm
page of منية أم يعلى بن منية).
Offsets from live heads: TK = entry-707 for 6903-6914, then -708 from
6916 (after deferred 6915); IW = TK+1259 until TK 6210 (IW 7469), +1260
from TK 6211 (break #502), +1261 from TK 6213 (break #503); Shamela 473
(6903-6918), 474 (6919-6921).

Numbering: HISTORY identical across all 16 notes after FIX 2 below;
fracture bodies identical after normalising per-narrator distance phrases.
Part A numbering.py carries MAP for all 16; HISTORY_436 = HISTORY_435 +
the 6915-deferral clause + the 7470 (#502) and 7473 (#503) clauses.
48 fractures (#456-#503); arwords covers 3-503 (audit_checks436.py
arnum() must carry the same forms).

FIX 2 (assembler, before assembly): HISTORY_436 is NOT identical across
the four parts as drafted — the inherited 6824/6830-6831/7378-7379/7402
clauses differ in wording (same class as 433/434/435 FIX 2), and the new
clauses differ (6915: B adds «مولى ابن عمر»; #501: A alone carries «في
ترجمة منصور بن عبد الرحمن الحجبي»; #503: A alone carries «أم يعلى بن
منية» and «مدخلا آخر»). All 16 notes are unified to Part A's canonical
wording (tmp/436/A/numbering.py HISTORY_436 — the fullest); the facts are
identical in all wordings. Asserted identical after assembly.
FIX 2b (assembler): the #502/#503 FRACTURE clauses (target descriptions)
also differ across parts: #502 A/B/D «...هدفه عبد الملك بن قتادة بن
ملحان مغطى بالراوي 4971» / C «...هدفه عبد الملك بن قتادة مغطى بالراوي
4971» (drops «بن ملحان»); #503 A/C «وهم منية هدفه منية أم يعلى بن منية
والوهم تسميتها أباه» / B «وهم منية والد يعلى بن منية هدفه منية أم يعلى
بن منية ليست مدخلا مرقما» / D «وهم منية هدفه منية أم يعلى بن منية وأبو
يعلى أمية ومنية أمه». Unified to Part A's canonical wording per part.
FIX 4 (assembler, before assembly): ONE box/full-list death fix, verified
by direct read of the governing record in its main batch file:
  - عبيد بن سعيد الأموي: the 7058 full list says «غير مذكورة» but the
    governing record 5113 (batch314) says «مات سنة مائتين» (full: «عبيد
    [ويقال: عبيد الله] ابن سعيد ابن أبان ابن سعيد ابن العاص الأموي ثقة
    من التاسعة مات سنة مائتين م س ق») and the only other delivered box
    says «ت 200 هـ» — the part-D «tie -> غير مذكورة» claim is wrong on
    the count (no tie exists). Corrected to «ت 200 هـ».
Other disputed deaths needed no fix (all already the governing record's
value, verified by direct read): عامر الشعبي ت 104 هـ (record 29;
majority said 103); سليمان بن بلال ت 177 هـ (record 1059; majority said
172); داود بن عبد الرحمن العطار «ت 174 أو 175 هـ» (record 3095); مهدي
بن ميمون ت 172 هـ (record 1067; tie 9-9); محمد بن غالب تمتام ت 283 هـ
(no governing record yet in the book; famous value, tie 2-2); أبو إسحاق
السبيعي ت 129 هـ (record 75; majority said 127); إسماعيل بن عياش
«ت 181 أو 182 هـ» (record 1104; majority said 181); سعد بن طريف
«غير مذكورة» (record 3451; minority said 141); أبو حمزة الثمالي ت 148 هـ
(tie 1-1; governing record 2276 says «ت في خلافة أبي جعفر» 136-158,
compatible with 148, no contradiction); الليث بن سعد ت 175 هـ (record
49); الزهري ت 124 هـ (record 9 «ابن شهاب الزهري»); القعنبي ت 221 هـ
(record 98 «القعنبي»); سفيان بن منقذ «غير مذكورة» (record 3614).

Coordinator notes (for the audit, NOT assembly blockers — verify436 will check):
- 7046: 16+19 -> 6+6; jarh ملفوظ; hadith بنصه (ابن ماجه «جعل حريم النخل مد جريدها»); no death; «ثابت بن محمد العبدي» in full list, dropped with «قلب اسم محمد بن ثابت» note; محمد بن ثابت in box.
- 7047: 5+18 -> 5+6; 6 alerts; «ابن صفية» (هدف الكسر #501) + «تضعيف ابن حزم» + «سنة الوفاة»; death 137 أو 138.
- 7048: 3+4; 5 alerts; «علامة قد على الحسن البصري» + «التمييز عن البرجمي».
- 7049: 1+1; 4 alerts.
- 7050: 30+35 -> 6+6; 6 alerts.
- 7051: 6+10 -> 6+6; 5 alerts; jarh «غير مذكور»; hadith بلا متن («روى له ابن ماجه في التفسير» فقط); شيخه «أبو حمزة» بلا نسب (تنبيه مستقل); «فق وحده» تنبيه.
- 7052: 2+5; 4 alerts.
- 7053: 6+14 -> 6+6; 6 alerts; تمييز عن 7054.
- 7054: 1+3; 4 alerts; تمييز عن الأسدي 7053.
- 7055: 1+1; 5 alerts; شيخه «عمر» بلا نسب (تنبيه مستقل).
- 7056: 3+3; 4 alerts; تمييز عن المدني المؤجل #248.
- 7057: 5+25 -> 5+6; 4 alerts; أبوه محمد بن المنكدر (229) شيخ ورأس السلسلة; death 180.
- 7058: 11+16 -> 6+6; 5 alerts; jarh ملفوظ كامل; hadith بلا نص; no death.
- 7059: 4+1; 5 alerts; «روايته عن أبيه» (أبوه 4192 شيخ من قائمة «روى عن»); jarh مصوغ (ابن حبان وحده); hadith بلا نص; no death.
- 7060: 3+1; 5 alerts; «الأردني ويقال الأزدي»; jarh ملفوظ; hadith بلا نص; no death.
- 7061: 3+3; 6 alerts; «الزهري من أقرانه» + «أبوه وجده» (عكرمة 5344 وعبد الرحمن بن الحارث 509 ليسا في قائمة «روى عن»); jarh مصوغ (ابن حبان وحده); hadith بلا نص; no death.
- ALERTS: 7061 has 6 alerts; the 6th is the generic «وفيات الصناديق» boilerplate, which the render [:5] cap hides — all load-bearing alerts sit within the first 5 (381/382 convention). Max 6 elsewhere.
- Numbering notes carry 48 breaks (#456-#503); arwords extended to 503 in tmp/436/numbering.py (the audit_checks436.py arnum() must be extended the same way or the distance-phrase check fails).
"""
import copy
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

def load(p):
    with open(os.path.join(ROOT, "tmp", "436", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "436", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7046, 7062)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7046, 7062)}, set(full_lists)

# Canonical HISTORY_436 (Part A wording) — FIX 2.
sys.path.insert(0, os.path.join(ROOT, "tmp", "436", "A"))
import numbering as numA
HISTORY_436 = numA.HISTORY_436
assert HISTORY_436.startswith("وكان في أول الدفعة 417"), "HISTORY_436 head"
assert "ثم المدخل 6824 معن بن يزيد أو أبو يزيد" in HISTORY_436
assert "ثم المدخلان 6830 و6831 يشتركان في رقم الترجمة 6123 بصيغتي باء وجيم" in HISTORY_436
assert "ثم صفحتا إسلام ويب 7378 و7379 ترجمتا التمييز باء وجيم" in HISTORY_436
assert "ثم جسم إسلام ويب 7402 إحالة المغيرة أبو الوليد" in HISTORY_436
assert "ثم الترجمة 6146 المغيرة الأزدي بلا مدخل تقريب" in HISTORY_436
assert "ثم جسم إسلام ويب 7428 إحالة ملحان في ترجمة عبد الملك بن قتادة بن ملحان بلا رقم ترجمة" in HISTORY_436
assert "ثم جسم إسلام ويب 7454 إحالة منصور بن صفية في ترجمة منصور بن عبد الرحمن الحجبي بلا رقم ترجمة" in HISTORY_436
assert "ثم المدخل 6915 منقذ بن قيس المدني بلا ترجمة مستقلة في تهذيب الكمال أصلا" in HISTORY_436
assert "ثم جسم إسلام ويب 7470 إحالة المنهال في ترجمة عبد الملك بن قتادة بلا رقم ترجمة" in HISTORY_436
assert "ثم جسم إسلام ويب 7473 وهم منية أم يعلى بن منية بلا رقم ترجمة" in HISTORY_436

# FIX 2b — canonical #502/#503 fracture clauses (Part A wording).
F502_CANON = "إحالة المنهال في ترجمة عبد الملك بن قتادة هدفه عبد الملك بن قتادة بن ملحان مغطى بالراوي 4971"
F502_C = "إحالة المنهال في ترجمة عبد الملك بن قتادة هدفه عبد الملك بن قتادة مغطى بالراوي 4971"
F503_CANON = "وهم منية هدفه منية أم يعلى بن منية والوهم تسميتها أباه"
F503_B = "وهم منية والد يعلى بن منية هدفه منية أم يعلى بن منية ليست مدخلا مرقما"
F503_D = "وهم منية هدفه منية أم يعلى بن منية وأبو يعلى أمية ومنية أمه"

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7046: (6903, 6196, 7455, 473, 707, 1259), 7047: (6904, 6197, 7456, 473, 707, 1259),
    7048: (6905, 6198, 7457, 473, 707, 1259), 7049: (6906, 6199, 7458, 473, 707, 1259),
    7050: (6907, 6200, 7459, 473, 707, 1259), 7051: (6909, 6202, 7461, 473, 707, 1259),
    7052: (6910, 6203, 7462, 473, 707, 1259), 7053: (6911, 6204, 7463, 473, 707, 1259),
    7054: (6912, 6205, 7464, 473, 707, 1259), 7055: (6913, 6206, 7465, 473, 707, 1259),
    7056: (6914, 6207, 7466, 473, 707, 1259), 7057: (6916, 6208, 7467, 473, 708, 1259),
    7058: (6917, 6209, 7468, 473, 708, 1259), 7059: (6919, 6211, 7471, 474, 708, 1260),
    7060: (6920, 6212, 7472, 474, 708, 1260), 7061: (6921, 6213, 7474, 474, 708, 1261),
}

# FIX 4 — box/full-list deaths by the governing record (verified by direct read):
#   record 5113 (batch314) عبيد بن سعيد الأموي: ت 200 هـ (full: «مات سنة مائتين»).
DEATH_FIX = {
    ("عبيد بن سعيد الأموي", "غير مذكورة"): "ت 200 هـ",
}

def fix_box_deaths(entries, n):
    fixed = []
    for x in entries:
        key = (x["name"], x.get("death"))
        if key in DEATH_FIX:
            x["death"] = DEATH_FIX[key]
            fixed.append((n, x["name"], key[1], DEATH_FIX[key]))
    return fixed

trimmed, full = [], []
death_fixes = []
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
    # FIX 2 — unify HISTORY_436 to Part A's canonical wording.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    note = note[:s] + HISTORY_436 + " و" + note[e:]
    # FIX 2b — unify the #502/#503 fracture clauses to Part A's canonical wording.
    # (#502: C drops «بن ملحان»; #503: B and D carry different tails.)
    p = part_of[n]
    if p == "C":
        assert F502_C in note and F502_CANON not in note, (n, "C #502 variant not found")
        note = note.replace(F502_C, F502_CANON)
    else:
        assert F502_CANON in note, (n, "canonical #502 clause missing")
    if p == "B":
        assert F503_B in note and F503_CANON not in note, (n, "B #503 variant not found")
        note = note.replace(F503_B, F503_CANON)
    elif p == "D":
        assert F503_D in note and F503_CANON not in note, (n, "D #503 variant not found")
        note = note.replace(F503_D, F503_CANON)
    else:
        assert F503_CANON in note, (n, "canonical #503 clause missing")
    num["note"] = note
    # numbering alert: first, contains all five numbers + يساوي/تساوي, no '=' or '#'
    assert tk is not None, (n, "436 has no TK-less record")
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
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 48, (n, note.count("الكسر"))
    assert "بين المدخلين 6902 و6903" in note, (n, "no #501 (6902, 6903) brackets")
    assert "بين المدخلين 6918 و6919" in note, (n, "no #502 (6918, 6919) brackets")
    assert "بين المدخلين 6920 و6921" in note, (n, "no #503 (6920, 6921) brackets")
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
    # FIX 4 — box deaths (trimmed boxes now, full lists below).
    death_fixes += fix_box_deaths(rec["shuyukh"], n)
    death_fixes += fix_box_deaths(rec["talamid"], n)
    # full lists from the parts
    fl = full_lists[str(n)]
    rec["shuyukh_full"] = copy.deepcopy(fl["shuyukh"])
    rec["talamid_full"] = copy.deepcopy(fl["talamid"])
    death_fixes += fix_box_deaths(rec["shuyukh_full"], n)
    death_fixes += fix_box_deaths(rec["talamid_full"], n)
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
    # 4297 (mukhtalaf). In 436: no dropped non-thabit (all relations
    # thabit; 7061 KEEPS الزهري in the box with a dedicated تحفظ alert
    # «وهو من أقرانه» on the 7043 precedent).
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

# HISTORY_436 identical in all 16 after FIX 2 (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_436 differs across records: {len(spans)} variants"
print("HISTORY_436 identical in all 16 (canonical Part A wording)")
print("box-death fixes applied (FIX 4):", death_fixes)

out = os.path.join(ROOT, "data", "batch436.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch436_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE436 OK")
