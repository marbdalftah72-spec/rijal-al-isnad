#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble434.py — assembles data/batch434.json + data/full_lists_archive/batch434_full.json
from the four part drafts (A: 7014-7017, B: 7018-7021, C: 7022-7025, D: 7026-7029).

Composition (tmp/434/survey434.md, verified independently by the survey
coordinator with direct reads + the assembly coordinator's own direct
reads of the coverage citations): entries 6860-6883 = 16 new (7014-7029)
+ 8 covered (6862 المفضل بن مهلهل السعدي <-1049, batch65 record 1049 +
audit65 line 67; 6867 مقاتل بن حيان النبطي <-925, batch57 record 925 +
audit57 line 74; 6869 المقداد بن عمرو <-297, batch19 record 297, تحفظ:
audit19 never says «التقريب 6869», grep = 0, identity from the record
itself; 6871 المقدام بن معدي كرب <-494, batch31 record 494 + audit31
lines 34/36; 6875 مكحول الشامي <-129, batch9 record 129, تحفظ: audit9
line 9 names 129 without the entry number; 6876 مكحول الأزدي <-722,
batch45 record 722 + audit45 line 39; 6877 مكي بن إبراهيم <-1267,
batch79 record 1267 + audit79 line 40; 6879 ممطور الأسود الحبشي <-611,
batch38 record 611 + audit38 lines 101/103) + 0 deferred by name + 1
new break (#500 IW 7428 referral of ملحان in the tarjama of عبد الملك
بن قتادة بن ملحان, no TK number; its target lies in that tarjama, to be
decided when that place is reached). Offsets from live heads: TK =
entry-707 throughout; IW = TK+1257 until 7427, +1258 from 7429 (break
#500); Shamela 470 (6860-6867), 471 (6868-6883), 472 (6884+).

Numbering: HISTORY identical across all 16 notes after FIX 2 below;
fracture bodies identical after normalising per-narrator distance phrases.
Part A numbering.py carries MAP for all 16; HISTORY_434 = HISTORY_433 +
the 7428/ملحان clause (survey technical note). 45 fractures (#456-#500);
arwords covers 3-500 (Part A extended with a «خمسمئة» branch; Part B
to 499; the audit_checks434.py arnum() must carry the same forms).

FIX 2 (assembler, before assembly): HISTORY_434 is NOT identical across
the four parts as drafted — the inherited 6824/6830-6831 clauses differ
in wording (same class as 433 FIX 2):
  6824 sentence: A «صفحة إسلام ويب 7372 رأسها الترجمة 6118 وهي المدخل
  6823» / B,C «إذ صفحة إسلام ويب 7372 رأسها 6118 وهو المدخل 6823» /
  D «صفحة إسلام ويب 7372 رأسها 6118 وهي المدخل 6823» (both «الترجمة»
  dropped);
  6830/6831 sentence: A/B/C «بصيغتي باء وجيم» / D «بصيغة ب للمدخل 6830
  وبصيغة ج للمدخل 6831».
All 16 notes are unified to Part A's canonical wording (tmp/434/A/
numbering.py HISTORY_434 — the fullest); the facts are identical in all
wordings. Asserted identical after assembly.

FIX 4 (assembler, before assembly): box deaths by the governing record,
each verified by direct read of the governing record in its main batch
file (not by the parts' majority):
  - عبد الله بن الحارث بن نوفل: record 428 (batch27) says «79 هـ» — the
    7023 box/full said 84 (majority 9 vs 8); corrected to «ت 79 هـ».
  - الحكم بن عتيبة: record 135 (batch9) says «115 هـ» — the 7023
    box/full said 113 (majority 66 vs 35); corrected to «ت 115 هـ».
Same class as 432/433 FIX 4. (Other disputed deaths needed no fix:
عدي بن أرطاة ت 102 هـ = governing record 695; شريح بن هانئ «قتل
بسجستان سنة 68 هـ» = governing record 546; محمد بن إسحاق بن يسار ت
151 هـ, مطرف بن طريف ت 141 هـ, عبد العزيز بن عمر بن عبد العزيز ت 150 هـ,
عبد العزيز بن الخطاب ت 224 هـ, أبو نعيم الفضل بن دكين ت 218 هـ — all
already the governing record's value; يوسف بن يعقوب القاضي, عبد الحميد
بن عبد الرحمن بن زيد بن الخطاب, علي بن بذيمة, موسى بن إسحاق بن موسى
الأنصاري: «غير مذكورة» — ties/majority for غير مذكورة.)

Coordinator notes (for the audit, NOT assembly blockers — verify434 will check):
- 7014: 1+1; jarh غير مذكور; hadith بلا نص; no death; «تمييز»;
  «شيخ آخر» at the tail of body 7414 is 7018.
- 7015: 1+3; jarh مصوغ (Ibn Hibban alone); hadith بلا نص; death قتل
  سنة اثنتين ومائة; «قتل مع أخيه» NOT written (body: Yazid killed
  first, al-Mufaddal fled then killed at قندابيل).
- 7016: 6+9 -> 6+6; jarh ملفوظ; hadith بلا نص; no death; «أبو حفص»
  shaykh named by kunya only, documented in its own alert.
- 7017: 4+13 -> 4+6; jarh ملفوظ; hadith بنصه (حديث المخضوب complete);
  death 178.
- 7018: 2+2; jarh غير مذكور; hadith بلا نص; no death; تمييز stub
  (body 255 chars).
- 7019: 2+1; jarh مصوغ (Ibn Hibban); hadith بنصه; no death.
- 7020: 16+28 -> 6+6; jarh ملفوظ (18 verdicts); hadith بلا نص; death
  150; مجاهد بن جبر mursal in the box, الضحاك بن مزاحم mursal in the
  full list only; rank follows live Taqrib 6868 «كذبوه وهجروه ورمى
  بالتجسيم».
- 7021: 2+9 -> 2+6; jarh ملفوظ; hadith بلا نص; no death.
- 7022: 1+15 -> 1+6; jarh مصوغ (Ibn Hibban alone, «وقال يغرب،
  ويخالف» literal per precedent 1868/6693); hadith بلا نص; no death;
  the الذارع merge verified from live body IW 7422 («وهو أحمد بن محمد
  بن صالح بن شعبة، ويقال: إنهما واحد») — 15 talamid, not 16.
- 7023: 8+14 -> 6+6; jarh ملفوظ; hadith بلا نص; death 101; الحكم بن
  عتيبة heard only 4 hadiths from مقسم, the rest from a book — chain
  end kept in the box (rule 396) with its own alert.
- 7024: 2+1; jarh غير مذكور; hadith بلا نص; no death; rank مقبول.
- 7025: 1+2; jarh غير مذكور; hadith بلا نص; no death; rank مستور.
- 7026: 2+3; jarh ملفوظ; hadith بنصه; no death; chain runs through
  «أمه» (روى عن أمه عن ميمونة), on the 7013 «أبوه» precedent, special
  alert.
- 7027: 1+2; jarh غير مذكور; hadith بلا نص; no death.
- 7028: 30+22 -> 6+6; jarh ملفوظ (مصوغ — Ibn Hibban in the الثقات);
  hadith بلا نص; death 231; «مسلم» expanded to «مسلم بن الحجاج» per
  the full-archive precedent (record 1983, batch 123).
- 7029: 29+26 -> 6+6; jarh ملفوظ (long, 20 verdicts); hadith بلا نص;
  death 167 أو 168; birth 103, age 64 أو 65 (3095 precedent);
  إبراهيم بن محمد بن أبي يحيى الأسلمي listed in روى عن qualified «وهو
  من أقرانه» — kept in the full list, dropped from the boxes, dedicated
  «تحفظ» alert, on the 6987 عمير بن ربيعة precedent (batch 432 part B).
- ALERTS: 7029 has 6 alerts; the 6th is the generic «وفيات الصناديق»
  boilerplate, which the render [:5] cap hides — all load-bearing
  alerts sit within the first 5 (381/382 convention). Max 6 elsewhere.
- Numbering notes carry 45 breaks (#456-#500); arwords extended to 500
  in tmp/434/numbering.py (the audit_checks434.py arnum() must be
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
    with open(os.path.join(ROOT, "tmp", "434", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "434", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7014, 7030)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7014, 7030)}, set(full_lists)

# Canonical HISTORY_434 (Part A wording) — FIX 2.
sys.path.insert(0, os.path.join(ROOT, "tmp", "434", "A"))
import numbering as numA
HISTORY_434 = numA.HISTORY_434
assert HISTORY_434.startswith("وكان في أول الدفعة 417"), "HISTORY_434 head"
assert "ثم المدخل 6824 معن بن يزيد أو أبو يزيد" in HISTORY_434
assert "ثم المدخلان 6830 و6831 يشتركان في رقم الترجمة 6123 بصيغتي باء وجيم" in HISTORY_434
assert "ثم صفحتا إسلام ويب 7378 و7379 ترجمتا التمييز باء وجيم" in HISTORY_434
assert "ثم جسم إسلام ويب 7402 إحالة المغيرة أبو الوليد" in HISTORY_434
assert "ثم الترجمة 6146 المغيرة الأزدي بلا مدخل تقريب" in HISTORY_434
assert "ثم جسم إسلام ويب 7428 إحالة ملحان في ترجمة عبد الملك بن قتادة بن ملحان بلا رقم ترجمة" in HISTORY_434

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7014: (6860, 6153, 7410, 470, 707, 1257), 7015: (6861, 6154, 7411, 470, 707, 1257),
    7016: (6863, 6156, 7413, 470, 707, 1257), 7017: (6864, 6157, 7414, 470, 707, 1257),
    7018: (6865, 6158, 7415, 470, 707, 1257), 7019: (6866, 6159, 7416, 470, 707, 1257),
    7020: (6868, 6161, 7418, 471, 707, 1257), 7021: (6870, 6163, 7420, 471, 707, 1257),
    7022: (6872, 6165, 7422, 471, 707, 1257), 7023: (6873, 6166, 7423, 471, 707, 1257),
    7024: (6874, 6167, 7424, 471, 707, 1257), 7025: (6878, 6171, 7429, 471, 707, 1258),
    7026: (6880, 6173, 7431, 471, 707, 1258), 7027: (6881, 6174, 7432, 471, 707, 1258),
    7028: (6882, 6175, 7433, 471, 707, 1258), 7029: (6883, 6176, 7434, 471, 707, 1258),
}

# FIX 4 — box deaths by the governing record (verified by direct read):
#   record 428 (batch27) عبد الله بن الحارث بن نوفل: 79; record 135
#   (batch9) الحكم بن عتيبة: 115.
DEATH_FIX = {
    ("عبد الله بن الحارث بن نوفل", "ت 84 هـ"): "ت 79 هـ",
    ("الحكم بن عتيبة", "ت 113 هـ"): "ت 115 هـ",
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
    # FIX 2 — unify HISTORY_434 to Part A's canonical wording.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    note = note[:s] + HISTORY_434 + " و" + note[e:]
    num["note"] = note
    # numbering alert: first, contains all five numbers + يساوي/تساوي, no '=' or '#'
    assert tk is not None, (n, "434 has no TK-less record")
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
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 45, (n, note.count("الكسر"))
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
    # 4297 (mukhtalaf). In 434: 7020 drops الضحاك بن مزاحم (mursal) —
    # named in its «القائمتان» note and its sama' dispute documented in
    # the dedicated «تحفظ سماعه من الضحاك ومجاهد» alert (Ibrahim
    # al-Harbi's denial + Muqatil's counter-claim + Sufyan's «أجل باب
    # المدينة»); مجاهد بن جبر المكي, likewise mursal, stays IN the box.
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

# HISTORY_434 identical in all 16 after FIX 2 (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_434 differs across records: {len(spans)} variants"
print("HISTORY_434 identical in all 16 (canonical Part A wording)")
print("box-death fixes applied (FIX 4):", death_fixes)

out = os.path.join(ROOT, "data", "batch434.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch434_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE434 OK")
