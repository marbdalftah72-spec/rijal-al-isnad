#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble425.py — assembles data/batch425.json + data/full_lists_archive/batch425_full.json
from the four part drafts (A: 6870-6873, B: 6874-6877, C: 6878-6881, D: 6882-6885).
Modeled on assemble424.py: each record gets shuyukh_full/talamid_full attached;
batch425.json holds the trimmed records (no _full fields); batch425_full.json
holds the full records (full shuyukh/talamid as the box fields).

Composition (tmp/425/survey425.md, coordinator-verified by direct reads):
entries 6663-6682 = 16 new (6870-6885) + 3 covered (6666 مسلمة بن مخلد <-493,
batch31 record 493 + audit31 line 28; 6672 المسور بن مخرمة <-485, batch30
record 485 + audit30 line 25; 6675 المسيب بن رافع <-710, batch44 record 710
+ audit44 line 79) + 1 deferred by name (6671 المسور بن عبد الملك -> #243:
no TK tarjama at all — after TK 5966 (IW 7210) comes TK 5967 (IW 7211)
directly; Taqrib itself says «ولم يذكره المزي»; «عبد الملك بن سعيد» /
«المسور بن عبد الملك» / «سعيد بن يربوع» search over all 43 live bodies: 0)
+ 0 breaks (all IW 7203-7221 are numbered tarjamas 5959-5977; next break #485
is IW 7224, entry 6685, in batch 426's range). The 424 boundary estimate was
wrong on the three covered entries (its coverage stopped at 6664 — rule-403
breach, recorded in survey425.md); the 16th new is 6682 مشمعل بن ملحان
<-6885, not 6679. Coverage: 6,785 deduped records; hits adjudicated by direct
read of the prior record in its main batch file (rule 395) — see survey425.md.
6682 is a NEW tamyiz entry with an independent numbered TK tarjama (5977 —
the 6804 precedent); 6671's deferral shifts TK offset to -705 from 6672.
Offsets from live heads: TK = entry-704 for 6663-6670, then -705 from 6672
(6671 has no TK tarjama). IW = TK+1232+12 = TK+1244 throughout. Shamela 457
(6663-6665), 458 (6666-6681), 459 (6682).

Coordinator notes (for the audit, NOT assembly blockers — verify425 will check):
- 6870: 1+1 relations; jarh Ibn Hibban alone (formulated); hadith by subject
  (Umayr's thousand prostrations); no death anywhere.
- 6871: son's box name «عبد الله بن مسلمة القعنبي» (book-dominant form, 59
  boxes) vs body «عبد الله بن مسلمة» — same form in full list, so the
  assemble order check passes literally.
- 6872: conflicting jarh (Ibn Ma'in «ليس حديثه بشيء» vs Abu Dawud «أحاديثه
  مستقيمة» + Abu Hatim); the «إياكم والزنج» hadith in full from the body.
- 6873: 4+14 -> 4+6 (largest trim of the batch); IW head symbol (ص) vs
  Taqrib «س» — Taqrib governs, head anomaly in its own alert; tabaqa «من
  كبار التاسعة».
- 6874: sole shaykh his grandfather Abd al-Rahman ibn Awf MURSAL (body +
  Taqrib both say so); hadith text with al-Nasa'i's «مرسل وليس بثابت»;
  death 107.
- 6875: «أحد المجاهيل» is the body's own wording; hadith by subject only
  (body gives only its opening + «.... الحديث»).
- 6876: 6+7 -> 6+6 (dropped Abu Bakr ibn Abd Allah ibn Abi Sabra, least
  famous); death 138 («قال غيره» in the body vs Taqrib 38); «بخ كن» in scope.
- 6877: Sahabi -> tabaqa الأولى (6865 precedent); hadith in full with the
  high-isnad note.
- 6878: Ibn Lahi'a's trade anecdote is history, not jarh (jarh «غير مذكور»);
  rank «له ولأبيه صحبة» as in 485.
- 6879: «ولم يسمياه» alert (Abu Dawud + al-Nasa'i narrated from him in
  Musnad Ali without naming him); shaykh is his father alone («عن أبيه، عن
  علي» = one shaykh).
- 6880: death by killing in 65 (Abu Hatim's report); hadith by subject
  («.... الحديث» in the body).
- 6881: the two-Mashash dispute (al-Bukhari: two men; Abu Hatim: one man);
  full jarh (Ibn Ma'in «ثقة» x2, Abu Hatim «صدوق صالح الحديث» + «ثقة»,
  Abu Zur'a «ليس به بأس»); raw HTML confirms the talamid list is complete
  (2 only — the trailing comma is punctuation).
- 6882: 3+7 -> 3+6 (dropped Khalid ibn Ubayd al-Ma'afiri); death 128 from
  Taqrib vs Ibn Yunus «قريبا من سنة عشرين ومائة» (~120) — documented.
- 6883: the long Abu Dharr hadith in full (981 chars); the body carries one
  corrupt byte (U+FFFD) in the second «أعلم» — written sound as it occurs
  sound twice in the same hadith; draft.json verified U+FFFD-free.
- 6884: Ibn Ma'in's «المشمعل بن ملحان صالح إلا أن ابن إياس أوثق منه كثيرا»
  is 6885's jarh, NOT 6884's (tamyiz alert in both); 6884's jarh is Abu
  Dawud «ثقة» + Ibn Hibban; the body's last sentence is truncated IN THE
  SOURCE («وأما بن ملحان الذي ذكره يحيى بن معين فهو .») — documented, not
  completed; no hadith text («قد كتبناه في ترجمة رافع بن عمرو المزني»).
- 6885: tamyiz; 10+7 -> 6+6; the shuyukh/talamid boundary has no «روى عنه»
  marker in the body — fixed from the vocalized copy's case endings
  (shuyukh genitive after «يروي عن», talamid nominative from «أبو العوام»);
  jarh Ibn Ma'in «ما أرى كان به بأس» + al-Daraqutni «ضعيف» + Ibn Hibban
  «ذكرناه للتمييز بينهما».
- ALERTS: 6884 and 6885 carry 6 alerts (the 6th is the generic «وفيات
  الصناديق» boilerplate, last — the 381/382 convention: specific first,
  generic last, so the render [:5] cap hides only boilerplate). All others
  carry <= 5. The assemble assert is therefore <= 6.
- Numbering notes carry 29 breaks (#456-#484); arwords extended to 299
  in tmp/425/numbering.py (survey note: the audit_checks425.py arnum()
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
    with open(os.path.join(ROOT, "tmp", "425", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "425", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(6870, 6886)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(6870, 6886)}, set(full_lists)

# keyed by n: (entry, TK, IW, Shamela, IW-offset)
MAP = {
    6870: (6663, 5959, 7203, 457, 1244), 6871: (6664, 5960, 7204, 457, 1244),
    6872: (6665, 5961, 7205, 457, 1244), 6873: (6667, 5963, 7207, 458, 1244),
    6874: (6668, 5964, 7208, 458, 1244), 6875: (6669, 5965, 7209, 458, 1244),
    6876: (6670, 5966, 7210, 458, 1244), 6877: (6673, 5968, 7212, 458, 1244),
    6878: (6674, 5969, 7213, 458, 1244), 6879: (6676, 5971, 7215, 458, 1244),
    6880: (6677, 5972, 7216, 458, 1244), 6881: (6678, 5973, 7217, 458, 1244),
    6882: (6679, 5974, 7218, 458, 1244), 6883: (6680, 5975, 7219, 458, 1244),
    6884: (6681, 5976, 7220, 458, 1244), 6885: (6682, 5977, 7221, 459, 1244),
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

out = os.path.join(ROOT, "data", "batch425.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch425_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE425 OK")
