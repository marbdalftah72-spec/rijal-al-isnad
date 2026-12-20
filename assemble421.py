#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble421.py — assembles data/batch421.json + data/full_lists_archive/batch421_full.json
from the four part drafts (A: 6806-6809, B: 6810-6813, C: 6814-6817, D: 6818-6821).
Modeled on assemble420.py: each record gets shuyukh_full/talamid_full attached;
batch421.json holds the trimmed records (no _full fields); batch421_full.json
holds the full records (full shuyukh/talamid as the box fields).

Composition (survey421.md, verified by the coordinator by direct reads):
entries 6583-6600 = 16 new (6806-6821) + 1 covered (6598 مسدد بن مسرهد <-83,
batch6 record 83 + audit6 line 42; body IW 7131 matches; Shamela 454 entry 6598)
+ 1 deferred by name (6584 مزيدة بن جابر آخر -> #238: body IW 7116 complete,
246 chars, no «ولهم شيخ آخر» section; no second مزيدة in bodies 7116-7150)
+ 1 break #473 (IW 7122 «مستقيم بن عبد الملك. وهو عثمان بن عبد الملك. تقدم.»
target عثمان بن عبد الملك covered <-5214, batch321 record 5214 + audit321
line 98; full «يقال له مستقيم»).
Coverage: 6,721 deduped records; hits 6586->1304/4505/471, 6592->1829,
6593->720, 6597->103, 6598->83, 6601->130 — all adjudicated by direct read
of the prior record in its main batch file (rule 395): 4505 is the SON of
مسافع, 471 the grandfather, 1829 the son of المستمر, 720 the grandfather
of المستنير, 103 أبو موسى = محمد بن المثنى, 1304 عبدان — all other men.
Offsets from live heads: TK = entry-698 for 6583 only, then -699 from 6585
(6584 has no TK tarjama). IW = TK+1231 through TK 5890; TK 5891-5901 -> +1232
(after break #473 at IW 7122). Shamela 453 (6583-6597), 454 (6598-6600).

Coordinator notes (for the audit, NOT assembly blockers — verify421 will check):
- 6807 brief error corrected by part A from the live body: shaykh مكحول الشامي,
  talmid فرج بن فضالة (not إسماعيل/ثور as the brief said).
- 6809 brief error corrected by part A: talmid أبو نصر عبد الله بن عبد الرحمن
  الضبي (not أبو النضر).
- 6818 talmid «أبو عبد الرحمن عبد الله بن يزيد الحبلي»: the IW body writes
  «الختلي»; part D used the book's established form الحبلي (3x in delivered
  batches) — audit must confirm from the live body.
- Box death years by book majority (audit to confirm): أبو حصين عثمان بن عاصم
  الأسدي ت 128 هـ (batch 13 short form says 127); علقمة بن مرثد ت 120 هـ
  (record 742) vs box 2347 غير مذكورة; الخليل بن أحمد «ت 170 أو بعدها»
  (box precedent 1284) vs record 3055 غير مذكورة.
- 6814 numbering-note fix: NEIGHBOURS[6814] prev said «في هذا الجزء» for 6813
  (part B) — fixed to «في الجزء ب» in numbering.py and part C re-ran
  build_draft.py (FLAG_6814.md resolved).
"""

import copy
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

def load(p):
    with open(os.path.join(ROOT, "tmp", "421", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "421", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(6806, 6822)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(6806, 6822)}, set(full_lists)

# keyed by n: (entry, TK, IW, Shamela, IW-offset)
MAP = {
    6806: (6583, 5885, 7116, 453, 1231), 6807: (6585, 5886, 7117, 453, 1231),
    6808: (6586, 5887, 7118, 453, 1231), 6809: (6587, 5888, 7119, 453, 1231),
    6810: (6588, 5889, 7120, 453, 1231), 6811: (6589, 5890, 7121, 453, 1231),
    6812: (6590, 5891, 7123, 453, 1232), 6813: (6591, 5892, 7124, 453, 1232),
    6814: (6592, 5893, 7125, 453, 1232), 6815: (6593, 5894, 7126, 453, 1232),
    6816: (6594, 5895, 7127, 453, 1232), 6817: (6595, 5896, 7128, 453, 1232),
    6818: (6596, 5897, 7129, 453, 1232), 6819: (6597, 5898, 7130, 453, 1232),
    6820: (6599, 5900, 7132, 454, 1232), 6821: (6600, 5901, 7133, 454, 1232),
}

trimmed, full = [], []
for rec0 in records:
    rec = copy.deepcopy(rec0)
    n = rec["n"]
    entry, tk, iw, sh, off = MAP[n]
    assert rec["gauge"] == 0, (n, "gauge")
    assert len(rec["shuyukh"]) <= 6 and len(rec["talamid"]) <= 6, (n, "box > 6")
    assert len(rec["alerts"]) <= 5, (n, "alerts > 5")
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
    assert note.count("الكسر") == 18, (n, note.count("الكسر"))
    # chain head in shuyukh (or the Prophet), next link in talamid
    _sh = [x["name"] for x in rec["shuyukh"]]
    _ta = [x["name"] for x in rec["talamid"]]
    if rec["hi"] > 0:
        prev = rec["chain"][rec["hi"] - 1]
        assert prev in _sh or (prev == "رسول الله" and not _sh), (n, "chain head not in shuyukh")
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
    # القائمتان alert is MANDATORY for every narrator (precedent: all 16 in 419/420)
    q = [a for a in rec["alerts"] if a["name"] == "القائمتان"]
    assert q, (n, "no القائمتان alert")
    qnote = q[0]["note"]
    if len(full_sh) >= 2 and len(full_ta) >= 2:
        assert str(len(full_sh)) in qnote and str(len(full_ta)) in qnote, (n, "counts missing in القائمتان")
    for x in drop_sh + drop_ta:
        assert x in qnote, (n, "dropped name not documented:", x)
    # word-boundary check: «أبان» (ibn Aban, a proper name) contains the
    # substring أبا but is not the accusative kunya — 6812 keeps الحكم بن أبان
    # العدني, so a plain substring check false-fires; the boundary version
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

out = os.path.join(ROOT, "data", "batch421.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch421_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
