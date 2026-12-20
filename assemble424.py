#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble424.py — assembles data/batch424.json + data/full_lists_archive/batch424_full.json
from the four part drafts (A: 6854-6857, B: 6858-6861, C: 6862-6865, D: 6866-6869).
Modeled on assemble423.py: each record gets shuyukh_full/talamid_full attached;
batch424.json holds the trimmed records (no _full fields); batch424_full.json
holds the full records (full shuyukh/talamid as the box fields).

Composition (tmp/424/survey424.md, coordinator-verified by direct reads):
entries 6643-6662 = 16 new (6854-6869) + 3 covered (6652 مسلم بن يسار
البصري <-654, batch41 record 654 + audit41 line 13; 6653 مسلم بن يسار
المصري <-655, batch41 record 655 + audit41 line 20; 6654 مسلم بن يسار
الجهني <-656, batch41 record 656 + audit41 line 27) + 1 deferred by name
(6658 مسلم أبو عبد الله الخزاعي -> #242: no TK tarjama at all — after TK
5954 (IW 7193) comes TK 5955 (IW 7199) directly, with only the five referral
bodies 7194-7198 between; «حرس معاوية» search over all 34 live bodies: 0)
+ 6 breaks (#479 IW 7186 referral مسلم بن يزيد -> 6649 <-6860; #480 IW 7194
referral مسلم القرشي -> عبيد الله بن مسلم, later entry; #481 IW 7195
referral مسلم الأعور -> 6641 <-6852; #482 IW 7196 referral مسلم البطين ->
6638 <-6849; #483 IW 7197 referral مسلم القري -> 6643 <-6854; #484 IW 7198
referral مسلم أبي العلانية -> kunya section). The 423 estimate's break #479
candidate (the «مسلم ابن مهران أبو المثنى» referral at the tail of Shamela
456) is NOT a break: it has no IW body; its content sits inside body 7177.
Coverage: 6,753 deduped records; hits adjudicated by direct read of the prior
record in its main batch file (rule 395) — see survey424.md. 6644/6645/6651
are NEW tamyiz entries with independent numbered TK tarjamas (5942, 5942 (ب),
5948 — the 6804 precedent); 6644 and 6645 SHARE TK number 5942.
Offsets from live heads: TK = entry-702 for 6643-6644, then -703 from 6645
(6644 and 6645 share TK 5942), then -704 from 6659 (6658 has no TK tarjama).
IW = TK+1237 for 6643-6644, +1238 from 6645, +1239 from 6651 (break #479),
+1244 from 6659 (breaks #480-#484). Shamela 456 (6643-6648), 457 (6649-6662).

Coordinator notes (for the audit, NOT assembly blockers — verify424 will check):
- 6854: mawla dispute («مولى بني ضبة / مولى بني فزارة / المازني العرياني /
  ويقال إنهما اثنان») + break #483 targets him; 7 shuyukh -> 6 (dropped
  طلق بن خشاف البكري, least famous).
- 6855/6856: tamyiz pair sharing TK 5942; 6856's shaykh «عائشة أم المؤمنين»
  (book-dominant form); 6855's shaykh «مخراق» is the father by name.
- 6858: brotherhood dispute (Abu Hatim: three brothers, Muslim أعلاهم;
  Ibn Sa'd: ليس بأخيهما) + Ibn Sa'd's 5th-tabaqa placement vs Taqrib's 4th.
- 6859: kunya أبو عبيد الله from the body (Taqrib: أبو عبد الله [أبو عبيد
  الله]); القاسم أبو عبد الرحمن kept in the talamid boxes despite «وهو من
  أقرانه» (he is in روى عنه), with its own alert.
- 6860: العباس بن ذريح and عياش العامري marked mukhtalaf («على خلاف فيه»);
  break #479 targets him; no separate «هدف الكسر» alert (6834 precedent).
- 6863: «أمه» is an unnamed thabit shaykh box (6842 precedent); son
  الحسن بن مسلم بن يناق is record 2668 (own alert).
- 6864: record name from Taqrib («مسلم غير منسوب») though the TK body calls
  him «مسلم والد الفضيل بن مسلم» (own alert); «بخ» alone in scope per the
  2026-11-24 ruling.
- 6865: Sahabi -> tabaqa الأولى (6838 precedent); distinguished from the
  OTHER مسلم القرشي, father of عبيد الله بن مسلم (referral IW 7194, #480).
- 6866: «مسلمة العدل غيره» — al-Mizzi rules Ibn Abi Hatim more correct, so
  الطاطري does NOT enter the boxes.
- 6867: two kunyas (أبو سعيد وأبو الأصبغ); death reconciles خليفة 120 vs
  محمد بن عائذ 121 vs التقريب (عشرين أو بعدها); full carries Taqrib-verbatim
  bracket [وكان يلقب الجرادة الصفراء].
- 6868: kept قيس بن حفص الدارمي over الحسن بن قزعة; alert on his داود بن أبي
  هند narrations (مناكير vs حسانا).
- 6869: «قلب الأسانيد» alert; 35+21 -> 6+6 (largest trim of the batch).
- ALERTS: 6858 and 6859 carry 6 alerts (the 6th is the generic «وفيات
  الصناديق» boilerplate, last — the 381/382 convention: specific first,
  generic last, so the render [:5] cap hides only boilerplate). All others
  carry <= 5. The assemble assert is therefore <= 6.
- Numbering notes carry 29 breaks (#456-#484); arwords extended to 299
  in tmp/424/numbering.py (survey note: the audit_checks424.py arnum()
  must be extended the same way or the distance-phrase check fails).
"""

import copy
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

def load(p):
    with open(os.path.join(ROOT, "tmp", "424", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "424", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(6854, 6870)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(6854, 6870)}, set(full_lists)

# keyed by n: (entry, TK, IW, Shamela, IW-offset)
MAP = {
    6854: (6643, 5941, 7178, 456, 1237), 6855: (6644, 5942, 7179, 456, 1237),
    6856: (6645, 5942, 7180, 456, 1238), 6857: (6646, 5943, 7181, 456, 1238),
    6858: (6647, 5944, 7182, 456, 1238), 6859: (6648, 5945, 7183, 456, 1238),
    6860: (6649, 5946, 7184, 457, 1238), 6861: (6650, 5947, 7185, 457, 1238),
    6862: (6651, 5948, 7187, 457, 1239), 6863: (6655, 5952, 7191, 457, 1239),
    6864: (6656, 5953, 7192, 457, 1239), 6865: (6657, 5954, 7193, 457, 1239),
    6866: (6659, 5955, 7199, 457, 1244), 6867: (6660, 5956, 7200, 457, 1244),
    6868: (6661, 5957, 7201, 457, 1244), 6869: (6662, 5958, 7202, 457, 1244),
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
    assert note.count("الكسر") == 29, (n, note.count("الكسر"))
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

out = os.path.join(ROOT, "data", "batch424.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch424_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE424 OK")
