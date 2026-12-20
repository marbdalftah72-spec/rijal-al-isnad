#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble420.py — assembles data/batch420.json + data/full_lists_archive/batch420_full.json
from the four part drafts (A: 6790-6793, B: 6794-6797, C: 6798-6801, D: 6802-6805).
Modeled on assemble419.py: each record gets shuyukh_full/talamid_full attached;
batch420.json holds the trimmed records (no _full fields); batch420_full.json
holds the full records (full shuyukh/talamid as the box fields).

Composition (survey420.md): entries 6560-6582 = 16 new (6790-6805) + 6 covered
(6562<-534, 6567<-507, 6570<-1144, 6571<-1143, 6573<-1256, 6575<-169) + 1 deferred
by name (6574 Marwan ibn Muhammad al-Sinjari -> #237) + fractures #469-#472.
Swap 6563/6564 (precedent 5903/5904, batch 388): 6563 Marra ibn Amr al-Fihri ->
TK 5867/IW 7097; 6564 Marra ibn Wahb -> TK 5866/IW 7095.
Offsets from live heads: TK = entry-697 for 6560-6573 except the swap pair;
TK = entry-698 from 6575. IW = TK+1227 through TK 5865; TK 5866 -> +1229;
TK 5867-5879 -> +1230; TK 5880-5884 -> +1231. Shamela 451/452/453.

Coordinator fixes: NONE needed. Death years verified against the book's own main
records before assembly:
- Mas'ar ibn Kidam "t 155" (record 982) — 73 older boxes say 153; the MAIN record
  governs (Shu'bi 104 precedent, batch 418); the 153 boxes are in delivered
  batches and are NEVER modified.
- Al-Dahhak ibn Muzahim "t 105" (record 675: "matat sana 102 wa-qila 105 wa-qila
  106"; 20 boxes say 105 vs 4 say 102) — the main record is itself three-valued,
  so no single value can be fixed to; the majority choice stands.
- Al-Qasim ibn Abd al-Rahman ibn Abd Allah ibn Mas'ud "t 120" (record 735:
  "matat sana 120 aw qablaha wa-qila 116") — record 734 is the Dimashqi, a
  different man, correctly excluded.
- Uthman ibn Zufar "t 218" (record 5193: "Uthman ibn Zufar ibn Muzahim
  al-Taymi") — Zufar ibn Muzahim is the father, so 5193 IS the brother of
  Muzahim ibn Zufar al-Taymi (6804); identification correct.
- Ismail ibn Umayya "t 144 wa-qila 139" verbatim from record 1964.

Full lists: every part wrote full_lists.json (dict keyed by n, entries with
shuyukh/talamid dict lists). The assembled batch420_full.json is built from
those and cross-checked against the archive files for the five trimmed
narrators (6795, 6799, 6803, 6804, 6805); archive files exist only for trimmed
narrators and must contain the SAME full lists.
"""

import copy
import json
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

def load(p):
    with open(os.path.join(ROOT, "tmp", "420", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "420", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(6790, 6806)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(6790, 6806)}, set(full_lists)

# --- Cross-check archives for trimmed narrators -----------------------------
TRIMMED = (6795, 6799, 6803, 6804, 6805)
for n in TRIMMED:
    ap = os.path.join(ROOT, "data", "full_lists_archive", f"{n}_full_lists.json")
    assert os.path.exists(ap), f"missing archive {n}"
    with open(ap, encoding="utf-8") as f:
        arch = json.load(f)
    fl = full_lists[str(n)]
    rec = next(r for r in records if r["n"] == n)
    assert arch["n"] == n and arch["name"] == rec["name"], n
    def names(lst):
        return [x["name"] if isinstance(x, dict) else x for x in lst]
    assert names(arch["shuyukh"]) == names(fl["shuyukh"]), f"shuyukh mismatch {n}"
    assert names(arch["talamid"]) == names(fl["talamid"]), f"talamid mismatch {n}"
for n in range(6790, 6806):
    if n in TRIMMED:
        continue
    ap = os.path.join(ROOT, "data", "full_lists_archive", f"{n}_full_lists.json")
    assert not os.path.exists(ap), f"unexpected archive {n}"

# keyed by n: (entry, TK, IW, Shamela, IW-offset)
MAP = {
    6790: (6560, 5863, 7090, 451, 1227), 6791: (6561, 5864, 7091, 451, 1227),
    6792: (6563, 5867, 7097, 451, 1230), 6793: (6564, 5866, 7095, 451, 1229),
    6794: (6565, 5868, 7098, 451, 1230), 6795: (6566, 5869, 7099, 451, 1230),
    6796: (6568, 5871, 7101, 452, 1230), 6797: (6569, 5872, 7102, 452, 1230),
    6798: (6572, 5875, 7105, 452, 1230), 6799: (6576, 5878, 7108, 452, 1230),
    6800: (6577, 5879, 7109, 452, 1230), 6801: (6578, 5880, 7111, 452, 1231),
    6802: (6579, 5881, 7112, 452, 1231), 6803: (6580, 5882, 7113, 452, 1231),
    6804: (6581, 5883, 7114, 452, 1231), 6805: (6582, 5884, 7115, 453, 1231),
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
    assert note.count("الكسر") == 17, (n, note.count("الكسر"))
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
    # القائمتان alert is MANDATORY for every narrator (precedent: all 16 in 419)
    q = [a for a in rec["alerts"] if a["name"] == "القائمتان"]
    assert q, (n, "no القائمتان alert")
    qnote = q[0]["note"]
    if len(full_sh) >= 2 and len(full_ta) >= 2:
        assert str(len(full_sh)) in qnote and str(len(full_ta)) in qnote, (n, "counts missing in القائمتان")
    for x in drop_sh + drop_ta:
        assert x in qnote, (n, "dropped name not documented:", x)
    assert "أبا" not in qnote, (n, "أبا in القائمتان")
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

out = os.path.join(ROOT, "data", "batch420.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch420_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
