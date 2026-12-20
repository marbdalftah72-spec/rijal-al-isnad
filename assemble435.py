#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble435.py — assembles data/batch435.json + data/full_lists_archive/batch435_full.json
from the four part drafts (A: 7030-7033, B: 7034-7037, C: 7038-7041, D: 7042-7045).

Composition (tmp/435/survey435.md, verified independently by the survey
coordinator with direct reads + the assembly coordinator's own direct
reads of the coverage citations): entries 6884-6902 = 16 new (7030-7045)
+ 3 covered (6890 المنذر بن مالك بن قطعة <-662, batch41 record 662 +
audit41 line 73 «التقريب: رقم 6890»; 6898 منصور بن زاذان <-814, batch50
record 814 + audit50 line 91 «التقريب 6898»; 6901 منصور بن سلمة بن عبد
العزيز الخزاعي <-1269, batch79 record 1269 + audit79 line 54 «التقريب
6901» — CORRECTING the 434 survey's prediction that 6901 was new) + 0
deferred by name + 1 new break (#501 IW 7454 referral of منصور بن صفية,
target منصور بن عبد الرحمن الحجبي, entry 6904, TK 6197/IW 7456).
Offsets from live heads: TK = entry-707 throughout; IW = TK+1258 until
TK 6195 (IW 7453), +1259 from TK 6196 (break #501); Shamela 472
(6884-6900), 473 (6901-6918).

Numbering: HISTORY identical across all 16 notes after FIX 2 below;
fracture bodies identical after normalising per-narrator distance phrases.
Part A numbering.py carries MAP for all 16; HISTORY_435 = HISTORY_434 +
the 7454/منصور بن صفية clause (survey technical note). 46 fractures
(#456-#501); arwords covers 3-501 (Part A extended with a «خمسمئة»
branch; the audit_checks435.py arnum() must carry the same forms).

FIX 2 (assembler, before assembly): HISTORY_435 is NOT identical across
the four parts as drafted — the inherited 6824/6830-6831/7378-7379/7402
clauses differ in wording (same class as 433/434 FIX 2), and the new
#501 history clause differs (A has «في ترجمة منصور بن عبد الرحمن
الحجبي», B/C/D omit it):
  6824 sentence: A «صفحة إسلام ويب 7372 رأسها الترجمة 6118 وهي المدخل
  6823» / B,C «إذ صفحة إسلام ويب 7372 رأسها 6118 وهو المدخل 6823» /
  D «صفحة إسلام ويب 7372 رأسها 6118 وهي المدخل 6823» (both «الترجمة»
  dropped);
  6830/6831 sentence: A/B/C «بصيغتي باء وجيم» / D «بصيغة ب للمدخل 6830
  وبصيغة ج للمدخل 6831»;
  7378/7379 sentence: A/B/C «ترجمتا التمييز باء وجيم» / D «ترجمتا
  التمييزين»;
  7402 sentence: A/B/C «... زائد 1256 من الترجمة 6123 جيم ثم جسم ...» /
  D «... زائد 1256 من الترجمة 6123 وهي ترجمة التمييز ج ثم جسم ...»;
  #501 history clause: A «جسم إسلام ويب 7454 إحالة منصور بن صفية في
  ترجمة منصور بن عبد الرحمن الحجبي بلا رقم ترجمة» / B,C,D «جسم إسلام
  ويب 7454 إحالة منصور بن صفية بلا رقم ترجمة».
All 16 notes are unified to Part A's canonical wording (tmp/435/A/
numbering.py HISTORY_435 — the fullest); the facts are identical in all
wordings. Asserted identical after assembly.
FIX 2b (assembler): the #501 FRACTURE clause (target description) also
differs across parts: A «... وهو المدخل 6904 جديد متوقع في الدفعة 436
مكتوب بالراوي 7047 في الجزء أ» / B «... وهو المدخل 6904» (no 436
sentence) / C «... وهو المدخل 6904 جديد في الدفعة 436 مكتوب بالراوي
7047» (no part letter, «جديد» not «جديد متوقع») / D's drafts «... جديد
في الدفعة 436 مكتوب بالراوي 7047 في الجزء أ» (D's numbering.py carries
the canonical wording but its drafts were built with «جديد» — the
assembler unifies from the notes, not the numbering files). Unified to
A's canonical wording per part (B's, C's and D's variants replaced; A
already canonical). The 436 number/part is provisional from the 435
survey (to be confirmed by the 436 survey).

FIX 4 (assembler, before assembly): box deaths by the governing record,
each verified by direct read of the governing record in its main batch
file (not by the parts' majority):
  - أبو نعيم الفضل بن دكين: record 80 (batch5) says «218 هـ» — the
    7041 box/full said 219 (majority 151 vs 218); corrected to «ت 218 هـ».
    (7031 already has 218, correct.)
Other disputed deaths needed no fix (all already the governing record's
value, verified by direct read): أبو أسيد الساعدي ت 30 هـ (record 386,
batch24; majority said 60); عبد الله بن بريدة «مات سنة 105 هـ وقيل 115
هـ» (record 693, batch43; majority said 115); أبو إسحاق السبيعي ت 129 هـ
(record 75, batch5; majority said 127); بكير بن عبد الله بن الأشج ت 120
هـ (record 242, batch16; majority said 122); محمد بن عبد الرحمن بن أبي
ذئب ت 159 هـ (record 110, batch7; majority said 158); أبان بن عثمان
«مات سنة 105 هـ وقيل 102 هـ» (record 608, batch38); عبد الرحمن بن حسان
بن ثابت «مات سنة 104 هـ» (record 699, batch43); عامر الشعبي ت 104 هـ
(record 29, batch2; majority said 103); عمرو بن ميمون «ت 74 هـ وقيل 75
وقيل 76» (record 560, batch35); دحية الكلبي «في خلافة معاوية» (record
467, batch29); أسيد بن زيد الجمال «ت قبل 220 هـ» (record 2034,
batch127); الربيع بن خثيم «ت 61 هـ وقيل 63» (records 586 batch36 and
3173 batch194 — same man twice in delivered batches, not touched).

FIX 5 (assembler, before assembly): #501 fracture brackets in Part A's
notes — Part A's numbering.py FRACTURES carries (6902, 6904): the second
number is the TARGET entry, but the convention (cf. #500's «6877
و6878») is (entry before break, entry after break); the break body IW
7454 sits between TK 6195/entry 6902 and TK 6196/entry 6903, so the
brackets are (6902, 6903) as in parts B/C/D. Found by the assembly
coordinator's cross-note fracture-bracket check (46 fractures, exactly 1
mismatch); corrected in all 4 Part-A notes here and asserted in all 16.

Coordinator notes (for the audit, NOT assembly blockers — verify435 will check):
- 7030: 1+2; jarh غير مذكور; hadith بلا نص; no death; صحابي.
- 7031: 7+13 -> 6+6; jarh ملفوظ; hadith بنصه (حديث سيد الاستغفار
  كاملًا، مع تنبيه «حديث أخيه الوليد» لقول المزي «لم أقف على رواية أحد
  منهم له»); no death.
- 7032: 1+5; jarh ملفوظ; hadith بلا نص; no death; تنبيه «أبو حيان
  التيمي» (طرق «وقيل» الأربع في سماعه).
- 7033: 1+2; jarh غير مذكور; hadith بلا نص; no death; صحابي؛ صندوق
  الشيخ «النبي محمد» على سابقة 1860/1881 (لا قائمة «روى عن» في الجسم).
- 7034: 7+16 -> 6+6; jarh ملفوظ; hadith بلا نص; death 181; أبان بن
  عثمان مرسل في الصندوق.
- 7035: 4+7 -> 4+6; jarh غير مذكور; hadith بلا نص; no death.
- 7036: 1+1; jarh غير مذكور; hadith بلا نص; no death; تنبيه «حجازي أم
  مدني» (الجسم «حجازي»، التقريب «المدني» — المدينة من التقريب).
- 7037: 2+2; jarh غير مذكور; hadith بلا نص; no death.
- 7038: 7+27 -> 6+6; jarh غير مذكور; hadith بلا نص; no death.
- 7039: 5+10 -> 5+6; jarh غير مذكور; hadith بلا نص; no death; الاسم
  «المنذر بن يعلى» بلا أقواس والطبقة «الثامنة» وحدها (الأقواس في full
  حرفيًا من التقريب: [يعلي] مرتان).
- 7040: 1+1; jarh غير مذكور; hadith بصيغة «حديثه...»; no death.
- 7041: 26+26 -> 6+6; jarh ملفوظ; hadith بصيغة «حديثه...» مع تنبيه
  تفرد منصور بحديث الركعتين; no death; الطبقة «الثامنة» وحدها
  ([الثالثة] في full حرفيًا من التقريب).
- 7042: 7+8 -> 6+6; jarh ملفوظ; hadith بنصه (حديثا الجسم: الدباء
  والحنتم، ولعن الأربع); no death.
- 7043: 7+7 -> 6+6; jarh ملفوظ; hadith بنصه («من صلى صلاتنا...»);
  no death; عباد بن كثير مسقط من الصندوق مقيدًا «وهو من أقرانه»
  (سابقة 7029) مع تنبيه تحفظ.
- 7044: 1+5 -> 1+1; jarh ملفوظ; hadith بنصه (حديث إفطار دحية في
  السفر); no death; القائمة الثانية «روى عنه» (الليث بن سعد، خالد بن
  حميد، ضمام بن إسماعيل، عبد الله بن وهب) في القائمة الكاملة قبل القطع
  ومسقطة من الصندوق مع تنبيه تحفظ مخصص (إسناد حديث الترجمة يجعل
  الليث يروي عن يزيد بن أبي حبيب عن أبي الخير عن منصور لا عنه مباشرة)
  — القرار قابل للعكس عند المنسق إن أثبت المطبوع خلافه.
- 7045: 3+1; jarh مصوغ (ابن حبان وحده); hadith بصيغة الكتاب; no death;
  تنبيه تمييز عن الخزاعي البغدادي 6901 <-1269; رأس الجسم الحي (سي)
  بينما التقريب «س» — الـ full يتبع التقريب.
- ALERTS: 7044 and 7045 have 6 alerts; the 6th is the generic «وفيات
  الصناديق» boilerplate, which the render [:5] cap hides — all
  load-bearing alerts sit within the first 5 (381/382 convention). Max 6
  elsewhere.
- Numbering notes carry 46 breaks (#456-#501); arwords extended to 501
  in tmp/435/numbering.py (the audit_checks435.py arnum() must be
  extended the same way or the distance-phrase check fails).
- الربيع بن خثيم/خيثم (7039): الجسم الحي يكتب «خيثم» وسجلا الكتاب 586
  و3173 يكتبان «خثيم» — أُبقيت صيغة الجسم في الصندوق والقائمة الكاملة
  (قوائم الشيوخ من الجسم حرفيًا) والوفاة مطابقة للسجلين؛ يُوثق التباين
  في السجل لا يُعدَّل.
"""
import copy
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

def load(p):
    with open(os.path.join(ROOT, "tmp", "435", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "435", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7030, 7046)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7030, 7046)}, set(full_lists)

# Canonical HISTORY_435 (Part A wording) — FIX 2.
sys.path.insert(0, os.path.join(ROOT, "tmp", "435", "A"))
import numbering as numA
HISTORY_435 = numA.HISTORY_435
assert HISTORY_435.startswith("وكان في أول الدفعة 417"), "HISTORY_435 head"
assert "ثم المدخل 6824 معن بن يزيد أو أبو يزيد" in HISTORY_435
assert "ثم المدخلان 6830 و6831 يشتركان في رقم الترجمة 6123 بصيغتي باء وجيم" in HISTORY_435
assert "ثم صفحتا إسلام ويب 7378 و7379 ترجمتا التمييز باء وجيم" in HISTORY_435
assert "ثم جسم إسلام ويب 7402 إحالة المغيرة أبو الوليد" in HISTORY_435
assert "ثم الترجمة 6146 المغيرة الأزدي بلا مدخل تقريب" in HISTORY_435
assert "ثم جسم إسلام ويب 7428 إحالة ملحان في ترجمة عبد الملك بن قتادة بن ملحان بلا رقم ترجمة" in HISTORY_435
assert "ثم جسم إسلام ويب 7454 إحالة منصور بن صفية في ترجمة منصور بن عبد الرحمن الحجبي بلا رقم ترجمة" in HISTORY_435

# FIX 2b — canonical #501 fracture clause (Part A wording).
F501_CANON = "إحالة منصور بن صفية هدفه منصور بن عبد الرحمن الحجبي وهو المدخل 6904 جديد متوقع في الدفعة 436 مكتوب بالراوي 7047 في الجزء أ"
F501_B = "إحالة منصور بن صفية هدفه منصور بن عبد الرحمن الحجبي وهو المدخل 6904"
F501_C = "إحالة منصور بن صفية هدفه منصور بن عبد الرحمن الحجبي وهو المدخل 6904 جديد في الدفعة 436 مكتوب بالراوي 7047"
# D's numbering.py FRACTURES carries the canonical wording, but D's DRAFTS
# were built with «جديد في الدفعة» (no «متوقع») — unify from the notes.
F501_D = "إحالة منصور بن صفية هدفه منصور بن عبد الرحمن الحجبي وهو المدخل 6904 جديد في الدفعة 436 مكتوب بالراوي 7047 في الجزء أ"

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7030: (6884, 6177, 7435, 472, 707, 1258), 7031: (6885, 6178, 7436, 472, 707, 1258),
    7032: (6886, 6179, 7437, 472, 707, 1258), 7033: (6887, 6180, 7438, 472, 707, 1258),
    7034: (6888, 6181, 7439, 472, 707, 1258), 7035: (6889, 6182, 7440, 472, 707, 1258),
    7036: (6891, 6184, 7442, 472, 707, 1258), 7037: (6892, 6185, 7443, 472, 707, 1258),
    7038: (6893, 6186, 7444, 472, 707, 1258), 7039: (6894, 6187, 7445, 472, 707, 1258),
    7040: (6895, 6188, 7446, 472, 707, 1258), 7041: (6896, 6189, 7447, 472, 707, 1258),
    7042: (6897, 6190, 7448, 472, 707, 1258), 7043: (6899, 6192, 7450, 472, 707, 1258),
    7044: (6900, 6193, 7451, 472, 707, 1258), 7045: (6902, 6195, 7453, 473, 707, 1258),
}

# FIX 4 — box deaths by the governing record (verified by direct read):
#   record 80 (batch5) أبو نعيم الفضل بن دكين: 218.
DEATH_FIX = {
    ("أبو نعيم الفضل بن دكين", "ت 219 هـ"): "ت 218 هـ",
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
f501_fixes = []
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
    # FIX 2 — unify HISTORY_435 to Part A's canonical wording.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    note = note[:s] + HISTORY_435 + " و" + note[e:]
    # FIX 2b — unify the #501 fracture clause to Part A's canonical wording.
    p = part_of[n]
    if p == "B":
        assert F501_B in note and F501_CANON not in note, (n, "B #501 variant not found")
        note = note.replace(F501_B, F501_CANON)
    elif p == "C":
        assert F501_C in note and F501_CANON not in note, (n, "C #501 variant not found")
        note = note.replace(F501_C, F501_CANON)
    elif p == "D":
        assert F501_D in note and F501_CANON not in note, (n, "D #501 variant not found")
        note = note.replace(F501_D, F501_CANON)
    else:
        assert F501_CANON in note, (n, "canonical #501 clause missing")
    # FIX 5 — #501 fracture brackets in Part A's notes (assembler, before
    # assembly): Part A's numbering.py FRACTURES carries (6902, 6904) for
    # #501 — the second number is the TARGET entry, but the convention
    # (cf. #500's «6877 و6878») is (entry before break, entry after
    # break); the break body IW 7454 sits between TK 6195/entry 6902 and
    # TK 6196/entry 6903, so the brackets are (6902, 6903) as in parts
    # B/C/D. Corrected here; verified against the live IW heads
    # (7453=TK 6195, 7455=TK 6196).
    if "بين المدخلين 6902 و6904" in note:
        note = note.replace("بين المدخلين 6902 و6904", "بين المدخلين 6902 و6903")
        f501_fixes.append(n)
    num["note"] = note
    # numbering alert: first, contains all five numbers + يساوي/تساوي, no '=' or '#'
    assert tk is not None, (n, "435 has no TK-less record")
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
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 46, (n, note.count("الكسر"))
    assert "بين المدخلين 6902 و6903" in note, (n, "no #501 (6902, 6903) brackets")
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
    # 4297 (mukhtalaf). In 435: 7043 drops عباد بن كثير (thabit, peer
    # «وهو من أقرانه», dedicated تحفظ alert); 7044 drops the second
    # «روى عنه» list (الليث بن سعد، خالد بن حميد، ضمام بن إسماعيل، عبد
    # الله بن وهب) with a dedicated تحفظ alert on the isnad.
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

# HISTORY_435 identical in all 16 after FIX 2 (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_435 differs across records: {len(spans)} variants"
print("HISTORY_435 identical in all 16 (canonical Part A wording)")
print("box-death fixes applied (FIX 4):", death_fixes)
print("#501 bracket fixes applied (FIX 5):", f501_fixes)

out = os.path.join(ROOT, "data", "batch435.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch435_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE435 OK")
