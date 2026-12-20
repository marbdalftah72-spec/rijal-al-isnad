#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble426.py — assembles data/batch426.json + data/full_lists_archive/batch426_full.json
from the four part drafts (A: 6886-6889, B: 6890-6893, C: 6894-6897, D: 6898-6901).
Modeled on assemble425.py: each record gets shuyukh_full/talamid_full attached;
batch426.json holds the trimmed records (no _full fields); batch426_full.json
holds the full records (full shuyukh/talamid as the box fields).

Composition (tmp/426/survey426.md, coordinator-verified by direct reads):
entries 6683-6703 = 16 new (6886-6901) + 4 covered (6686 مصعب بن ثابت <-954,
batch59 record 954 + audit59 line 79; 6688 مصعب بن سعد <-606, batch38
record 606 + audit38 line 61; 6693 مصعب بن عبد الله بن مصعب <-1404, batch87
record 1404 + audit87 line 25; 6699 مطر بن طهمان <-816, batch50 record 816
+ audit50 line 103) + 0 deferred by name + 2 breaks (#485 IW 7224 إحالة
مصرف بن عمرو بن كعب -> كعب بن عمرو بن حجير، المدخل 5645، مغطى <-6091,
batch376 record 6091 + audit376 line 21; #486 IW 7238/TK 5993 وهم مضرب بن
يحيى -> تصحيف من مصرف بن عمرو بن السري، المدخل 6684، جديد <-6887 في هذه
الدفعة). The 425 boundary estimate was wrong on the four covered entries
(no coverage check — estimate from bodies alone, rule-403 breach, recorded
in survey426.md); the 16th new is 6703 مطر بن ميمون <-6901, not 6699.
Coverage: 6,801 deduped records; hits adjudicated by direct read of the
prior record in its main batch file (rule 395) — see survey426.md. Break
#487 candidate (IW 7249 المطلب بن ربيعة -> عبد المطلب بن ربيعة <-477) is
outside 426's range, for survey 427.
Offsets from live heads: TK = entry-705 for 6683-6684, then -706 from 6686
(6685 has no TK tarjama), then -705 from 6699 (TK 5993 has no entry).
IW = TK+1244 for 6683-6684, then +1245 from 6686. Shamela 459 (6683-6697),
460 (6698-6703).

Coordinator notes (for the audit, NOT assembly blockers — verify426 will check):
- 6886: 6+7 -> 6+6 (dropped Abu Razin al-Asadi, least famous); jarh غير
  مذكور (no literal ruling — Abu Hatim's and Ahmad's words are definitions,
  Ibn al-Madini's is a description «كان عالما بابن عباس», all three quoted
  verbatim in their own alert); hadith by subject; no death; full carries
  one bracket pair «[الأجرد]» — verbatim Taqrib tofu; chain Abd Allah ibn
  Abbas <- 6886 <- Hilal ibn Yasaf.
- 6887: 8+11 -> 6+6; jarh ملفوظ (Abu Zur'a «كوفي ثقة» + Ibn Hibban);
  death 240; hadith by subject; notes: ibn ibn akhi Talha ibn Musarrif.
- 6888: 2+2; jarh مصوغ (Ibn Hibban alone); hadith in full (kaffarat
  al-majlis); no death; note: brother of Muqatil, al-Hasan and Zayd sons of
  Hayyan; Yunus ibn Muhammad alone narrated it from him.
- 6889: 3+12 -> 3+6 (survey said 11 talamid — recount from the body is 12);
  jarh ملفوظ; hadith in full (al-tamr al-muqa'i from Anas); no death;
  chain Anas <- 6889 <- Abu Nu'aym al-Fadl ibn Dukayn.
- 6890: 16+23 -> 6+6 (largest trim of the batch); jarh ملفوظ متعارض
  (the flipped ahadith are the core of the record); hadith by subject;
  no death; chain via al-Zabarqan al-Sarraj from the flipping story to
  Ahmad ibn Hanbal.
- 6891: 6+10 -> 6+6 (survey said 7 shuyukh — «عتبة ويقال عقبة» is ONE
  shaykh); jarh ملفوظ متعارض; hadith by subject; no death.
- 6892: 1+3; jarh مصوغ (Ibn Hibban alone); hadith in full (Umm Salama:
  the worshipper's gaze) — al-Mizzi's text is abbreviated with «..» after
  «موضع قدميه», documented; no death; Ibn Hibban's «روى عنه الزبير بن
  موسى» is an alert only, NOT in the box (not in al-Mizzi's «روى عنه»
  list); chain Umm Salama <- 6892 <- Yahya ibn Sulaym (representative
  chain via the most famous talmid — the body names no narrator of the
  hadith from Mus'ab).
- 6893: 3+12 -> 3+6; jarh ملفوظ; hadith by subject; death 180 أو بعدها
  (body 180/181); 6 alerts (6th generic «وفيات الصناديق» last — the
  381/382 convention); note: «مد» alone is in scope (399 precedent);
  his shaykh Abbad ibn Kathir is the Basran (978), not the Ramli (979).
- 6894: 9+10 -> 6+6; jarh ملفوظ; hadith by subject; no death; the full
  TK name «مصعب بن محمد بن عبد الرحمن بن شرحبيل» is longer than Taqrib's.
- 6895: 14+29 -> 6+6; jarh ملفوظ متعارض; hadith by subject; death 203;
  notes: the irja' dream, Ibn al-Munadi «عفطي», Abu Hatim prefers him over
  6893 (sourced from body 7233, not his own body).
- 6896: 1+1; jarh مصوغ (Ibn Hibban alone); hadith by subject (prohibition
  of al-maythara and al-qassiyya); no death; name «مصبح» from Taqrib vs
  «مصفح» in the TK head.
- 6897: 7+3 -> 6+3 (dropped Murthid ibn Zibyan); jarh ملفوظ; hadith in
  full («لا عدوى ولا هامة، وخير الطير الفال، والعين حق»); no death; note:
  the multiplicity dispute; full has NO brackets (the bracketed cross-
  reference after entry 6698 is break #486's subject, not entered in full).
- 6898: 6+8 -> 6+6 (dropped Awn ibn Umara, Kathir ibn Yahya); jarh
  ملفوظ; hadith by subject («قد كتبنا حديثه في ترجمة زارع»); no death;
  his shaykh is his grandmother Umm Aban bint al-Wazi'; note: al-Abdi
  (Taqrib) vs al-Anazi (al-Mizzi's head) — Taqrib governs.
- 6899: Sahabi -> الأولى; 1+1; jarh ملفوظ on the «له صحبة» precedent
  (418: 6758) with Ibn Ma'in's and al-Tirmidhi's dispute quoted in full;
  hadith in full («إذا قضى الله لعبد أن يموت بأرض جعل له إليها حاجة»);
  no death; chain النبي محمد <- 6899 <- Abu Ishaq al-Sabi'i.
- 6900: 6+4; jarh مصوغ (Ibn Hibban «مستقيم الحديث»); hadith by subject;
  death textual «بعد الخمسين» (after 250) from Taqrib, NOT from the body
  (the body has no death at all); note: late Eleventh-tabaqa man, al-Bukhari
  narrated from him.
- 6901: 2+2; jarh ملفوظ (al-Bukhari, al-Nasa'i, Abu Hatim: munkar
  al-hadith); hadith in full («الحرب خدعة»); no death.
- ALERTS: 6893 carries 6 alerts (the 6th is the generic «وفيات
  الصناديق» boilerplate, last — the 381/382 convention: specific first,
  generic last, so the render [:5] cap hides only boilerplate). All others
  carry <= 5. The assemble assert is therefore <= 6.
- Numbering notes carry 31 breaks (#456-#486); arwords extended to 281
  in tmp/426/numbering.py (survey note: the audit_checks426.py arnum()
  must be extended the same way or the distance-phrase check fails).
  The 6887 neighbour text mentions «الكسر 485» without the tail — the
  break count in assembly is therefore by the regex «الكسر N صفحة إسلام
  ويب M» (as in numbering.py's self-test), not by the raw word count.
"""

import copy
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

def load(p):
    with open(os.path.join(ROOT, "tmp", "426", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "426", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(6886, 6902)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(6886, 6902)}, set(full_lists)

# keyed by n: (entry, TK, IW, Shamela, IW-offset)
MAP = {
    6886: (6683, 5978, 7222, 459, 1244), 6887: (6684, 5979, 7223, 459, 1244),
    6888: (6687, 5981, 7226, 459, 1245), 6889: (6689, 5983, 7228, 459, 1245),
    6890: (6690, 5984, 7229, 459, 1245), 6891: (6691, 5985, 7230, 459, 1245),
    6892: (6692, 5986, 7231, 459, 1245), 6893: (6694, 5988, 7233, 459, 1245),
    6894: (6695, 5989, 7234, 459, 1245), 6895: (6696, 5990, 7235, 459, 1245),
    6896: (6697, 5991, 7236, 459, 1245), 6897: (6698, 5992, 7237, 460, 1245),
    6898: (6700, 5995, 7240, 460, 1245), 6899: (6701, 5996, 7241, 460, 1245),
    6900: (6702, 5997, 7242, 460, 1245), 6901: (6703, 5998, 7243, 460, 1245),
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
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 31, (n, note.count("الكسر"))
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

out = os.path.join(ROOT, "data", "batch426.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch426_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE426 OK")
