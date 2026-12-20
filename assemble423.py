#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble423.py — assembles data/batch423.json + data/full_lists_archive/batch423_full.json
from the four part drafts (A: 6838-6841, B: 6842-6845, C: 6846-6849, D: 6850-6853).
Modeled on assemble422.py: each record gets shuyukh_full/talamid_full attached;
batch423.json holds the trimmed records (no _full fields); batch423_full.json
holds the full records (full shuyukh/talamid as the box fields).

Composition (tmp/423/survey423.md, coordinator-verified by direct reads):
entries 6622-6642 = 16 new (6838-6853) + 3 covered (6623 مسلم بن الحجاج <-15,
batch1 record 15 + audit1 line 96; 6625 مسلم بن خالد الزنجي <-1076, batch67
record 1076 + audit67 line 34; 6632 مسلم بن صبيح <-703, batch44 record 703
+ audit44 line 30) + 2 deferred by name (6628 مسلم بن سالم الجهني -> #240:
no independent TK tarjama — the only body TK 5927/IW 7159 is the Nahdi's,
its head says «ويعرف بالجهني لأنه كان نازلا فيهم», no «ولهم شيخ آخر» section;
6636 مسلم بن عبد الله أو ابن عبيد الله -> #241: body IW 7169 is a pure
referral «في ترجمة عبيد الله بن مسلم», no TK number, no lists, no critic
saying) + 5 breaks (#474 IW 7163 referral مسلم بن شعبة -> 6618 <-6834;
#475 IW 7168 referral أبي حسان الأعرج -> kunya section; #476 IW 7169 the
6636 referral itself -> عبيد الله بن مسلم, later entry; #477 IW 7170
referral أبي نصيرة -> kunya section; #478 IW 7172 referral أبي عقرب ->
kunya section). Coverage: 6,753 deduped records; hits adjudicated by direct
read of the prior record in its main batch file (rule 395) — see survey423.md.
Offsets from live heads: TK = entry-700 for 6622-6627, then -701 from 6629
(6628 has no TK tarjama), then -702 from 6637 (6636 has no TK tarjama).
IW = TK+1232 for 6622-6631, +1233 from 6632 (break #474), +1236 from 6637
(breaks #475-#477), +1237 from 6638 (break #478). Shamela 455 (6622-6631),
456 (6632-6642).

Coordinator notes (for the audit, NOT assembly blockers — verify423 will check):
- 6842: shaykh «النبي محمد» status mursal (body: روى عن النبي مرسلا);
  «أمه» is a shaykh box, thabit, unnamed (precedent 6809, also 6732/2898).
- 6843: «ويقال محمد بن أبي سهل» name-dispute alert; hadith written in
  Hasan b. Usama's tarjama (own alert, precedent 6809).
- 6844: عبد الملك بن مسلم بن سلام is in al-Mizzi's روى عنه list but the
  box excludes him by the sahih correction (alert «والصحيح في رواية
  عبد الملك عن أبيه»); he stays thabit in the full list (precedent 146),
  and the chain runs through عيسى بن حطان, so no chain-end is dropped.
- 6845: no روى عن list in the body; shaykh صفية بنت حيي taken from the
  hadith isnad + Abu Hatim «روى عن صفية بنت حيي» (precedent 6825/6806).
- Numbering notes carry 23 breaks (#456-#478); arwords extended to 299
  in tmp/423/numbering.py (survey note: the audit_checks423.py arnum()
  must be extended the same way or the 368 distance-phrase check fails).
"""

import copy
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

def load(p):
    with open(os.path.join(ROOT, "tmp", "423", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "423", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(6838, 6854)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(6838, 6854)}, set(full_lists)

# keyed by n: (entry, TK, IW, Shamela, IW-offset)
MAP = {
    6838: (6622, 5922, 7154, 455, 1232), 6839: (6624, 5924, 7156, 455, 1232),
    6840: (6626, 5926, 7158, 455, 1232), 6841: (6627, 5927, 7159, 455, 1232),
    6842: (6629, 5928, 7160, 455, 1232), 6843: (6630, 5929, 7161, 455, 1232),
    6844: (6631, 5930, 7162, 455, 1232), 6845: (6633, 5932, 7165, 456, 1233),
    6846: (6634, 5933, 7166, 456, 1233), 6847: (6635, 5934, 7167, 456, 1233),
    6848: (6637, 5935, 7171, 456, 1236), 6849: (6638, 5936, 7173, 456, 1237),
    6850: (6639, 5937, 7174, 456, 1237), 6851: (6640, 5938, 7175, 456, 1237),
    6852: (6641, 5939, 7176, 456, 1237), 6853: (6642, 5940, 7177, 456, 1237),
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
    assert note.count("الكسر") == 23, (n, note.count("الكسر"))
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

out = os.path.join(ROOT, "data", "batch423.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch423_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE423 OK")
