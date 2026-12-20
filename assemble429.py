#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble429.py — assembles data/batch429.json + data/full_lists_archive/batch429_full.json
from the four part drafts (A: 6934-6937, B: 6938-6941, C: 6942-6945, D: 6946-6949).

Composition (tmp/429/survey429.md, coordinator-verified by direct reads):
entries 6753-6773 = 16 new (6934-6949) + 5 covered (6758 معاوية بن أبي
سفيان <-289, batch19 record 289 + audit19 (NO explicit «التقريب 6758»
line — identity from the record itself: name + full lineage + death 60);
6761 معاوية بن سلام <-1047, batch65 record 1047 + audit65 line 53
«التقريب 6761»; 6762 معاوية بن صالح بن حدير <-981, batch61 record 981 +
audit61 line 35 «التقريب 6762»; 6768 معاوية بن عمرو بن المهلب <-1292,
batch80 record 1292 + audit80 line 67 «التقريب 6768»; 6769 معاوية بن
قرة <-720, batch45 record 720 + audit45 line 25 «التقريب 6769») + 0
deferred by name in range + 3 breaks in range (#491 IW 7313 إحالة معاوية
بن عمرو أبو المهلب الجرمي إلى الكنى; #492 IW 7314 إحالة معاوية بن عمرو
أبو نوفل بن أبي عقرب إلى الكنى; #493 IW 7315 إحالة معاوية بن غلاب ->
6767 <-6945) + 2 breaks in the boundary range (#494 IW 7321 وهم معاوية
بن يزيد التجيبي -> 6757 <-6938; #495 IW 7331/TK 6079 معبد الجهني —
numbered TK tarjama with no Taqrib entry, the displaced body of 6777).
The 428 boundary estimate missed that 6761/6762/6769 are also covered,
so the 16th new is 6773 معاوية بن يحيى الطرابلسي <-6949, not 6769.
Offsets from live heads: TK = entry-704 for 6753-6775, then -706 from
6778 (entries 6776+6777 have no numbered TK tarjama in sequence), then
-705 from 6785 (TK 6079 has no entry); IW = TK+1248, then +1251 from
TK 6065 (#491/#492/#493), then +1252 from TK 6070 (#494). Shamela 463
(6753-6758), 464 (6759-6772), 465 (6773-6787).

FIXES APPLIED AT ASSEMBLY (ASSEMBLE_NOTES.md, coordinator-verified
against the governing records — the record is authoritative over the
box-majority):
1. 6946 talamid سليمان بن بلال: «ت 172 هـ» -> «ت 177 هـ» in D draft.json
   AND full_lists.json (record 1059, batch66: «ت 177 هـ»).
2. 6941 shuyukh أبو الجواب الأحوص بن جواب: «ت 212 هـ» -> «ت 211 هـ» in B
   full_lists.json only (record 1856, batch115: 211 هـ).
3. 6941 shuyukh أبو غسان مالك بن إسماعيل النهدي: «ت 217 هـ» -> «ت 219 هـ»
   in B full_lists.json only (record 215, batch14: 219 هـ).
4. 6943 shuyukh قيس بن سعد المكي: «ت 119 هـ» -> «ت 117 هـ» in C
   full_lists.json only (record 253, batch16: 117 هـ).
5. 6943 shuyukh عبد الملك بن يعلى الليثي: «غير مذكورة» -> «مات بعد
   المائة» in C full_lists.json only (record 4994, batch307:
   «مات بعد المائة»).
   Kept as-is: أبو إسحاق الشيباني «ت في حدود الأربعين ومائة» (record
   887); محمد بن سليمان لوين «ت 245 أو 246 هـ» (record 1482); محمد بن
   موسى الحرشي «غير مذكورة» (record 6618); أحمد بن إبراهيم الموصلي
   «غير مذكورة» (no record). The «وفيات الصناديق» alerts are generic
   boilerplate with no year, so no alert needed editing (verified: none
   of the five death values appears as a standalone number in any alert
   note of the batch).
   Correction to part C's report: boxes are 17 shuyukh + 24 talamid =
   41 (not «20 و24»); batch totals: full 289 <- boxes 143 <- dropped
   146; alerts 75.

NUMBERING UNIFICATION (assembler, batch 429): the four parts each used
a slightly different numbering.py — root tmp/429/numbering.py (part A)
is adopted as canonical (its HISTORY_428 and fractures 456-490 are
verbatim from tmp/428/numbering.py, verified equal; its self-test
passes: 16 notes, 40 fractures each, arwords 3-380 round-trip clean).
Numbering notes in parts B/C/D were regenerated from the canonical
file, and tmp/429/C/numbering.py + tmp/429/D/numbering.py were
overwritten byte-identical with it. Differences this removes: (a) the
HISTORY_429 third-clause wording in B/C/D; (b) C's fuller fracture
texts for #489/#490/#495 («برقم ترجمة 6033», «مع تعارض نص التقريب...»,
«برقم ترجمة 6079») — dropped in favour of the verbatim 428 book
wording; (c) D's #488 «معاذ بن رفاعة» — WRONG name, corrected to
«معاذ بن عفراء» (the referrer; the target is «معاذ بن الحارث بن
رفاعة»); (d) D's HISTORY_428 missing space «6719ثم» (inherited from
tmp/428/D/numbering.py, not the shared 428 file); (e) C's trailing
SPECIALS clause for 6945 («وهو هدف إحالة معاوية بن غلاب...») — dropped;
the fact is preserved in the #493 fracture clause itself, which states
in every note that 6945 is the target, and in 6945's dedicated alert
«الخلاف في النسب وغلاب اسم امرأة». Part B's inline helper inside
build_draft.py remains divergent but is superseded (draft.json is
authoritative).

Coordinator notes (for the audit, NOT assembly blockers — verify429 will check):
- 6934: 1+3; jarh ملفوظ («قال المزي له صحبة» — body head IW 7297
  states it verbatim, precedent 6931); hadith بلا نص; no death; alert
  «وقيل عمر بن الحكم وهو وهم».
- 6935: 1+1; jarh غير مذكور; hadith بلا نص; no death; confusion with
  Hakim ibn Mu'awiya alert.
- 6936: 1+3; jarh ملفوظ per coordinator decision («قال المزي: عِداده
  فيمن نزل البصرة من الصحابة» — head wording proving companionship,
  precedent «له صحبة»); hadith بلا نص; death partial «مات بخراسان»
  (no year); grandfather of Bahz ibn Hakim.
- 6937: 1+4; jarh ملفوظ (Ibn Ma'in «ثقة», Abu Hatim, Ibn Hibban);
  hadith بنصه MAWQUF on Ibn Mas'ud (coordinator decision, explicit
  alert «الحديث موقوف»); death 98.
- 6938: 4+9 -> 6+6; jarh مصوغ (Ibn Hibban alone); hadith بنصه; no
  death; Ibn Maja named him Mu'awiya ibn Yazid (wahm #494); talmid
  Abu Muti' (6949).
- 6939: 15+10 -> 6+6; jarh ملفوظ متعارض; hadith بلا نص; no death.
- 6940: 2+5; jarh مصوغ (Ibn Hibban alone); hadith بنصه (two hadiths);
  no death; «لم يصب من زعم أن له صحبة».
- 6941: 32+15 -> 6+6; jarh ملفوظ (al-Nasa'i «لا بأس به»); hadith بلا
  نص; death 263 (Taqrib) vs 262 (Ibn Zabr); grandfather minister of
  al-Mahdi.
- 6942: 5+11 -> 6+6; jarh ملفوظ; hadith بنصه; no death; father's
  debt story (a thousand thousand).
- 6943: 16+23 -> 6+6; jarh ملفوظ متعارض; hadith بلا نص (al-Bukhari's
  statement about judges' books is not a marfu' hadith); death 180;
  laqab «الضال».
- 6944: 3+13 -> 6+6; jarh ملفوظ متعارض; hadith بنصه; no death;
  Ja'far on the Qur'an.
- 6945: 3+6; jarh ملفوظ; hadith بنصه (Ashura, two narrations); no
  death; target of break #493; nisba dispute (ibn Ghalab / ibn
  Khalid ibn Ghalab).
- 6946: 5+10 -> 6+6; jarh ملفوظ; hadith بلا نص; no death; his name
  'Abd al-Rahman ibn Yasar.
- 6947: 16+19 -> 6+6; jarh ملفوظ متعارض; hadith بلا نص; death 204
  (Taqrib) vs 204/205 (Ibn Hibban).
- 6948: 5+15 -> 6+6; jarh ملفوظ (long list); hadith بلا نص; no death;
  confusion with al-Tarabulsī (6773).
- 6949: 17+15 -> 6+6; jarh ملفوظ متعارض; hadith بلا نص; no death;
  distinction from al-Sadafi (6772).
- ALERTS: no narrator has 6 alerts (max 5), so the 381/382 ordering
  convention is vacuous here. The assemble assert is <= 6.
- Numbering notes carry 40 breaks (#456-#495); arwords extended to 380
  in tmp/429/numbering.py (the audit_checks429.py arnum() must be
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
    with open(os.path.join(ROOT, "tmp", "429", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "429", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(6934, 6950)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(6934, 6950)}, set(full_lists)

# keyed by n: (entry, TK, IW, Shamela, IW-offset); TK None for no record (none in 429)
MAP = {
    6934: (6753, 6049, 7297, 463, 1248), 6935: (6754, 6050, 7298, 463, 1248),
    6936: (6755, 6051, 7299, 463, 1248), 6937: (6756, 6052, 7300, 463, 1248),
    6938: (6757, 6053, 7301, 463, 1248), 6939: (6759, 6055, 7303, 464, 1248),
    6940: (6760, 6056, 7304, 464, 1248), 6941: (6763, 6059, 7307, 464, 1248),
    6942: (6764, 6060, 7308, 464, 1248), 6943: (6765, 6061, 7309, 464, 1248),
    6944: (6766, 6062, 7310, 464, 1248), 6945: (6767, 6063, 7311, 464, 1248),
    6946: (6770, 6066, 7317, 464, 1251), 6947: (6771, 6067, 7318, 464, 1251),
    6948: (6772, 6068, 7319, 464, 1251), 6949: (6773, 6069, 7320, 465, 1251),
}
trimmed, full = [], []
for rec0 in records:
    rec = copy.deepcopy(rec0)
    n = rec["n"]
    entry, tk, iw, sh, off = MAP[n]
    assert rec["gauge"] == 0, (n, "gauge")
    assert len(rec["shuyukh"]) <= 6 and len(rec["talamid"]) <= 6, (n, "box > 6")
    assert len(rec["alerts"]) <= 6, (n, "alerts > 6")
    if len(rec["alerts"]) == 6:
        assert rec["alerts"][-1]["name"] == "وفيات الصناديق", (n, "6th alert must be generic")
    assert rec["chain"][rec["hi"]] == rec["name"], (n, "chain centre")
    # numbering alert: first, contains all five numbers + يساوي/تساوي, no '=' or '#'
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    assert tk is not None, (n, "429 has no TK-less record")
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 40, (n, note.count("الكسر"))
    # chain head in shuyukh (or the Prophet), next link in talamid
    _sh = [x["name"] for x in rec["shuyukh"]]
    _ta = [x["name"] for x in rec["talamid"]]
    if rec["hi"] > 0:
        prev = rec["chain"][rec["hi"] - 1]
        assert prev in _sh or (prev == "رسول الله" and "النبي محمد" in _sh), (n, "chain head not in shuyukh")
    if rec["hi"] < len(rec["chain"]) - 1:
        assert rec["chain"][rec["hi"] + 1] in _ta, (n, "chain next not in talamid")
    for s in rec["shuyukh"] + rec["talamid"]:
        assert s["status"] in ("thabit", "mukhtalaf", "mursal"), (n, s)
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

out = os.path.join(ROOT, "data", "batch429.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch429_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE429 OK")
