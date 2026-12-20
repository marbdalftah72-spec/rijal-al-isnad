#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble430.py — assembles data/batch430.json + data/full_lists_archive/batch430_full.json
from the four part drafts (A: 6950-6953, B: 6954-6957, C: 6958-6961, D: 6962-6965).

Composition (tmp/430/survey430.md, coordinator-verified by direct reads):
entries 6775-6794 = 16 new (6950-6965) + 3 covered (6777 معبد بن خالد
الجهني القدري <-572, batch36 record 572 + audit36 line 50 «التقريب 6777»;
6785 معتمر بن سليمان <-1130, batch70 record 1130 + audit70 line 92
«التقريب 6785»; 6790 المعرور بن سويد <-565, batch35 record 565 +
audit35 line 99 «التقريب 6790») + 1 deferred by name (6776 معبد بن خالد
الجهني الصحابي — #247, no TK tarjama at all, per survey 429) + 0 new
breaks in range (next break #496 not yet seen; IW 7335-7360 all numbered
TK 6083-6108). The 429 boundary estimate is confirmed exactly.
Offsets from live heads: TK = entry-704 for 6775, then -706 from 6778
(entries 6776+6777 have no numbered TK tarjama in sequence), then -705
from 6785 (TK 6079 displaced body consumed); IW = TK+1252 throughout.
Shamela 465 (6773-6787), 466 (6788-6802).

Numbering: HISTORY identical across all 16 notes (verified); fracture
bodies identical after normalising per-narrator distance phrases (the
#495 clause distance legitimately varies: 6950 nine entries before
6784, 6956 one, 6957 immediately after, 6958+ before). Part A
numbering.py carries MAP for all 16; the four parts' HISTORY_430 =
HISTORY_429 verbatim (per survey technical note). No unification
regeneration needed — the assembler asserts the 40-fracture count and
the history marker in every note.

6956 SPECIAL CASES (documented, precedents 6779/6932): body IW 7329 has
no «روى عن/روى عنه» lists at all, so 0+0 boxes, chain outside boxes
(رسول الله <- معبد <- النعمان <- عبد الرحمن), no «وفيات الصناديق»
alert; jarh غير مذكور (Ibn Ma'in's «هو حديث منكر» refers to the hadith,
not the man — explicit alert). The assembler exempts 6956 from the
chain-in-box asserts and the last-alert assert.

Coordinator notes (for the audit, NOT assembly blockers — verify430 will check):
- 6950: 1+1; jarh غير مذكور; hadith بلا نص; no death; tamyiz.
- 6951: 1+3; jarh ملفوظ متعارض; hadith بلا نص; no death.
- 6952: 2+2; jarh مصوغ (Ibn Hibban alone); hadith بلا نص; death «مات على رأس المائة».
- 6953: 1+1; jarh مصوغ; hadith بموضوعه (فضل الرباط); no death.
- 6954: 4+8 -> 4+6; jarh مصوغ; hadith بنصه (الجنازة); no death; IW body
  isnad slip «معد بن كعب» corrected to معبد with an alert.
- 6955: 1+1; jarh مصوغ; hadith بنصه (الوضوء الطويل); no death.
- 6956: 0+0; jarh غير مذكور; hadith بنصه (الإثمد); no death; see above.
- 6957: 5+9 -> 5+6; jarh ملفوظ; hadith بنصه (الشفاعة); no death.
- 6958: 1+2; jarh غير مذكور; hadith بنصه; no death; «مد» alone in scope.
- 6959: 4+5; jarh ملفوظ; hadith بلا نص; no death.
- 6960: 7+9 -> 6+6; jarh ملفوظ; hadith بلا نص; no death.
- 6961: 11+19 -> 6+6; jarh ملفوظ; hadith بلا نص; no death.
- 6962: 5+18 -> 5+6; jarh ملفوظ متعارض; hadith بنصه (حديثان); no death.
- 6963: 1+1; jarh غير مذكور; hadith بموضوعه (تفسير الميسر); no death; «بخ» alone.
- 6964: 4+6; jarh مصوغ; hadith بنصه (ثلاثة أحاديث); death 50 تقريبا vs قبل 150.
- 6965: 1+20 -> 1+6; jarh ملفوظ; hadith بموضوعه (فضل صلاة الجماعة، فيه نظر);
  death textual no year (عاش 130 سنة أو أزيد).
- ALERTS: no narrator has 6 alerts (max 5), so the 381/382 ordering
  convention is vacuous here. The assemble assert is <= 6.
- Numbering notes carry 40 breaks (#456-#495); arwords extended to 380
  in tmp/430/numbering.py (the audit_checks430.py arnum() must be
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
    with open(os.path.join(ROOT, "tmp", "430", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "430", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(6950, 6966)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(6950, 6966)}, set(full_lists)

# keyed by n: (entry, TK, IW, Shamela, IW-offset); TK None for no record (none in 429)
MAP = {
    6950: (6775, 6071, 7323, 465, 1252), 6951: (6778, 6072, 7324, 465, 1252),
    6952: (6779, 6073, 7325, 465, 1252), 6953: (6780, 6074, 7326, 465, 1252),
    6954: (6781, 6075, 7327, 465, 1252), 6955: (6782, 6076, 7328, 465, 1252),
    6956: (6783, 6077, 7329, 465, 1252), 6957: (6784, 6078, 7330, 465, 1252),
    6958: (6786, 6081, 7333, 465, 1252), 6959: (6787, 6082, 7334, 465, 1252),
    6960: (6788, 6083, 7335, 466, 1252), 6961: (6789, 6084, 7336, 466, 1252),
    6962: (6791, 6086, 7338, 466, 1252), 6963: (6792, 6087, 7339, 466, 1252),
    6964: (6793, 6088, 7340, 466, 1252), 6965: (6794, 6089, 7341, 466, 1252),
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
    # EXEMPT 6956: CHAIN-OUTSIDE-BOX (body IW 7329 has no lists at all;
    # chain رسول الله <- معبد <- النعمان <- عبد الرحمن, precedent 6779/6932)
    _sh = [x["name"] for x in rec["shuyukh"]]
    _ta = [x["name"] for x in rec["talamid"]]
    if n != 6956:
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
    # last alert is وفيات الصناديق (EXEMPT 6956: no boxes, no such alert — precedent 6779)
    if n != 6956:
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

out = os.path.join(ROOT, "data", "batch430.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch430_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE430 OK")
