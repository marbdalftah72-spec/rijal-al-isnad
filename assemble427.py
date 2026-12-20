#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble427.py — assembles data/batch427.json + data/full_lists_archive/batch427_full.json
from the four part drafts (A: 6902-6905, B: 6906-6909, C: 6910-6913, D: 6914-6917).
Modeled on the previous batch's assembler: each record gets
shuyukh_full/talamid_full attached; batch427.json holds the trimmed records
(no _full fields); batch427_full.json holds the full records (full
shuyukh/talamid as the box fields).

Composition (tmp/427/survey427.md, coordinator-verified by direct reads):
entries 6704-6727 = 16 new (6902-6917) + 8 covered (6705 مطرف بن طريف <-844,
batch52 record 844 + audit52 line 92; 6706 مطرف بن عبد الله بن الشخير <-133,
batch9 record 133 + audit9 line 9; 6709 المطلب بن زياد <-1106, batch69
record 1106 + audit69 line 44; 6710 المطلب بن عبد الله بن حنطب <-790, batch49
record 790 + audit49 line 18; 6712 المطلب بن أبي وداعة <-371, batch23 record
371, full lineage match, audit23 has no explicit entry line — documented
reservation in survey427.md; 6722 مظفر بن مدرك <-224, batch14 record 224,
same reservation; 6725 معاذ بن جبل <-271, batch17 record 271; 6726 معاذ بن
الحارث بن رفاعة <-452, batch28 record 452 + audit28 line 22) + 0 deferred by
name + 1 break (#487 IW 7249 إحالة المطلب بن ربيعة -> عبد المطلب بن ربيعة،
المدخل 4162، مغطى <-477, batch30 record 477 + audit30 lines 17/55).
The previous batch's boundary estimate was wrong on the eight covered entries
(estimate from bodies alone, rule-403 breach, recorded in survey427.md);
the 16th new is 6727 معاذ بن الحارث الجاري <-6917, not 6711.
Coverage: 6,817 deduped records; hits adjudicated by direct read of the
prior record in its main batch file (rule 395) — see survey427.md.
Breaks #488/#489/#490 candidates (IW 7279 معاذ بن عفراء, IW 7280/TK 6033
معاذ بن العلاء, IW 7286 معاذ القرشي) are outside 427's range, for survey 428.
Offsets from live heads: TK = entry-705 for 6704-6708, then -704 from 6709
(#487: TK 6004 has no entry), then -705 from 6719 (entry 6718 has no TK
number — wahm body IW 7259 unnumbered). IW = TK+1245 for 6704-6717, then
+1246 from 6719 (IW 7259 has no TK number). Shamela 460 (6704-6711),
461 (6712-6726), 462 (6727).

Coordinator notes (for the audit, NOT assembly blockers — verify427 will check):
- 6902: 4+21 -> 4+6 (survey said 22 talamid — recount 21, part A counted
  name by name); jarh ملفوظ متعارض; hadith by subject; no death; chain
  Ubayd Allah ibn Zahr <- 6902 <- Sufyan ibn Uyayna; note: «يقال هو
  الأسدي» + his talmid al-Musham'al ibn Milhan (6885 in 425).
- 6903: 17+35 -> 6+6 (survey said 38 talamid — recount 35); jarh ملفوظ;
  death 220 (on the correct view; born 137, died 214 said); hadith by
  subject; chain Malik <- 6903 <- al-Bukhari; note: «مطرف لقب» + nephew
  of Malik + mawla of Maymuna.
- 6904: 11+12 -> 6+6; jarh ملفوظ; hadith in full (TWO hadiths: the
  shepherd piping, and «إذا استودع الله شيئا حفظه»); no death; chain
  Nafi' <- 6904 <- Khalid ibn Yazid; note: Sa'id ibn Abi Aruba «من
  أقرانه».
- 6905: 2+1; jarh مصوغ (Ibn Hibban alone); hadith by subject; no death;
  chain his father Abd Allah ibn Qays <- 6905 <- Muhammad ibn Ishaq.
- 6906: 7+8 -> 6+6; jarh ملفوظ; hadith by subject; no death; note:
  brother of Amr ibn al-Haytham; shaykh named «شبل بن عباد البصري» in
  the body vs «المكي» in record 3825 — box as in the body.
- 6907: 1+1; jarh غير مذكور; hadith in full as abbreviated in the body
  («من أفطر يوما من رمضان من غير رخصة» — quoted as it stands, NOT
  completed from outside the body); no death; note: the dispute is in
  his son Abu al-Mutaws's tarjama.
- 6908: 4+2; jarh ملفوظ (al-Bukhari «لم يثبت حديثه»); hadith by subject;
  no death; note: «وقيل: عن رجل عن ذي الزوائد وهو الصواب».
- 6909: Sahabi -> الأولى; 1+2; jarh ملفوظ on the «له صحبة» precedent
  (418: 6758); hadith by subject; no death; note: his name was al-Asi,
  the Prophet named him Muti'; brother of Mas'ud ibn al-Aswad (6825 in
  422); full keeps «[القرشي]» verbatim from live Taqrib (tofu).
- 6910: 1+1; jarh غير مذكور (no critic statement — Shu'ba's «دلني على
  هذا الشيخ» is an alert, not jarh); hadith in full (drinking milk);
  no death; chain Tawba al-Anbari <- 6910 <- Zayd ibn al-Hubab.
- 6911: 4+1 — his ONLY TK text is the unnumbered wahm body IW 7259 (no
  TK number; survey 427 ruling). Abu Dawud is in NEITHER the box nor the
  full list: al-Mizzi retracts the narration in the same body («ولم نجد
  لأبي داود رواية عنه»), so he is not a talmid at all — documented in
  the alert «نفي رواية أبي داود عنه»; the only thabit talmid is Abu
  al-Hasan al-Madara'i (via al-Khatib). Jarh: al-Mizzi's own wahm verdict
  + al-Khatib's narration, quoted verbatim in alerts; hadith by subject;
  no death; note: the «د» symbol conflicts with al-Mizzi's denial
  (documented, not decided). Numbering note uses the special no-TK
  branch of numbering.py.
- 6912: 5+10 -> 5+6 (survey said 11 talamid — recount 10, part C read
  both the plain and the vocalised copies); jarh ملفوظ; hadith by
  subject; no death; note: kunya Abu al-Hasan or Abu Abd Allah.
- 6913: 1+4; jarh ملفوظ (Ibn Adi «له حديثان غير محفوظين»); hadith in
  full (the hand from behind the curtain, from A'isha); no death; chain
  Safiyya bint Isma <- 6913 <- al-Hasan ibn Musa al-Ashyab.
- 6914: 2+4; jarh ملفوظ متعارض; hadith in full («طلاق الأمة تطليقتان
  وقرؤها حيضتان»); no death; note: Ibn Jurayj narrated the same hadith
  from him — alert only, NOT in the box (not in al-Mizzi's «روى عنه»
  list); «ويقال: ابن محمد بن أسلم».
- 6915: 9+23 -> 6+6 (survey said 24 talamid — recount 23: «جد أبي جعفر
  العقيلي» is a description of Abu Khalid Yazid, not a separate man);
  jarh ملفوظ; hadith by subject; death «بضع وعشرين» (Taqrib) / 223 /
  228 / 229; note: katib of Ibn al-Mubarak + «أنا ابن إحدى وسبعين» in 221.
- 6916: Sahabi -> الأولى; 3+1 (his son Sahl alone); jarh is al-Mizzi's
  own words quoted verbatim («وهو لين الحديث إلا أن أحاديثه حسان في
  الرغائب والفضائل»); hadith by subject; no death; note: Taqrib symbol
  «بخ ت ق» vs the TK head «بخ د ت ق» — Taqrib governs (alert «رمز
  الرواية»); his son Sahl alone narrated from him.
- 6917: Sahabi -> الأولى; 3+4; jarh ملفوظ on the «له صحبة» precedent
  (418: 6758); hadith by subject; death: killed on the Day of al-Harra,
  Dhu al-Hijja 63, aged 69; note: the Qari' whom Umar set up for
  Tarawih + «يقال هو أبو حليمة» + distinguished from 6726 Ibn Afra'
  (452's own alert distinguishes them); Abd Allah ibn Awn in an alert
  only (he narrated the Qunut from him without meeting him).
- ALERTS: 6914, 6916, 6917 carry 6 alerts (the 6th is the generic
  «وفيات الصناديق» boilerplate, last — the 381/382 convention: specific
  first, generic last, so the render [:5] cap hides only boilerplate).
  All others carry <= 5. The assemble assert is therefore <= 6.
- Numbering notes carry 32 breaks (#456-#487); arwords extended to 305
  in tmp/427/numbering.py (survey note: the audit_checks427.py arnum()
  must be extended the same way or the distance-phrase check fails).
  The 6904 neighbour text mentions no break; the break count in assembly
  is by the regex «الكسر N صفحة إسلام ويب M» (as in numbering.py's
  self-test), not by the raw word count.
"""

import copy
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

def load(p):
    with open(os.path.join(ROOT, "tmp", "427", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "427", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(6902, 6918)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(6902, 6918)}, set(full_lists)

# keyed by n: (entry, TK, IW, Shamela, IW-offset); TK None for 6911 (wahm body)
MAP = {
    6902: (6704, 5999, 7244, 460, 1245), 6903: (6707, 6002, 7247, 460, 1245),
    6904: (6708, 6003, 7248, 460, 1245), 6905: (6711, 6007, 7252, 460, 1245),
    6906: (6713, 6009, 7254, 461, 1245), 6907: (6714, 6010, 7255, 461, 1245),
    6908: (6715, 6011, 7256, 461, 1245), 6909: (6716, 6012, 7257, 461, 1245),
    6910: (6717, 6013, 7258, 461, 1245), 6911: (6718, None, 7259, 461, 1245),
    6912: (6719, 6014, 7260, 461, 1246), 6913: (6720, 6015, 7261, 461, 1246),
    6914: (6721, 6016, 7262, 461, 1246), 6915: (6723, 6018, 7264, 461, 1246),
    6916: (6724, 6019, 7265, 461, 1246), 6917: (6727, 6022, 7268, 462, 1246),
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
    if tk is None:
        # 6911: wahm body, no TK number — the note must state that.
        assert "بلا رقم ترجمة" in note, (n, "6911 note lacks بلا رقم ترجمة")
        for tok in (str(entry), str(iw), str(sh)):
            assert tok in note, (n, "numbering alert missing", tok)
        assert "ناقص 704 حتى المدخل 6718" in note and "ناقص 705 من المدخل 6719" in note, (n, "6911 TK offset phrasing")
        assert "زائد 1245 حتى الترجمة 6013" in note and "زائد 1246 من الترجمة 6014" in note, (n, "6911 IW offset phrasing")
    else:
        for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
            assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 32, (n, note.count("الكسر"))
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

out = os.path.join(ROOT, "data", "batch427.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch427_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE427 OK")
