#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble460.py — assembles data/batch460.json + data/full_lists_archive/batch460_full.json
from the four part drafts (A: 7430-7433, B: 7434-7437, C: 7438-7441, D: 7442-7445).

Composition (tmp/460/survey460.md, verify460_independent.md §6):
entries 7374-7390 (17 named entries) = 16 new (7430-7445) + 1 covered
(7379 واثلة بن الأسقع <-284, batch 18) + 0 deferred by name. Deferrals
after 460: 259 active, next #262 (unchanged).
Offsets from live heads: TK = entry-720 for 7374-7386, -719 for 7387-7390
(the numbered tarjama 6667 واقد بن عبد الله, with no independent Taqrib
entry, shifts the sequence); IW = TK+1303 throughout; Shamela 503 (7374),
504 (7375-7377), 505 (7378-7390).
One new break in 460: #544 (IW 7976, إحالة واقد/وقدان أبو يعفور -> وقدان
7413, covered <-745); from TK 6673 IW = TK+1304 (461's range).
GATE: do NOT run before batch 459 is closed (data/batch459.json
delivered) — the merge order is 459 before 460 (survey460.md).

FIX 1 (verify460 §10(هـ)/§12 — the only substantive data defect):
7442's second talmid «محمد بن إسحاق بن يسار» is NOT a direct talmid: the
live body IW 7971 names داود بن الحصين alone in «روى عنه», and محمد بن
إسحاق narrates عن داود (the isnad in the same body), not عن واقد
directly; the only support is Ibn Hibban's «روى عنه محمد بن إسحاق»
(quoted verbatim in the jarh field, which STAYS verbatim). On v3.1 §1
and the 2532 precedent he is dropped from 7442's talamid box AND full
list, and the «القائمتان» note is reworded to «1 من الشيوخ و1 من
التلاميذ» with his name removed. Effect: full talamid 152 -> 151
(shuyukh 101). 7442's chain ends at داود بن الحصين, so no chain-end
is broken by the drop.
FIX 2 (verify460 §11 بند 1): 7434's talmid فراس بن خولي الأسدي — the
body says «وقيل: لم يدركه» but full_lists.json carries him thabit. He
is dropped from the boxes, so no rendered arrow is wrong; his status is
corrected to mukhtalaf in the FULL-LISTS ARCHIVE copy only.
FIX 3 (verify460 §11 بند 3 — two nisbas dropped by the parts, wording
taken from the live bodies, no delivered record for either man):
«عتبة بن جبيرة» -> «عتبة بن جبيرة الأنصاري» (7443: box + full list +
«القائمتان»); «يحيى بن عبيد الجهني» -> «يحيى بن عبيد الجهني البصري»
(7441: full list + «القائمتان» — he is dropped from the boxes).
FIX 3b (coordinator adjudication 2026-12-10, applied): 7441's alert
«اسم أبي عيينة عزرة وليس بالبهراني» is patched to carry «البصري» —
the live body IW 7969 says verbatim «ويحيى بن عبيد الجهني البصري ،
وليس بالبهراني», so the draft's short form drops a word al-Mizzi
himself wrote; the alert quotes the body, and FIX 3 already renames
the man to «البصري» in the full list + «القائمتان». Patch: «وقال في
شيخه يحيى بن عبيد الجهني البصري وليس بالبهراني».
FIX 4 (verify460 §5/§12): BREAKS_460.json on disk still carries the
STALE «في الجزء ب» in #525 (it was copied from an older source;
BREAKS_459.json already carries the corrected «في الجزء ج»). Do NOT
edit the file here — the parent corrects it before running. This script
ASSERTS BREAKS_460['525'] carries «في الجزء ج» (and equals the
BREAKS_459 text) so the run fails loudly if the file was not corrected,
and rebuilds every break span from the file (FIX 4b, 458 FIX 2b
pattern), which also carries the correction into the notes.

Coordinator notes (for the audit, NOT assembly blockers):
- Expected audit tallies (verify460_independent §9, recounted from the
  full fields): jarh 12 literal / 2 formulated (7431, 7442) / 2 not
  mentioned (7434, 7445); hadith 5 with text (7430, 7432, 7438, 7444,
  7445) / 1 by topic (7442) / 10 without; deaths 5 numeric (7437: 120,
  7438: 144, 7439: 244, 7440: 152, 7443: 120) / 1 textual (7434: «توفي
  بالرقة») / 10 not mentioned; relations full 101 shuyukh / 151 talamid
  after FIX 1 (boxes 70/70); alerts 92 (A 24, B 22, C 24, D 22).
- Numbering notes carry 89 breaks (#456-#544); history is the canonical
  HISTORY_460 in all 16. Covered clause present in every note (1
  covered, 7379 <-284); deferred clause present in every note (0 new;
  259 active, next #262) — wording varies by part (see PART_CLAUSE).
- 7434 is the only record with النبي محمد as a shaykh (thabit; a
  Sahabi narrating from the Prophet; 458/7410 precedent). No record
  carries رسول الله as a shaykh.
- 7440's death is 152 (live body, عمرو بن علي) vs 122 (Taqrib) — the
  «سنة الوفاة» alert documents both, unresolved by design (verify460
  §10(ج)). 7444's hadith is بنصه from body 6667 (the same man, per
  al-Mizzi's own statement in the live body + the Taqrib bracket —
  verify460 §10(د)).
- Visible-field scan: the only hits are 32 ASCII `"` (2 per numbering
  note) from «من كتاب " الزينة " للنسائي» in break #535 — inherited
  text from BREAKS_459, NOT a tofu defect (`"` is not in the recorded
  tofu set =/#/[/]/:). No correction.
- Tails vary by part: A «والأجسام حية من مسح 459 و460 ونص التقريب حي
  من الشاملة 503 و504»; B/C/D «والأجسام حية من مسح 460 ونص التقريب حي
  من الشاملة 505».
- HISTORY_460.txt stores a newline+space between HISTORY_459 and the
  first new sentence (the file's tail is "\\n ثم في الدفعة 460 ...");
  the canonical build below reproduces the stored file exactly.
"""

import copy
import importlib.util
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: 460 is built only after 459 is closed (merge order).
assert os.path.exists(os.path.join(ROOT, "data", "batch459.json")), \
    "GATE: data/batch459.json missing — 459 must be closed before 460 is assembled"

def load(p):
    with open(os.path.join(ROOT, "tmp", "460", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "460", p, "full_lists.json"), encoding="utf-8") as f:
        fl = json.load(f)
    out = {}
    for k, v in fl.items():
        nd = {}
        for kind in ("shuyukh", "talamid"):
            items = []
            for x in v[kind]:
                assert isinstance(x, dict), (p, k, kind, x, "bare string full-list item")
                items.append(x)
            nd[kind] = items
        out[k] = nd
    return out

records = []
full_lists = {}
part_of = {}
for p in PARTS:
    draft = load(p)
    assert isinstance(draft, list) and len(draft) == 4, (p, len(draft))
    for r in draft:
        part_of[r["n"]] = p
    records.extend(draft)
    fl = load_full(p, draft)
    for k, v in fl.items():
        assert k not in full_lists, f"duplicate full list {k}"
        full_lists[k] = v

records.sort(key=lambda r: r["n"])
assert [r["n"] for r in records] == list(range(7430, 7446)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7430, 7446)}, set(full_lists)

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

def q_note(rec, name="القائمتان"):
    q = [a for a in rec["alerts"] if a["name"] == name]
    assert q, (rec["n"], f"no {name} alert")
    return q[0]

# ---------------------------------------------------------------- FIX 1
# 7442: drop «محمد بن إسحاق بن يسار» from the talamid box AND the full
# list; reword the «القائمتان» note. Jarh stays verbatim (it quotes Ibn
# Hibban, who is the only source for the claim).
r7442 = rec_by_n(7442)
assert [x["name"] for x in r7442["talamid"]] == ["داود بن الحصين", "محمد بن إسحاق بن يسار"], \
    (r7442["talamid"], "7442 talamid box is not the expected 2 names")
assert [x["name"] for x in full_lists["7442"]["talamid"]] == ["داود بن الحصين", "محمد بن إسحاق بن يسار"], \
    "7442 full talamid is not the expected 2 names"
assert r7442["chain"][-1] == "داود بن الحصين", (r7442["chain"], "chain end must be داود, not محمد بن إسحاق")
_old_q = ("القائمتان عند المزي ـ 1 من الشيوخ و2 من التلاميذ ـ فأدرجنا الشيخ جابر بن عبد الله "
          "والتلميذين داود بن الحصين ومحمد بن إسحاق بن يسار بلا قطع والكامل في الأرشيف قبل القطع")
_new_q = ("القائمتان عند المزي ـ 1 من الشيوخ و1 من التلاميذ ـ فأدرجنا الشيخ جابر بن عبد الله "
          "والتلميذ داود بن الحصين بلا قطع والكامل في الأرشيف قبل القطع")
assert q_note(r7442)["note"] == _old_q, (r7442["n"], "7442 القائمتان note is not the expected text")
r7442["talamid"] = [x for x in r7442["talamid"] if x["name"] != "محمد بن إسحاق بن يسار"]
full_lists["7442"]["talamid"] = [x for x in full_lists["7442"]["talamid"]
                                 if x["name"] != "محمد بن إسحاق بن يسار"]
q_note(r7442)["note"] = _new_q
assert len(r7442["talamid"]) == 1 and len(full_lists["7442"]["talamid"]) == 1
assert "محمد بن إسحاق بن يسار" not in [x["name"] for x in r7442["talamid"]]
assert "محمد بن إسحاق بن يسار" not in [x["name"] for x in full_lists["7442"]["talamid"]]
assert "محمد بن إسحاق بن يسار" not in q_note(r7442)["note"]
assert "1 من الشيوخ و1 من التلاميذ" in q_note(r7442)["note"]
assert "محمد بن إسحاق" in r7442["jarh"], "FIX 1 must NOT touch the verbatim jarh quotation"
print("FIX1 7442: محمد بن إسحاق بن يسار dropped from box + full list; القائمتان -> 1/1")

# ---------------------------------------------------------------- FIX 2
# 7434: فراس بن خولي الأسدي thabit -> mukhtalaf in the full-lists
# archive copy (body: «وقيل: لم يدركه»). He is dropped from the boxes,
# so the trimmed output is untouched.
_faras = [x for x in full_lists["7434"]["talamid"] if x["name"] == "فراس بن خولي الأسدي"]
assert len(_faras) == 1 and _faras[0]["status"] == "thabit", (_faras, "فراس must be thabit in the draft full list")
assert "فراس بن خولي الأسدي" not in [x["name"] for x in rec_by_n(7434)["talamid"]], \
    "فراس must be dropped from the 7434 box (else FIX 2 would change a rendered arrow)"
_faras[0]["status"] = "mukhtalaf"
print("FIX2 7434: فراس بن خولي الأسدي thabit -> mukhtalaf (archive full list only)")

# ---------------------------------------------------------------- FIX 3
# Nisbas from the live bodies. 7443: box + full list + «القائمتان».
r7443 = rec_by_n(7443)
assert "عتبة بن جبيرة" in [x["name"] for x in r7443["talamid"]]
assert "عتبة بن جبيرة" in [x["name"] for x in full_lists["7443"]["talamid"]]
assert q_note(r7443)["note"].count("عتبة بن جبيرة") == 1
for x in r7443["talamid"]:
    if x["name"] == "عتبة بن جبيرة":
        x["name"] = "عتبة بن جبيرة الأنصاري"
for x in full_lists["7443"]["talamid"]:
    if x["name"] == "عتبة بن جبيرة":
        x["name"] = "عتبة بن جبيرة الأنصاري"
q_note(r7443)["note"] = q_note(r7443)["note"].replace("عتبة بن جبيرة", "عتبة بن جبيرة الأنصاري")
assert "عتبة بن جبيرة الأنصاري" in [x["name"] for x in r7443["talamid"]]
assert "عتبة بن جبيرة الأنصاري" in [x["name"] for x in full_lists["7443"]["talamid"]]
assert "عتبة بن جبيرة الأنصاري" in q_note(r7443)["note"]
assert "عتبة بن جبيرة" not in q_note(r7443)["note"].replace("عتبة بن جبيرة الأنصاري", "")
print("FIX3 7443: عتبة بن جبيرة -> عتبة بن جبيرة الأنصاري (box + full + القائمتان)")
# 7441: full list + «القائمتان» only (dropped from the boxes).
r7441 = rec_by_n(7441)
assert "يحيى بن عبيد الجهني" in [x["name"] for x in full_lists["7441"]["shuyukh"]]
assert "يحيى بن عبيد الجهني" not in [x["name"] for x in r7441["shuyukh"]], \
    "يحيى بن عبيد الجهني must be dropped from the 7441 box"
assert q_note(r7441)["note"].count("يحيى بن عبيد الجهني") == 1
for x in full_lists["7441"]["shuyukh"]:
    if x["name"] == "يحيى بن عبيد الجهني":
        x["name"] = "يحيى بن عبيد الجهني البصري"
q_note(r7441)["note"] = q_note(r7441)["note"].replace("يحيى بن عبيد الجهني", "يحيى بن عبيد الجهني البصري")
assert "يحيى بن عبيد الجهني البصري" in [x["name"] for x in full_lists["7441"]["shuyukh"]]
assert "يحيى بن عبيد الجهني البصري" in q_note(r7441)["note"]
assert "يحيى بن عبيد الجهني" not in q_note(r7441)["note"].replace("يحيى بن عبيد الجهني البصري", "")
print("FIX3 7441: يحيى بن عبيد الجهني -> يحيى بن عبيد الجهني البصري (full + القائمتان)")
# FIX 3b (coordinator adjudication): 7441's alert quotes al-Mizzi on
# his shaykh — the live body IW 7969 says «يحيى بن عبيد الجهني
# البصري ، وليس بالبهراني», so the alert carries «البصري» too.
for _a in r7441["alerts"]:
    if "اسم أبي عيينة عزرة" in _a["note"]:
        assert "يحيى بن عبيد الجهني وليس بالبهراني" in _a["note"], _a["note"]
        _a["note"] = _a["note"].replace("يحيى بن عبيد الجهني وليس بالبهراني",
                                        "يحيى بن عبيد الجهني البصري وليس بالبهراني")
        print("FIX3b 7441: alert gains البصري (live body IW 7969 verbatim)")
        break
else:
    raise AssertionError("7441 عزرة alert not found")

# HISTORY_460 = HISTORY_459 (stored) + 2 new sentences (TK 6667; break
# #544). The stored file joins them with "\n " after HISTORY_459.
HISTORY_459_STORED = open(os.path.join(ROOT, "tmp", "459", "HISTORY_459.txt"), encoding="utf-8").read().strip()
NEW_SENTENCE_6667 = ("ثم في الدفعة 460 الترجمة 6667 واقد بن عبد الله هو واقد بن محمد بن زيد بن عبد الله "
                     "نسب لجد أبيه بلا مدخل تقريب مستقل فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي "
                     "المدخل ناقص 719 من المدخل 7387")
NEW_SENTENCE_7976 = ("ثم جسم إسلام ويب 7976 إحالة واقد ويقال وقدان أبو يعفور العبدي بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1304 من الترجمة 6673")
HISTORY_460 = HISTORY_459_STORED + "\n " + NEW_SENTENCE_6667 + " " + NEW_SENTENCE_7976
HISTORY_460_STORED = open(os.path.join(ROOT, "tmp", "460", "HISTORY_460.txt"), encoding="utf-8").read().strip()
assert HISTORY_460_STORED == HISTORY_460, "HISTORY_460 file must equal HISTORY_459 + the 2 new sentences"
print("HISTORY_460 stored == canonical (HISTORY_459 + 2 sentences)")

# ---------------------------------------------------------------- FIX 4
# Canonical fracture clauses from BREAKS_460.json directly. #525 MUST
# already read «في الجزء ج» in the file (parent corrects the one word
# before running — the file on disk still says «في الجزء ب», a regression
# from BREAKS_459 which already carries «ج»).
_spec = importlib.util.spec_from_file_location(
    'num460D', os.path.join(ROOT, "tmp", "460", "D", "numbering460.py"))
num460D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num460D)
dist_phrase = num460D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "460", "BREAKS_460.json"), encoding="utf-8"))
_BREAKS_459 = json.load(open(os.path.join(ROOT, "tmp", "459", "BREAKS_459.json"), encoding="utf-8"))
assert len(_BREAKS) == 89 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 544
assert "في الجزء ج" in _BREAKS["525"] and "في الجزء ب" not in _BREAKS["525"], \
    "FIX 4: BREAKS_460['525'] must carry the corrected الجزء ج text — correct the file first (one word)"
assert _BREAKS["525"] == _BREAKS_459["525"], "FIX 4: corrected BREAKS_460['525'] must equal BREAKS_459['525']"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 543} == _BREAKS_459, \
    "BREAKS_460 must extend BREAKS_459 with exactly #544"
assert "مغطى بالراوي 745" in _BREAKS["544"], "BREAKS_460['544'] target must be وقدان <-745"
# «لم يكتب بعد» survives ONLY in #476/#480 (target عبيد الله بن مسلم,
# a later ع-section entry not yet written) and in #520 (target أبو غالب
# في الكنى, not yet written). #544's target is covered (745).
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))))
assert len(FRACTURES) == 89 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 544

def fracture_span(entry):
    parts = []
    for num, iw, text, ba, bb in FRACTURES:
        if entry <= ba:
            ph = dist_phrase('بعد', ba - entry)
        elif entry < bb:
            ph = dist_phrase('قبل', 0)
        else:
            ph = dist_phrase('قبل', entry - bb)
        parts.append('والكسر %d صفحة إسلام ويب %d %s %s بين المدخلين %d و%d'
                     % (num, iw, text, ph, ba, bb))
    return ' '.join(parts)

# Box-order step (458 FIX 6): reorder boxes to al-Mizzi (full-list)
# order where a part ordered them by fame; patch the kept-names
# enumerations in the «القائمتان» note to match (dropped enumerations
# already in order). Runs AFTER FIX 1/FIX 3, so it sees patched names.
for rec in records:
    n = rec["n"]
    fl = full_lists[str(n)]
    for kind in ("shuyukh", "talamid"):
        full_names = [x["name"] for x in fl[kind]]
        box = rec[kind]
        idx = [full_names.index(x["name"]) for x in box]
        if idx != sorted(idx):
            old_names = [x["name"] for x in box]
            box.sort(key=lambda x: full_names.index(x["name"]))
            new_names = [x["name"] for x in box]
            print(f"BOX-ORDER {n} {kind}: box reordered to al-Mizzi order")
            q = [a for a in rec["alerts"] if a["name"] == "القائمتان"]
            assert q, (n, "no القائمتان alert for box-order fix")
            qnote = q[0]["note"]
            old_join, new_join = " و".join(old_names), " و".join(new_names)
            assert qnote.count(old_join) == 1, (n, kind, "kept enumeration not found once")
            q[0]["note"] = qnote.replace(old_join, new_join)
            print(f"BOX-ORDER {n} {kind}: القائمتان kept-names enumeration reordered to match")

# Covered clause (1 covered) + deferred clause (0 new) — wording varies
# by part; the exact clause per part is asserted below.
PART_CLAUSE = {
    "A": ("والمداخل المغطاة في الدفعة 7379 واثلة بن الأسقع مغطى بالراوي 284 "
          "والمداخل المؤجلة بالاسم في الدفعة بلا جديد والمؤجلون الفعالون 259 والتالي 262"),
    "B": ("والمدخل المغطى في الدفعة 7379 واثلة بن الأسقع مغطى بالراوي 284 "
          "ولا مؤجل جديد بالاسم في الدفعة والمؤجلون الفعالون 259 والمؤجل التالي 262"),
    "C": ("والمدخل المغطى في الدفعة 7379 واثلة بن الأسقع مغطى بالراوي 284 "
          "ولا مؤجل جديد بالاسم في الدفعة 460 والمؤجلون الفعّالون 259 والتالي 262"),
    "D": ("والمدخل المغطى في الدفعة 7379 واثلة بن الأسقع مغطى بالراوي 284 "
          "ولا مؤجل جديد بالاسم في الدفعة 460 والمؤجلون الفعالون مئتان وتسعة وخمسون والتالي 262"),
}
# Tails (460): A cites Shamela 503+504, B/C/D cite 505.
PART_TAIL = {
    "A": "والأجسام حية من مسح 459 و460 ونص التقريب حي من الشاملة 503 و504",
    "B": "والأجسام حية من مسح 460 ونص التقريب حي من الشاملة 505",
    "C": "والأجسام حية من مسح 460 ونص التقريب حي من الشاملة 505",
    "D": "والأجسام حية من مسح 460 ونص التقريب حي من الشاملة 505",
}
ORDINAL = {
    7430: "الأول", 7431: "الثاني", 7432: "الثالث", 7433: "الرابع",
    7434: "الخامس", 7435: "السادس", 7436: "السابع", 7437: "الثامن",
    7438: "التاسع", 7439: "العاشر", 7440: "الحادي عشر", 7441: "الثاني عشر",
    7442: "الثالث عشر", 7443: "الرابع عشر", 7444: "الخامس عشر", 7445: "السادس عشر",
}
for rec in records:
    _num = rec["alerts"][0]
    p = part_of[rec["n"]]
    assert PART_TAIL[p] in _num["note"] and _num["note"].endswith(PART_TAIL[p]), \
        (rec["n"], "batch tail missing/wrong")
    assert PART_CLAUSE[p] in _num["note"], (rec["n"], "covered/deferred clause missing")
    assert "هذا هو الجديد %s في الدفعة" % ORDINAL[rec["n"]] in _num["note"], \
        (rec["n"], "ordinal marker wrong")

# Deslash guard (458 FIX 7): the numbering-note tail must carry NO
# slash; '/' is in the visible-field scan's BAD set. All 16 notes
# already use the no-slash tail; the pass below is a guard.
_SLASH_RE = re.compile(r'(\d+)/(\d+)')
def _deslash(note):
    while _SLASH_RE.search(note):
        note = _SLASH_RE.sub(r'\1 و\2', note)
    return note
for rec in records:
    _num = rec["alerts"][0]
    assert _num["name"] == "ترقيم تراجم المزي والتقريب", (rec["n"], _num["name"])
    if "/" in _num["note"]:
        _num["note"] = _deslash(_num["note"])
        print(f"DESLASH {rec['n']}: numbering-note tail deslashed")

# Covered/deferred clauses present in every note (458 FIX 8 pattern).
for rec in records:
    _num = rec["alerts"][0]
    p = part_of[rec["n"]]
    assert PART_CLAUSE[p] in _num["note"], (rec["n"], "covered/deferred clause missing")
    _ci = _num["note"].find(PART_CLAUSE[p]) + len(PART_CLAUSE[p])
    _ni = _num["note"].find("هذا هو الجديد", _ci)
    assert _ni > _ci, (rec["n"], "new-number marker missing after covered clause")
    # Coordinator fix 2026-12-10: the deferred numbers (259 active,
    # next #262) live INSIDE PART_CLAUSE itself, not in the text after
    # it (which is only the narrator's name before «هذا هو الجديد») —
    # so the segment under test must start at the clause, not after it.
    _seg = _num["note"][_num["note"].find(PART_CLAUSE[p]):_ni]
    assert "7379" in _num["note"] and "284" in _num["note"], (rec["n"], "covered entry missing")
    assert ("259" in _seg or "مئتان وتسعة وخمسون" in _seg) and "262" in _seg, \
        (rec["n"], "deferred clause missing/incomplete", _seg)
print("COVERED/DEFERRED: covered clause (7379 <-284) + deferred clause (0 new; 259 active, next #262) in all 16 notes")

# النبي محمد as a shaykh: ONLY 7434 carries him, thabit (a Sahabi who
# narrated from the Prophet; 458/7410 precedent). No record has رسول
# الله as a shaykh.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "رسول الله" not in _names, (rec["n"], _names)
    if rec["n"] == 7434:
        _hits = [x for x in rec["shuyukh"] if x["name"] == "النبي محمد"]
        assert len(_hits) == 1 and _hits[0]["status"] == "thabit", (rec["n"], _hits)
    else:
        assert "النبي محمد" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7430: (7374, 6654, 7957, 503, 720, 1303), 7431: (7375, 6655, 7958, 504, 720, 1303),
    7432: (7376, 6656, 7959, 504, 720, 1303), 7433: (7377, 6657, 7960, 504, 720, 1303),
    7434: (7378, 6658, 7961, 505, 720, 1303), 7435: (7380, 6660, 7963, 505, 720, 1303),
    7436: (7381, 6661, 7964, 505, 720, 1303), 7437: (7382, 6662, 7965, 505, 720, 1303),
    7438: (7383, 6663, 7966, 505, 720, 1303), 7439: (7384, 6664, 7967, 505, 720, 1303),
    7440: (7385, 6665, 7968, 505, 720, 1303), 7441: (7386, 6666, 7969, 505, 720, 1303),
    7442: (7387, 6668, 7971, 505, 719, 1303), 7443: (7388, 6669, 7972, 505, 719, 1303),
    7444: (7389, 6670, 7973, 505, 719, 1303), 7445: (7390, 6671, 7974, 505, 719, 1303),
}

trimmed, full = [], []
for rec0 in records:
    rec = copy.deepcopy(rec0)
    n = rec["n"]
    entry, tk, iw, sh, off = MAP[n][0], MAP[n][1], MAP[n][2], MAP[n][3], MAP[n][4]
    iwoff = MAP[n][5]
    assert rec["gauge"] == 0, (n, "gauge")
    assert len(rec["shuyukh"]) <= 6 and len(rec["talamid"]) <= 6, (n, "box > 6")
    assert len(rec["alerts"]) <= 6, (n, "alerts > 6")
    if len(rec["alerts"]) == 6:
        assert rec["alerts"][-1]["name"] == "وفيات الصناديق", (n, "6th alert must be generic")
    # chain centre is the narrator himself.
    assert rec["chain"][rec["hi"]] == rec["name"], (n, "chain centre")
    # History: the draft history span must be the canonical HISTORY_460.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_460 + " و" or note[s:e].rstrip() == HISTORY_460, (n, "draft history is not canonical HISTORY_460")
    # FIX 4b — rebuild the break span from BREAKS_460.json (canonical
    # cores + distances recomputed for this narrator's entry). This also
    # carries FIX 4 into the notes (#525 «الجزء ج»).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"FIX4b {n}: break span unified to BREAKS_460.json canonical text")
    note = _head + _new_span + _tail
    # FIX 4 assert — the stale «7311 في الجزء ب» must be gone from every note.
    assert "مكتوب بالراوي 7311 في الجزء ب" not in note, (n, "stale #525 الجزء ب survives")
    assert "مكتوب بالراوي 7311 في الجزء ج" in note, (n, "#525 الجزء ج missing")
    # FIX 4c — break clauses in numeric order.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 545)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 545)), (n, "breaks not sorted after FIX 4c")
    num["note"] = note
    # numbering alert: first, contains all five numbers + تساوي, no '=' or '#'
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCE_6667 in note, (n, "no 6667 history sentence")
    assert NEW_SENTENCE_7976 in note, (n, "no #544 history sentence")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 89, (n, note.count("الكسر"))
    # covered clause present; deferred clause present (0 new).
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    # Coordinator fix 2026-12-10 (same as the pre-check above): the
    # deferred numbers live INSIDE the clause, not after it.
    _seg = note[note.find(cov):_ni]
    assert ("259" in _seg or "مئتان وتسعة وخمسون" in _seg) and "262" in _seg, (n, "deferred clause missing", _seg)
    # chain head in shuyukh; chain next in talamid; chain ends in boxes.
    _sh = [x["name"] for x in rec["shuyukh"]]
    _ta = [x["name"] for x in rec["talamid"]]
    if rec["hi"] > 0:
        prev = rec["chain"][rec["hi"] - 1]
        assert prev in _sh or prev == "رسول الله" or prev == "النبي محمد", (n, "chain head not in shuyukh")
    if rec["hi"] < len(rec["chain"]) - 1:
        assert rec["chain"][rec["hi"] + 1] in _ta, (n, "chain next not in talamid")
    _first, _last = rec["chain"][0], rec["chain"][-1]
    assert _first in _sh or _first == "رسول الله" or _first == "النبي محمد" or _first == rec["name"], (n, "chain first not in shuyukh")
    assert _last in _ta or _last == rec["name"] or _last == "رسول الله" or _last == "النبي محمد", (n, "chain last not in talamid")
    for s_ in rec["shuyukh"] + rec["talamid"]:
        assert s_["status"] in ("thabit", "mukhtalaf", "mursal"), (n, s_)
    # full lists from the parts (FIX 1/2/3 already applied above)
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
    nonthabit_dropped = [x for x in drop_sh + drop_ta if dropped_status[x] != "thabit"]
    if nonthabit_dropped:
        print(f"  NOTE {n}: dropped non-thabit (documented): {[(x, dropped_status[x]) for x in nonthabit_dropped]}")
    # القائمتان alert is MANDATORY for every narrator
    q = [a for a in rec["alerts"] if a["name"] == "القائمتان"]
    assert q, (n, "no القائمتان alert")
    qnote = q[0]["note"]
    if len(full_sh) >= 2 and len(full_ta) >= 2:
        assert str(len(full_sh)) in qnote and str(len(full_ta)) in qnote, (n, "counts missing in القائمتان")
    for x in drop_sh + drop_ta:
        assert x in qnote, (n, "dropped name not documented:", x)
    assert not re.search(r"أبا(?![\u0600-\u06FF])", qnote), (n, "أبا in القائمتان")
    # no '=' or '#' anywhere visible except full
    for a in rec["alerts"]:
        for field in ("name", "note"):
            v = a[field]
            assert "=" not in v and "#" not in v and "/" not in v, (n, a["name"], field)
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

# HISTORY_460 identical in all 16 after assembly (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_460 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_460 + " و" or list(spans)[0].rstrip() == HISTORY_460, "history span is not canonical"
print("HISTORY_460 identical in all 16 (HISTORY_459 + 2 sentences)")

out = os.path.join(ROOT, "data", "batch460.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch460_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE460 OK")
