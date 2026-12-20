#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble431.py — assembles data/batch431.json + data/full_lists_archive/batch431_full.json
from the four part drafts (A: 6966-6969, B: 6970-6973, C: 6974-6977, D: 6978-6981).

Composition (tmp/431/survey431.md, survey verified independently by the
survey coordinator with direct reads): entries 6795-6818 = 16 new
(6966-6981) + 8 covered (6796 معقل بن سنان <-469, batch29 record 469 +
audit29 lines 24/102; 6797 معقل بن عبيد الله <-1021, batch63 + audit63
line 90; 6800 معقل بن يسار <-358, batch22 record 358 — audit22 has no
explicit «6800», identity from the record itself; 6802 معلى بن أسد
<-1369, batch85 + audit85 line 247; 6806 معلى بن منصور <-1315, batch82
+ audit82 line 27; 6809 معمر بن راشد <-45, batch3 record 45 — audit3
has no explicit «6809», identity from the record itself, death 153 in
the record vs 154 in Taqrib documented in the TK body itself; 6812
معمر بن المثنى <-1234, batch77 + audit77 line 30; 6815 معمر بن سليمان
<-1166, batch72 + audit72 line 113) + 0 deferred by name + 2 new breaks
in range (#496 IW 7364 referral معمر بن مخلد -> 6813 <-6977; #497 IW
7365 referral معمر بن يحيى بن سام -> 6814 <-6978). The 430 boundary
estimate is corrected exactly (16th new is 6818, not 6814).
Offsets from live heads: TK = entry-705 throughout; IW = TK+1252 then
+1254 from TK 6112 (breaks #496/#497); Shamela 466 (6795-6802), 467
(6803-6817), 468 (6818+).

Numbering: HISTORY identical across all 16 notes (verified); fracture
bodies identical after normalising per-narrator distance phrases. Part A
numbering.py carries MAP for all 16; HISTORY_431 = HISTORY_430 + the
7364/7365 sentence (survey technical note). 42 fractures (#456-#497);
arwords covers 3-400.

FIX 1 (assembler, before assembly): part B numbering notes said
«الأجسام حية من مسح 431» for narrators 6970-6973, but their bodies IW
7350-7354 were fetched live in survey 429 (fetch431 fetched only IW
7361-7370; bodies_7342_7367.json: 7342-7360 byte-identical to the 429
fetch). Corrected in tmp/431/B/numbering.py (SURVEY = {n: 429}) and
tmp/431/B/build_draft.py (self-test assert), draft regenerated; only the
survey phrase changed in the 4 notes (verified by diff).

Coordinator notes (for the audit, NOT assembly blockers — verify431 will check):
- 6966: 6+5; jarh غير مذكور; hadith بلا نص; death 165.
- 6967: 9+11 -> 6+6; jarh مصوغ (Ibn Hibban alone); hadith بلا نص; no death.
- 6968: 1+2; jarh غير مذكور; hadith بنصه (عمرة في رمضان تعدل حجة); death partial «مات في زمان معاوية»; shaykh the Prophet by sahaba (precedent 6934).
- 6969: 1+1; jarh مصوغ; hadith بلا نص; no death.
- 6970: 4+16 -> 4+6; jarh ملفوظ; hadith بنصه (لحس القصعة); no death.
- 6971: 6+11 -> 6+6; jarh ملفوظ; hadith بلا نص; no death.
- 6972: 12+16 -> 6+6; jarh ملفوظ; hadith بلا نص; no death.
- 6973: 20+20 -> 6+6; jarh ملفوظ; hadith بلا نص; no death.
- 6974: 3+3; jarh ملفوظ; hadith بموضوعه (الصوم في السفر); no death.
- 6975: 1+1; jarh مصوغ; hadith بنصه (قصة المجادلة); no death.
- 6976: 2+4; jarh غير مذكور; hadith بنصه (حديثان); no death («عاش عمرا طويلا»).
- 6977: 10+11 -> 6+6; jarh ملفوظ; hadith بلا نص; death 231; target of break #496.
- 6978: 3+3; jarh ملفوظ; hadith بنصه (الغسل من الجنابة); no death; target of break #497.
- 6979: 3+11 -> 3+6; jarh ملفوظ; hadith بموضوعه (حديثان لابن ماجه); no death.
- 6980: 1+4; jarh مصوغ («يغرب» literal, precedent 1868/6693); hadith بموضوعه; no death.
- 6981: 1+2; jarh ملفوظ; hadith بموضوعه (القدر); no death; chain dispute documented (Ibn Abi Hatim: عن ابن عمر).
- ALERTS: no narrator has 6 alerts (max 5), so the 381/382 ordering
  convention is vacuous here. The assemble assert is <= 6.
- Numbering notes carry 42 breaks (#456-#497); arwords extended to 400
  in tmp/431/numbering.py (the audit_checks431.py arnum() must be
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
    with open(os.path.join(ROOT, "tmp", "431", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "431", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(6966, 6982)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(6966, 6982)}, set(full_lists)

# keyed by n: (entry, TK, IW, Shamela, IW-offset); TK None for no record (none in 431)
MAP = {
    6966: (6795, 6090, 7342, 466, 1252), 6967: (6798, 6093, 7345, 466, 1252),
    6968: (6799, 6094, 7346, 466, 1252), 6969: (6801, 6096, 7348, 466, 1252),
    6970: (6803, 6098, 7350, 467, 1252), 6971: (6804, 6099, 7351, 467, 1252),
    6972: (6805, 6100, 7352, 467, 1252), 6973: (6807, 6102, 7354, 467, 1252),
    6974: (6808, 6103, 7355, 467, 1252), 6975: (6810, 6105, 7357, 467, 1252),
    6976: (6811, 6106, 7358, 467, 1252), 6977: (6813, 6108, 7360, 467, 1252),
    6978: (6814, 6109, 7361, 467, 1252), 6979: (6816, 6111, 7363, 467, 1252),
    6980: (6817, 6112, 7366, 467, 1254), 6981: (6818, 6113, 7367, 468, 1254),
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
    assert tk is not None, (n, "431 has no TK-less record")
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert "ثم جسما إسلام ويب 7364 و7365" in note, (n, "no 7364/7365 history sentence")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 42, (n, note.count("الكسر"))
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

out = os.path.join(ROOT, "data", "batch431.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch431_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE431 OK")
