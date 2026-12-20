#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble422.py — assembles data/batch422.json + data/full_lists_archive/batch422_full.json
from the four part drafts (A: 6822-6825, B: 6826-6829, C: 6830-6833, D: 6834-6837).
Modeled on assemble421.py: each record gets shuyukh_full/talamid_full attached;
batch422.json holds the trimmed records (no _full fields); batch422_full.json
holds the full records (full shuyukh/talamid as the box fields).

Composition (survey422.md, verified by the coordinator by direct reads):
entries 6601-6621 = 16 new (6822-6837) + 4 covered (6601 مسروق بن الأجدع <-130,
batch9 record 130 + audit9 line 9; 6605 مسعر بن كدام <-982, batch61 record 982
+ audit61 line 41; 6615 مسكين بن بكير <-1165, batch72 record 1165 + audit72
line 106; 6616 مسلم بن إبراهيم <-1305, batch81 record 1305 + audit81 line 57)
+ 1 deferred by name (6607 مسعود بن الأسود صحابي آخر -> #239: body IW 7139
complete, 600 chars, no «ولهم شيخ آخر» section; no second مسعود in bodies
7134-7155; TK numbering 5907 then 5908 directly, no number between)
+ 0 breaks (bodies IW 7134-7153 all numbered TK 5902-5921 sequential, no
referral/wahm body without a TK number between them; next break still #474).
Coverage: 6,737 deduped records; hits 6609->2010/5820 (sons), 6610->2342/2559/
292/414/6756 (relatives), 6611->2342/292/414/4273 (relatives/son), 6617->3781
(other man), 6620->4507 (son) — all adjudicated by direct read of the prior
record in its main batch file (rule 395); 6602/6603/6604/6606/6608/6612/6613/
6614/6618/6619/6621: 0 hits.
Offsets from live heads: TK = entry-699 for 6601-6606, then -700 from 6608
(6607 has no TK tarjama). IW = TK+1232 throughout. Shamela 454 (6601-6614),
455 (6615-6621).

Coordinator notes (for the audit, NOT assembly blockers — verify422 will check):
- 6831 chain head «رسول الله» vs shuyukh box «النبي محمد»: established book
  pattern, precedent 1881 أسامة بن شريك الثعلبي (batch117: chain
  ['رسول الله', ...], box ['النبي محمد']) — the assemble chain-head check
  treats «رسول الله» ≡ «النبي محمد» at the chain head only; data unchanged.
- 6827 rank «له رؤية» / tabaqa «الطبقة الأولى ـ التابعون»: the rank words
  ARE in Taqrib entry 6609 («له رؤية وله رواية عن بعض الصحابة»); the tabaqa
  wording is not a Taqrib literal (entry states no tabaqa word) — audit to
  confirm the tabaqa judgment from the live body.
- Box death years by book majority (audit to confirm): part B — محمد بن إسحاق
  بن يسار «ت 150 هـ» (record 161 says 151; box majority 150, 68 vs 47);
  مطرف بن طريف «ت 143 هـ» (record 844 says 141; majority 143, 11 vs 4);
  أبو نعيم الفضل بن دكين «ت 219 هـ» (record 80 says 218; majority 219,
  146 vs 79); الربيع بن خثيم «ت 63 هـ» (record 3173 says 61 or 63; boxes
  unanimous 63). Part D — أبو هريرة ت 59 هـ، يحيى بن أبي كثير ت 132 هـ،
  يحيى بن سعيد الأنصاري ت 143 هـ، محمد بن عبد الرحمن بن أبي ذئب
  «ت 158 أو 159 هـ»، أبو بكر الحنفي ت 204 هـ (all majority prior-box values).
- 6827 shaykh «أمه حبيبة بنت شريق»: name from Ibn Abd al-Barr in the body;
  form follows precedents «أمه حفصة بنت عبد الله بن عمر» / «أمه خولة بنت
  القعقاع».
"""

import copy
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

def load(p):
    with open(os.path.join(ROOT, "tmp", "422", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "422", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(6822, 6838)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(6822, 6838)}, set(full_lists)

# keyed by n: (entry, TK, IW, Shamela, IW-offset)
MAP = {
    6822: (6602, 5903, 7135, 454, 1232), 6823: (6603, 5904, 7136, 454, 1232),
    6824: (6604, 5905, 7137, 454, 1232), 6825: (6606, 5907, 7139, 454, 1232),
    6826: (6608, 5908, 7140, 454, 1232), 6827: (6609, 5909, 7141, 454, 1232),
    6828: (6610, 5910, 7142, 454, 1232), 6829: (6611, 5911, 7143, 454, 1232),
    6830: (6612, 5912, 7144, 454, 1232), 6831: (6613, 5913, 7145, 454, 1232),
    6832: (6614, 5914, 7146, 454, 1232), 6833: (6617, 5917, 7149, 455, 1232),
    6834: (6618, 5918, 7150, 455, 1232), 6835: (6619, 5919, 7151, 455, 1232),
    6836: (6620, 5920, 7152, 455, 1232), 6837: (6621, 5921, 7153, 455, 1232),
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
        # (assembler, batch 422): «رسول الله» ≡ «النبي محمد» at the chain head
        # only — established book pattern, precedent 1881 أسامة بن شريك
        # الثعلبي (batch117: chain ['رسول الله', ...], box ['النبي محمد']);
        # the data is unchanged, only the check equates the two forms.
        assert prev in _sh or (prev == "رسول الله" and not _sh) or \
            (prev == "رسول الله" and "النبي محمد" in _sh), (n, "chain head not in shuyukh")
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
    # القائمتان alert is MANDATORY for every narrator (precedent: all 16 in 419/420/421)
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

out = os.path.join(ROOT, "data", "batch422.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch422_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
