#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble432.py — assembles data/batch432.json + data/full_lists_archive/batch432_full.json
from the four part drafts (A: 6982-6985, B: 6986-6989, C: 6990-6993, D: 6994-6997).

Composition (tmp/432/survey432.md, verified independently by the survey
coordinator with direct reads): entries 6819-6838 = 16 new (6982-6997)
+ 4 covered (6820 معن بن عيسى القزاز <-1185, batch74 record 1185 +
audit74 line 24; 6824 معن بن يزيد أو أبو يزيد <-6985 SAME BATCH — same
man as 6823, four live proofs in the survey's decisive ruling; 6825
معيقيب بن أبي فاطمة <-460, batch29 record 460 + audit29 line 15;
6834 المغيرة بن زياد البجلي <-996, batch62 record 996 + audit62 line
31) + 0 deferred by name + 0 new breaks. The 431 boundary estimate is
corrected exactly (16th new is 6838, not 6837; 6824 is covered, not new).
Offsets from live heads: TK = entry-705 (6819-6823), then -706 from 6825
(6824 has no numbered TK tarjama), then -707 at 6830 and -708 from 6831
(6830/6831 share TK 6123, forms (b)/(c)); IW = TK+1254 until 7377, +1255
at 7378, +1256 from 7379; Shamela 468 (6819-6833), 469 (6834+).

Numbering: HISTORY identical across all 16 notes after FIX 2 below;
fracture bodies identical after normalising per-narrator distance phrases.
Part A numbering.py carries MAP for all 16; HISTORY_432 = HISTORY_431 +
the 6824 / 6830-6831 / 7378-7379 clauses (survey technical note). 42
fractures (#456-#497); arwords covers 3-420.

FIX 1 (assembler, before assembly): part C wrote Shamela 469 in the
numbering notes of 6992 (entry 6832) and 6993 (entry 6833), following the
survey MAP line — WRONG. The live Shamela texts, read directly by the
coordinator: sh_468.txt ENDS with entry 6833 and sh_469.txt STARTS with
entry 6834, so 6992/6993 are on Shamela 468. Corrected in the assembled
notes only (head phrase «وصفحة الشاملة 469» and tail phrase «من الشاملة
469» -> 468; the break phrase «والكسر 469 صفحة إسلام ويب» is untouched).
Parts A/B/D are correct (468 for 6982-6991, 469 for 6994-6997).

FIX 2 (assembler, before assembly): HISTORY_432 is NOT identical across
the four parts as drafted — the three 432 clauses differ in wording:
  6824 sentence: A «رأسها الترجمة 6118 وهي المدخل 6823» / B «رأسها 6118
  يساوي 6823» / C «إذ صفحة إسلام ويب 7372 رأسها 6118 وهو المدخل 6823» /
  D «رأسها 6118 وهي المدخل 6823»;
  6830/6831 sentence: A/B/C «بصيغتي باء وجيم» / D «بصيغة ب للمدخل 6830
  وبصيغة ج للمدخل 6831»;
  7378/7379 sentence: A/B/C «ترجمتا التمييز باء وجيم ... من الترجمة
  6123 جيم» / D «ترجمتا التمييزين ... وهي ترجمة التمييز ج».
All 16 notes are unified to Part A's canonical wording (tmp/432/A/
numbering.py HISTORY_432 — the fullest, and the one the survey's
adjudication note prescribes); the facts are identical in all four
wordings. Asserted identical after assembly.

FIX 3 (assembler, before assembly): part C wrote hi=1 for 6990, but its
chain is [النبي محمد, أبو بردة, المغيرة بن أبي بردة, سليمان بن المغيرة
بن أبي بردة, أسلم بن سليمان بن المغيرة بن أبي بردة, محبوب بن الحسن
البصري] — the narrator sits at index 2, not 1. hi corrected to 2.
6990's chain lies OUTSIDE the boxes by design (0/0, precedent 6956,
documented in its «سلسلته خارج الصناديق» alert), so it is exempt from
the chain-ends-in-boxes checks below.

FIX 4 (assembler, before assembly): box deaths by the governing record,
each verified by direct read of the governing record in its main batch
file (not by the parts' majority):
  - أبو نعيم الفضل بن دكين: record 80 (batch5) says «218 هـ» — the 6992
    box said 219; corrected to «ت 218 هـ» (trimmed + full).
  - وهب بن منبه: record 88 (batch6) says «114 هـ» — the 6993 box said
    110; corrected to «ت 114 هـ» (trimmed + full).
  - أبو هريرة: record 1 (batch1) says «57 هـ» — the boxes in 6987, 6989
    and 6993 said 59; corrected to «ت 57 هـ» (trimmed + full, 3 records).

FIX 5 (assembler, before assembly): the «القائمتان» notes of 6991 and
6993 carry standalone «أبا» in the included-lists prose («فأدرجنا الشيخ
أبا برزة الأسلمي» x2 in 6991; «وأبا هريرة» in 6993) — grammatically
accusative, but the book's convention (batch 398 rule, enforced by the
assemble check) is the nominative «أبو» in القائمتان notes. Normalised
to «أبو» (6991: «أبا برزة» -> «أبو برزة» x2; 6993: «وأبا هريرة» ->
«وأبو هريرة» x1). Delivered precedent for accusative «أبا» in such notes
exists (6234 in batch385, 6511 in batch402) but the standing check
forbids it and the task forbids weakening the check, so the data is fixed.

Coordinator notes (for the audit, NOT assembly blockers — verify432 will check):
- 6982: 4+7 -> 4+6; jarh ملفوظ; hadith بنصه (حديثان); no death.
- 6983: 1+0; jarh غير مذكور; hadith بلا نص; no death; no named talmid.
- 6984: 2+4; jarh مصوغ (Ibn Hibban alone); hadith بلا نص; no death.
- 6985: 1+3; jarh غير مذكور; hadith بنصه (حديثان); death 64 (قتل بمرج
  راهط); covers 6824; shaykh the Prophet by sahaba.
- 6986: 2+5; jarh مصوغ; hadith بلا نص; no death.
- 6987: 8+12 -> 6+6; jarh ملفوظ; hadith بموضوعه (صلاة الزبير الغداة);
  no death; عمير بن ربيعة stays DROPPED (in «روى عن» bound by «فيما
  قيل» and «وهو من أقرانه» — documented by name in «القائمتان» and in
  the «تحفظ عمير بن ربيعة» alert); كعب الأحبار likewise dropped.
- 6988: 1+1; jarh غير مذكور; hadith بنصه (قول ابن عمر); no death.
- 6989: 2+8 -> 2+6; jarh ملفوظ; hadith بنصه (حديث البحر); death
  partial «مات بعد المائة»; third talmid is ONE man: «سعيد بن سلمة
  المخزومي» (not «سلمة بن سعيد» nor «عبد الله بن سعيد»).
- 6990: 0+0; jarh غير مذكور; hadith بلا نص; no death; chain outside
  boxes (FIX 3); TK 6123 (b), IW 7378.
- 6991: 1+1; jarh مصوغ; hadith بنصه («أسلم سالمها الله»); no death;
  TK 6123 (c), IW 7379.
- 6992: 2+2; jarh ملفوظ; hadith بنصه (حديث الاستغفار مائة مرة); no
  death; Shamela 468 (FIX 1).
- 6993: 10+21 -> 6+6; jarh ملفوظ; hadith بنصه (حديث الإعتام); no death;
  Shamela 468 (FIX 1).
- 6994: 2+3; jarh مصوغ; hadith بنصه (حديث الدجال); no death.
- 6995: 1+3; jarh مصوغ; hadith بلا نص; no death.
- 6996: 1+3; jarh مصوغ; hadith بنصه (حديث العشر صلوات); no death.
- 6997: 13+9 -> 6+6; jarh ملفوظ; hadith بلا نص; death 200.
- ALERTS: no narrator has 6 alerts (max 5), so the 381/382 ordering
  convention is vacuous here. The assemble assert is <= 6.
- Numbering notes carry 42 breaks (#456-#497); arwords extended to 420
  in tmp/432/numbering.py (the audit_checks432.py arnum() must be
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
    with open(os.path.join(ROOT, "tmp", "432", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "432", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(6982, 6998)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(6982, 6998)}, set(full_lists)

# Canonical HISTORY_432 (Part A wording) — FIX 2.
sys.path.insert(0, os.path.join(ROOT, "tmp", "432", "A"))
import numbering as numA
HISTORY_432 = numA.HISTORY_432
assert HISTORY_432.startswith("وكان في أول الدفعة 417"), "HISTORY_432 head"
assert "ثم المدخل 6824 معن بن يزيد أو أبو يزيد" in HISTORY_432
assert "ثم المدخلان 6830 و6831 يشتركان في رقم الترجمة 6123 بصيغتي باء وجيم" in HISTORY_432
assert "ثم صفحتا إسلام ويب 7378 و7379 ترجمتا التمييز باء وجيم" in HISTORY_432

# keyed by n: (entry, TK, IW, Shamela, IW-offset); TK None for no record (none in 432)
MAP = {
    6982: (6819, 6114, 7368, 468, 1254), 6983: (6821, 6116, 7370, 468, 1254),
    6984: (6822, 6117, 7371, 468, 1254), 6985: (6823, 6118, 7372, 468, 1254),
    6986: (6826, 6120, 7374, 468, 1254), 6987: (6827, 6121, 7375, 468, 1254),
    6988: (6828, 6122, 7376, 468, 1254), 6989: (6829, 6123, 7377, 468, 1254),
    6990: (6830, 6123, 7378, 468, 1255), 6991: (6831, 6123, 7379, 468, 1256),
    6992: (6832, 6124, 7380, 468, 1256), 6993: (6833, 6125, 7381, 468, 1256),
    6994: (6835, 6127, 7383, 469, 1256), 6995: (6836, 6128, 7384, 469, 1256),
    6996: (6837, 6129, 7385, 469, 1256), 6997: (6838, 6130, 7386, 469, 1256),
}

# FIX 4 — box deaths by the governing record (verified by direct read):
#   record 80 (batch5) أبو نعيم: 218; record 88 (batch6) وهب بن منبه: 114;
#   record 1 (batch1) أبو هريرة: 57.
DEATH_FIX = {
    ("أبو نعيم الفضل بن دكين", "ت 219 هـ"): "ت 218 هـ",
    ("وهب بن منبه", "ت 110 هـ"): "ت 114 هـ",
    ("أبو هريرة", "ت 59 هـ"): "ت 57 هـ",
}

def fix_box_deaths(entries, n):
    fixed = []
    for x in entries:
        key = (x["name"], x.get("death"))
        if key in DEATH_FIX:
            x["death"] = DEATH_FIX[key]
            fixed.append((n, x["name"], key[1], DEATH_FIX[key]))
    return fixed

# FIX 5 — nominative «أبو» in القائمتان notes (batch 398 convention).
ABA_FIX = {6991: [("أبا برزة", "أبو برزة")], 6993: [("وأبا هريرة", "وأبو هريرة")]}

trimmed, full = [], []
death_fixes = []
for rec0 in records:
    rec = copy.deepcopy(rec0)
    n = rec["n"]
    entry, tk, iw, sh, off = MAP[n]
    assert rec["gauge"] == 0, (n, "gauge")
    assert len(rec["shuyukh"]) <= 6 and len(rec["talamid"]) <= 6, (n, "box > 6")
    assert len(rec["alerts"]) <= 6, (n, "alerts > 6")
    if len(rec["alerts"]) == 6:
        assert rec["alerts"][-1]["name"] == "وفيات الصناديق", (n, "6th alert must be generic")
    # FIX 3 — 6990 hi: 1 -> 2 (narrator at chain index 2).
    if n == 6990:
        assert rec["hi"] == 1 and rec["chain"][2] == rec["name"], (n, "6990 hi premise")
        rec["hi"] = 2
    assert rec["chain"][rec["hi"]] == rec["name"], (n, "chain centre")
    # FIX 2 — unify HISTORY_432 to Part A's canonical wording.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    note = note[:s] + HISTORY_432 + " و" + note[e:]
    # FIX 1 — Shamela 469 -> 468 in the 6992/6993 numbering notes
    # (head phrase + tail phrase only; the break phrase «والكسر 469» untouched).
    if n in (6992, 6993):
        assert note.count("وصفحة الشاملة 469") == 1, (n, "head shamela phrase")
        assert note.count("من الشاملة 469") == 1, (n, "tail shamela phrase")
        note = note.replace("وصفحة الشاملة 469", "وصفحة الشاملة 468")
        note = note.replace("من الشاملة 469", "من الشاملة 468")
        assert "والكسر 469 صفحة إسلام ويب 7093" in note, (n, "break 469 phrase damaged")
    num["note"] = note
    # numbering alert: first, contains all five numbers + يساوي/تساوي, no '=' or '#'
    assert tk is not None, (n, "432 has no TK-less record")
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert "ثم المدخل 6824 معن بن يزيد أو أبو يزيد" in note, (n, "no 6824 history sentence")
    assert "ثم المدخلان 6830 و6831 يشتركان في رقم الترجمة 6123 بصيغتي باء وجيم" in note, (n, "no 6830/6831 history sentence")
    assert "ثم صفحتا إسلام ويب 7378 و7379 ترجمتا التمييز باء وجيم" in note, (n, "no 7378/7379 history sentence")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 42, (n, note.count("الكسر"))
    # FIX 5 — «أبا» -> «أبو» in the القائمتان note.
    for a in rec["alerts"]:
        if a["name"] == "القائمتان" and n in ABA_FIX:
            for old, new in ABA_FIX[n]:
                assert a["note"].count(old) >= 1, (n, "أبا phrase missing", old)
                a["note"] = a["note"].replace(old, new)
    # chain head in shuyukh (or the Prophet), next link in talamid —
    # except 6990, whose chain lies outside the boxes by design (FIX 3).
    _sh = [x["name"] for x in rec["shuyukh"]]
    _ta = [x["name"] for x in rec["talamid"]]
    if n != 6990:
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

# HISTORY_432 identical in all 16 after FIX 2 (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_432 differs across records: {len(spans)} variants"
print("HISTORY_432 identical in all 16 (canonical Part A wording)")
print("box-death fixes applied (FIX 4):", death_fixes)

out = os.path.join(ROOT, "data", "batch432.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch432_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE432 OK")
