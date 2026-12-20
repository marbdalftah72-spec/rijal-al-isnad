#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble433.py — assembles data/batch433.json + data/full_lists_archive/batch433_full.json
from the four part drafts (A: 6998-7001, B: 7002-7005, C: 7006-7009, D: 7010-7013).

Composition (tmp/433/survey433.md, verified independently by the survey
coordinator with direct reads + the assembly coordinator's own direct
reads of the coverage citations): entries 6839-6859 = 16 new (6998-7013)
+ 5 covered (6840 المغيرة بن شعبة <-292, batch19 record 292 + audit19;
6845 المغيرة بن عبد الرحمن الحزامي <-1072, batch66 record 1072 + audit66
line 3; 6850 المغيرة بن مسلم القسملي <-1081, batch67 record 1081 +
audit67 line 69; 6857 المفضل بن فضالة البصري <-1098, batch68 record 1098
+ audit68 lines 22-24; 6858 المفضل بن فضالة القتباني <-1074, batch67
record 1074 + audit67 line 20) + 0 deferred by name + 2 new breaks
(#498 IW 7402 referral of al-Mughira Abu al-Walid to the kunya section,
no TK number; #499 TK 6146 al-Mughira al-Azdi, numbered tarjama with no
Taqrib entry, target 6850 <-1081). The 432 boundary estimate is corrected
exactly (16th new is 6859, not 6855; 6845/6850/6857/6858 are covered, not
new). Offsets from live heads: TK = entry-708 (6839-6853), then -707 from
6854 (break #499); IW = TK+1256 until 7401, +1257 from 7403 (break #498);
Shamela 469 (6839-6852), 470 (6853+).

Numbering: HISTORY identical across all 16 notes after FIX 2 below;
fracture bodies identical after normalising per-narrator distance phrases.
Part A numbering.py carries MAP for all 16; HISTORY_433 = HISTORY_432 +
the 7402/6146 clauses (survey technical note). 44 fractures (#456-#499);
arwords covers 3-440.

FIX 1 (assembler, before assembly): part A kept زياد بن أبي زياد in
7001's full shuyukh list (14) as a dropped name with the note «والصحيح
أن بينهما رجلا فليس شيخا ثابتا». The coordinator's preserved count
decision (task brief): Ziyad is EXCLUDED from the shaykh box — «الشيوخ
13». The body itself says the correct view is that a man stands between
them, so he is not a shaykh at all: he is removed from the FULL shuyukh
list (14 -> 13), the القائمتان note count is corrected 14 -> 13, his name
is removed from the dropped-shuyukh enumeration, and the exclusion is
documented in the same note («وزياد بن أبي زياد مذكور في روى عن مقيدا
بأن الصحيح أن بينهما رجلا فليس شيخا فلم يدرج في القائمة أصلا»).
Consequence for the audit arithmetic: full relations 213 (107 shuyukh +
106 talamid), trimmed 116, dropped 97 — the survey's parenthetical
«107/115/99» is arithmetically wrong (213-115=98, not 99; the boxes
never held Ziyad, so they stay 116).

FIX 2 (assembler, before assembly): HISTORY_433 is NOT identical across
the four parts as drafted — the inherited 432 clauses differ in wording:
  6824 sentence: A «صفحة إسلام ويب 7372 رأسها الترجمة 6118 وهي المدخل
  6823» / B,C «إذ صفحة إسلام ويب 7372 رأسها 6118 وهو المدخل 6823» /
  D «صفحة إسلام ويب 7372 رأسها 6118 وهي المدخل 6823» (both «الترجمة»
  dropped);
  6830/6831 sentence: A/B/C «بصيغتي باء وجيم» / D «بصيغة ب للمدخل 6830
  وبصيغة ج للمدخل 6831»;
  7378/7379 sentence: A/B/C «ترجمتا التمييز باء وجيم ... من الترجمة
  6123 جيم» / D «ترجمتا التمييزين ... وهي ترجمة التمييز ج».
All 16 notes are unified to Part A's canonical wording (tmp/433/A/
numbering.py HISTORY_433 — the fullest, and the one the survey's
adjudication note prescribes); the facts are identical in all four
wordings. Asserted identical after assembly. Same class as 432 FIX 2.

FIX 3 (assembler, before assembly): the «القائمتان» notes of 7007 and
7008 carry standalone «أبا» in the included-lists prose («وأبا وائل
شقيق بن سلمة» in 7007; «وأبا الزبير المكي» and «وأبا مالك النخعي» in
7008) — grammatically accusative, but the book's convention (batch 398
rule, enforced by the assemble check) is the nominative «أبو» in
القائمتان notes. Normalised to «أبو» (7007: «أبا وائل» -> «أبو وائل»;
7008: «أبا الزبير» -> «أبو الزبير», «أبا مالك» -> «أبو مالك»). Same
class as 432 FIX 5.

FIX 5 (assembler, before assembly): MAP CORRECTION — 7009 (entry 6853)
is on Shamela 470, NOT 469. Part A's numbering.py MAP (and the survey's
MAP table line, copied from it) said 469, but the live Shamela texts
read directly by the coordinator prove otherwise: tmp/433/sh_469.txt
ENDS with entry 6852 (المغيرة بن النعمان) and tmp/433/sh_470.txt STARTS
with entry 6853 (المغيرة بن نهيك), followed by the two bracketed
referrals (المغيرة أبو الوليد / المغيرة الأزدي) and then 6854. Part C's
numbering.py MAP already had 470, and the draft note already says 470
in both its head and tail phrases — only the assembler's MAP (copied
from Part A) was wrong. The assembled MAP is corrected to 470; the
survey's offset section («الشاملة 470 (6853–6867)») was right all along
and its MAP table line was the error. Same class as 432 FIX 1 (no data
change needed in the draft note itself — it was already right).

FIX 4 (assembler, before assembly): box deaths by the governing record,
each verified by direct read of the governing record in its main batch
file (not by the parts' majority):
  - بكير بن عبد الله بن الأشج: record 242 (batch16) says «120 هـ» — the
    6999 box said 122; corrected to «ت 120 هـ» (trimmed + full).
  - عامر الشعبي: record 29 (batch2) says «104 هـ» — the 7007 box said
    103; corrected to «ت 104 هـ» (trimmed + full).
  - أبو إسحاق السبيعي: record 75 (batch5) says «129 هـ» — the 7000,
    7010 and 7011 boxes said 127; corrected to «ت 129 هـ» (trimmed +
    full, wherever present).
  - مسعر بن كدام: record 982 (batch61) says «ت 155 هـ» — the 7008 box
    said 153; corrected to «ت 155 هـ» (trimmed + full).
Same class as 432 FIX 4.

Coordinator notes (for the audit, NOT assembly blockers — verify433 will check):
- 6998: 3+6; jarh ملفوظ; hadith بلا نص; no death.
- 6999: 2+1; jarh مصوغ (Ibn Hibban alone); hadith بنصه (حديث الصبر);
  no death; «والد عيسى بن المغيرة» (5824); «عم جده حكيم بن حزام مرسل».
- 7000: 7+9 -> 6+6; jarh مصوغ; hadith بنصه (حديثا أم حبيبة والضيافة);
  no death; «وهذا جميع ما له عندهم».
- 7001: 13+20 -> 6+6 (FIX 1: Ziyad excluded, 13 not 14); jarh ملفوظ
  متعارض; hadith بنصه (حديث جعفر مؤتة); death 186 أو 188; «والد عياش
  بن المغيرة» + عرض الرشيد عليه القضاء.
- 7002: 4+5; jarh ملفوظ متعارض; hadith بلا نص; death partial «مات سنة
  بضع ومائة»; تمييزه عن 7001 (وهم ابن أبي حاتم في التوثيق إنما هو لـ7001).
- 7003: 20+12 -> 6+6; jarh ملفوظ; hadith بلا نص; death 243.
- 7004: 1+1; jarh مصوغ; hadith بموضوعه (حديث الجنائز بلا متن); no death;
  «روى له النسائي حديثا واحدا».
- 7005: 2+3; jarh مصوغ; hadith بنصه (حديث الوضوء); death partial «مات
  قبل مكحول»; واثلة بن الأسقع مستبعد (رؤية لا رواية — «تحفظ واثلة» alert).
- 7006: 1+2; jarh مصوغ; hadith بنصه (حديث «أعقلها وتوكل»); no death.
- 7007: 26+25 -> 6+6; jarh ملفوظ متعارض; hadith بلا نص; death 136 على
  الصحيح; تعارض التدليس («كان يدلس» ضد «لا يدلس»); «ولد أعمى».
- 7008: 5+6; jarh ملفوظ; hadith بنصه (حديثا آية القتل والحشر); no death;
  «وهذا جميع ما له عندهم».
- 7009: 2+1; jarh غير مذكور; hadith بنصه (حديث البصل); no death; «روى
  له ابن ماجه حديثين».
- 7010: 14+11 -> 6+6; jarh ملفوظ; hadith بلا نص; no death.
- 7011: 3+2; jarh ملفوظ; hadith بنصه (حديثا الحسن بن علي وسفينة نوح);
  no death; خلاف «هو ابن صالح» موثق كاملا بلا حسم (ترجمة مستقلة مرقمة
  ومدخل مستقل — القرار الحاسم الرابع في المسح).
- 7012: 3+2; jarh ملفوظ; hadith بلا نص; no death; «تمييز» + «الشيخ
  الآخر» في ذيل جسم 7011; قول ابن معين في جاره السهمي لا فيه (خارج جرحه).
- 7013: 1+0; jarh غير مذكور; hadith بلا نص; death 252; chain ثنائية
  العقدة [أبوه، 7013] بلا تلميذ مسمى (سابقة 1699/2278); «حفيد الذي
  قبله» (6858 <-1074) + «تمييز».
- ALERTS: no narrator has 6 alerts (max 5), so the 381/382 ordering
  convention is vacuous here. The assemble assert is <= 6.
- Numbering notes carry 44 breaks (#456-#499); arwords extended to 440
  in tmp/433/numbering.py (the audit_checks433.py arnum() must be
  extended the same way or the distance-phrase check fails).
"""
import copy
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

def load(p):
    with open(os.path.join(ROOT, "tmp", "433", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "433", p, "full_lists.json"), encoding="utf-8") as f:
        return json.load(f)

records = []
full_lists = {}
for p in PARTS:
    draft = load(p)
    assert isinstance(draft, list) and len(draft) == 4, (p, len(draft))
    records.extend(draft)
    fl = load_full(p)
    for k, v in fl.items():
        assert k not in full_lists, f"duplicate full list {k}"
        full_lists[k] = v

records.sort(key=lambda r: r["n"])
assert [r["n"] for r in records] == list(range(6998, 7014)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(6998, 7014)}, set(full_lists)

# Canonical HISTORY_433 (Part A wording) — FIX 2.
sys.path.insert(0, os.path.join(ROOT, "tmp", "433", "A"))
import numbering as numA
HISTORY_433 = numA.HISTORY_433
assert HISTORY_433.startswith("وكان في أول الدفعة 417"), "HISTORY_433 head"
assert "ثم المدخل 6824 معن بن يزيد أو أبو يزيد" in HISTORY_433
assert "ثم المدخلان 6830 و6831 يشتركان في رقم الترجمة 6123 بصيغتي باء وجيم" in HISTORY_433
assert "ثم صفحتا إسلام ويب 7378 و7379 ترجمتا التمييز باء وجيم" in HISTORY_433
assert "ثم جسم إسلام ويب 7402 إحالة المغيرة أبو الوليد" in HISTORY_433
assert "ثم الترجمة 6146 المغيرة الأزدي بلا مدخل تقريب" in HISTORY_433

# keyed by n: (entry, TK, IW, Shamela, IW-offset); TK None for no record (none in 433)
MAP = {
    6998: (6839, 6131, 7387, 469, 708, 1256), 6999: (6841, 6133, 7389, 469, 708, 1256),
    7000: (6842, 6134, 7390, 469, 708, 1256), 7001: (6843, 6135, 7391, 469, 708, 1256),
    7002: (6844, 6136, 7392, 469, 708, 1256), 7003: (6846, 6138, 7394, 469, 708, 1256),
    7004: (6847, 6139, 7395, 469, 708, 1256), 7005: (6848, 6140, 7396, 469, 708, 1256),
    7006: (6849, 6141, 7397, 469, 708, 1256), 7007: (6851, 6143, 7399, 469, 708, 1256),
    7008: (6852, 6144, 7400, 469, 708, 1256), 7009: (6853, 6145, 7401, 470, 708, 1256),
    7010: (6854, 6147, 7404, 470, 707, 1257), 7011: (6855, 6148, 7405, 470, 707, 1257),
    7012: (6856, 6149, 7406, 470, 707, 1257), 7013: (6859, 6152, 7409, 470, 707, 1257),
}

# FIX 4 — box deaths by the governing record (verified by direct read):
#   record 242 (batch16) بكير بن عبد الله بن الأشج: 120; record 29
#   (batch2) عامر الشعبي: 104; record 75 (batch5) أبو إسحاق السبيعي:
#   129; record 982 (batch61) مسعر بن كدام: 155.
DEATH_FIX = {
    ("بكير بن عبد الله بن الأشج", "ت 122 هـ"): "ت 120 هـ",
    ("عامر الشعبي", "ت 103 هـ"): "ت 104 هـ",
    ("أبو إسحاق السبيعي", "ت 127 هـ"): "ت 129 هـ",
    ("مسعر بن كدام", "ت 153 هـ"): "ت 155 هـ",
}

def fix_box_deaths(entries, n):
    fixed = []
    for x in entries:
        key = (x["name"], x.get("death"))
        if key in DEATH_FIX:
            x["death"] = DEATH_FIX[key]
            fixed.append((n, x["name"], key[1], DEATH_FIX[key]))
    return fixed

# FIX 3 — nominative «أبو» in القائمتان notes (batch 398 convention).
ABA_FIX = {7007: [("أبا وائل", "أبو وائل")], 7008: [("أبا الزبير", "أبو الزبير"), ("أبا مالك", "أبو مالك")]}

# FIX 1 — 7001: Ziyad ibn Abi Ziyad excluded from the full shuyukh list.
ZIYAD_OLD_COUNT = "ـ 14 من الشيوخ و20 من التلاميذ ـ"
ZIYAD_NEW_COUNT = "ـ 13 من الشيوخ و20 من التلاميذ ـ"
ZIYAD_OLD_DROP = "ويزيد بن أبي عبيد وزياد بن أبي زياد والصحيح أن بينهما رجلا فليس شيخا ثابتا وأسقط القطع من التلاميذ"
ZIYAD_NEW_DROP = "ويزيد بن أبي عبيد وأسقط القطع من التلاميذ"
ZIYAD_OLD_TAIL = "وأبقينا طرفي السلسلة هشام بن عروة وأبو مصعب أحمد بن أبي بكر الزهري والكامل في الأرشيف قبل القطع"
ZIYAD_NEW_TAIL = "وأبقينا طرفي السلسلة هشام بن عروة وأبو مصعب أحمد بن أبي بكر الزهري وزياد بن أبي زياد مذكور في روى عن مقيدا بأن الصحيح أن بينهما رجلا فليس شيخا فلم يدرج في القائمة أصلا والكامل في الأرشيف قبل القطع"

trimmed, full = [], []
death_fixes = []
ziyad_fix = []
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
    # FIX 2 — unify HISTORY_433 to Part A's canonical wording.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    note = note[:s] + HISTORY_433 + " و" + note[e:]
    num["note"] = note
    # numbering alert: first, contains all five numbers + يساوي/تساوي, no '=' or '#'
    assert tk is not None, (n, "433 has no TK-less record")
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
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 44, (n, note.count("الكسر"))
    # FIX 3 — «أبا» -> «أبو» in the القائمتان note.
    for a in rec["alerts"]:
        if a["name"] == "القائمتان" and n in ABA_FIX:
            for old, new in ABA_FIX[n]:
                assert a["note"].count(old) >= 1, (n, "أبا phrase missing", old)
                a["note"] = a["note"].replace(old, new)
    # FIX 1 — 7001: remove Ziyad from the full list + fix the القائمتان note.
    fl = full_lists[str(n)]
    if n == 7001:
        assert [x["name"] for x in fl["shuyukh"]].count("زياد بن أبي زياد") == 1, "Ziyad premise"
        assert not any(x["name"] == "زياد بن أبي زياد" for x in rec["shuyukh"]), "Ziyad in box"
        fl["shuyukh"] = [x for x in fl["shuyukh"] if x["name"] != "زياد بن أبي زياد"]
        assert len(fl["shuyukh"]) == 13, (n, len(fl["shuyukh"]))
        q = [a for a in rec["alerts"] if a["name"] == "القائمتان"][0]
        assert ZIYAD_OLD_COUNT in q["note"], (n, "count phrase missing")
        assert ZIYAD_OLD_DROP in q["note"], (n, "drop phrase missing")
        assert ZIYAD_OLD_TAIL in q["note"], (n, "tail phrase missing")
        q["note"] = q["note"].replace(ZIYAD_OLD_COUNT, ZIYAD_NEW_COUNT)
        q["note"] = q["note"].replace(ZIYAD_OLD_DROP, ZIYAD_NEW_DROP)
        q["note"] = q["note"].replace(ZIYAD_OLD_TAIL, ZIYAD_NEW_TAIL)
        ziyad_fix.append((n, "full shuyukh 14 -> 13; note count 14 -> 13; exclusion documented"))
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
    for x in drop_sh + drop_ta:
        assert dropped_status[x] == "thabit", (n, "non-thabit dropped:", x, dropped_status[x])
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

# HISTORY_433 identical in all 16 after FIX 2 (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_433 differs across records: {len(spans)} variants"
print("HISTORY_433 identical in all 16 (canonical Part A wording)")
print("box-death fixes applied (FIX 4):", death_fixes)
print("Ziyad fix applied (FIX 1):", ziyad_fix)

out = os.path.join(ROOT, "data", "batch433.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch433_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE433 OK")
