#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble428.py — assembles data/batch428.json + data/full_lists_archive/batch428_full.json
from the four part drafts (A: 6918-6921, B: 6922-6925, C: 6926-6929, D: 6930-6933).

Composition (tmp/428/survey428.md, coordinator-verified by direct reads):
entries 6728-6752 = 16 new (6918-6933) + 6 covered (6740 معاذ بن معاذ <-1149,
batch71 record 1149 + audit71 line 117; 6742 معاذ بن هشام <-206, batch13
record 206 + audit13 line 47; 6744 المعافى بن سليمان <-1430, batch89 record
1430 + audit89 line 30; 6745 المعافى بن عمران الموصلي <-1151, batch71 record
1151 + audit71 line 131; 6746 المعافى بن عمران الحمصي <-1152, batch71 record
1152 + audit71 line 138; 6750 معاوية بن حديج الكندي <-405, batch25 record 405
+ audit25 line 107) + 3 deferred by name (#244: 6733 معاذ بن سعد السكسكي —
body IW 7274 truncated in the printed TK itself; #245: 6734 معاذ بن سعد
الأعور — body IW 7275 truncated the same way; #246: 6735 معاذ بن سعد أو سعد
بن معاذ — tamyiz text with no narration lists at all, on the 6764/#236
precedent) + 3 breaks (#488 IW 7279 إحالة معاذ بن عفراء -> 6726 <-452;
#489 IW 7280/TK 6033 معاذ بن العلاء — numbered TK tarjama with no Taqrib
entry; #490 IW 7286 معاذ القرشي -> 6726 <-452 per the body, with the
Taqrib bracket text contradicting it: «والصواب: أنه غير ابن الحارث، وهو
مجهول، من الثانية» — documented in the break alert, not decided).
The 427 boundary estimate missed that 6744/6745/6746 are also covered, so
the 16th new is 6752 معاوية بن حفص <-6933, not 6748.
Offsets from live heads: TK = entry-705 for 6728-6737, then -704 from 6738
(#489: TK 6033 has no entry). IW = TK+1246, then +1247 from 6738 (#488:
IW 7279 has no TK number), then +1248 from 6743 (#490: IW 7286 has no TK
number). Shamela 462 (6728-6743), 463 (6744-6758).

Coordinator notes (for the audit, NOT assembly blockers — verify428 will check):
- 6918: 9+13 -> 6+6; jarh ملفوظ متعارض; death «مات على رأس المائتين»
  (Taqrib) vs Ibn Hibban «قبل المائتين» vs al-Mizzi «بعد المائتين» — alert.
- 6919: 3+4, no trim; tamyiz with numbered TK tarjama; chain Zuhayr ibn
  Muhammad <- 6919 <- Harmala ibn Yahya.
- 6920: 6+12 -> 6+6; chain Rifa'a ibn Rafi' <- 6920 <- Yahya ibn Sa'id.
- 6921: 1+1; shaykh the Prophet (mursal); live Taqrib text says «أرسل
  حديثنا» (survey quoted «أرسل حديثًا» — live text governs); full keeps
  «[معاذ]» verbatim (tofu).
- 6922: 1+1; no rank word in Taqrib; jarh غير مذكور; hadith in full
  (the slave-girl story «كلوها»); body tail truncated «وروى يزيد بن عطاء
  السكسكي عن:» AFTER the matn and lists — does not block writing.
- 6923: 10+10 -> 6+6; jarh ملفوظ; death 118.
- 6924: 2+6, no trim; jarh ملفوظ (Abu Hatim «ولا يصح» on the sama' from
  Umar).
- 6925: 10+19 -> 6+6; jarh ملفوظ; death «بعد سنة عشر ومائتين» (Taqrib)
  vs Ibn Yunus «بعد سنة مائتين»; chain Hisham al-Dastuwa'i <- 6925 <-
  al-Bukhari.
- 6926: 7+7 -> 6+6; jarh مصوغ (Ibn Hibban alone); hadith in full
  («لا قود في المأمومة…»); the high isnad in the body names him «معاذ بن
  عبد الرحمن الأنصاري» — alert.
- 6927: 18+15 -> 6+6; jarh ملفوظ; nisba in four versions — alert.
- 6928: 3+8 -> 3+6; jarh ملفوظ متعارض; hadith in full («الجمعة على من
  آواه الليل إلى أهله»).
- 6929: 15+14 -> 6+6; jarh ملفوظ متعارض; «كثير الإرسال»; Sham/Damascus
  vs Himsi — alert.
- 6930: 14+17 -> 6+6; jarh ملفوظ متعارض; the mule story is neither a
  hadith nor jarh — separate alert.
- 6931: Sahabi -> الأولى; 1+2; jarh غير مذكور per the survey (despite
  «له صحبة» in the body — COORDINATOR FLAG: the «له صحبة» precedent
  (418: 6758, 426: 6899, 427: 6909/6917) counts it ملفوظ; settle at
  verification, do not silently reclassify here); hadith in full (two
  narrations); Ibn Jurayj and Ibn Ishaq narrated from him only via
  Muhammad ibn Talha — not in the talamid box.
- 6932: 1+1; tamyiz (no rank word in Taqrib); jarh غير مذكور; new by
  the survey's boundary ruling (numbered TK 6047 + 1+1 lists), NOT the
  covered 6750 al-Kindi <-405.
- 6933: 25+9 -> 6+6; jarh ملفوظ; hadith in full (two hadiths); «الحمصي»
  in al-Tabarani's isnad vs «نزيل حلب» in the head — alert.
- ALERTS: any narrator with 6 alerts has the generic «وفيات الصناديق»
  boilerplate last (381/382 convention). The assemble assert is <= 6.
- Numbering notes carry 35 breaks (#456-#490); arwords extended to 340
  in tmp/428/numbering.py (the audit_checks428.py arnum() must be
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
    with open(os.path.join(ROOT, "tmp", "428", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "428", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(6918, 6934)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(6918, 6934)}, set(full_lists)

# keyed by n: (entry, TK, IW, Shamela, IW-offset); TK None for 6911 (wahm body)
MAP = {
    6918: (6728, 6023, 7269, 462, 1246), 6919: (6729, 6024, 7270, 462, 1246),
    6920: (6730, 6025, 7271, 462, 1246), 6921: (6731, 6026, 7272, 462, 1246),
    6922: (6732, 6027, 7273, 462, 1246), 6923: (6736, 6031, 7277, 462, 1246),
    6924: (6737, 6032, 7278, 462, 1246), 6925: (6738, 6034, 7281, 462, 1247),
    6926: (6739, 6035, 7282, 462, 1247), 6927: (6741, 6037, 7284, 462, 1247),
    6928: (6743, 6039, 7287, 462, 1248), 6929: (6747, 6043, 7291, 463, 1248),
    6930: (6748, 6044, 7292, 463, 1248), 6931: (6749, 6045, 7293, 463, 1248),
    6932: (6751, 6047, 7295, 463, 1248), 6933: (6752, 6048, 7296, 463, 1248),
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
    assert tk is not None, (n, "428 has no TK-less record")
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 35, (n, note.count("الكسر"))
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

out = os.path.join(ROOT, "data", "batch428.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch428_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE428 OK")
