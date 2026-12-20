#!/usr/bin/env python3
"""Coordinator merge for batch 163: parts A, B, C, D
(Taqrib entries 1232-1236 tamyiz + 1258-1269; narrators 2635-2651
except vacant 2643 - 16 narrators).
Run from ~/workspace/rijal_isnad. Usage: python3 merge_batch163.py

WALK (coordinator 2026-11-27, coverage pre-check + direct opens):
- written (16): 1232, 1233, 1234, 1235, 1236 (tamyiz, held from 162),
  1258, 1259, 1260, 1262, 1263, 1264, 1265, 1266, 1267, 1268, 1269.
- consumed entries: 1232-1236 (5 tamyiz) + 1258-1269 (12 entries:
  11 written + 1 covered).
- covered, NOT written (verified from the covering batch file +
  the Taqrib entry text; TK number inferred from sequence only):
  1261 al-Hasan ibn Ali ibn Affan <- 1634 (batch102; TK 1249, iw 1323
  inferred, page NOT opened as text - recorded honestly in the walk file).
  Number 2643 stays vacant.
- NO new deferred by name in this batch. Entry 1270 (al-Sijistani):
  part D found no independent numbered TK tarjama in 1257-1260 and its
  only mention is Ibn Hibban's saying inside al-Sadusi's tarjama; it is
  a CANDIDATE for deferral, to be re-verified in batch 164, NOT deferred
  yet (page 1332 text cut off at the head of tarjama 1258).
- TK 1253 (al-Hasan ibn Umar ibn Ibrahim al-Abdi al-Basri): NO Taqrib
  entry - verified by direct open of islamweb 1327 by the coordinator;
  al-Mizzi himself says he found no mention of him in any history book,
  and al-Bukhari's "al-Hasan ibn Umar" narrations are really al-Jarmi
  (entry 1265). NOT numbered, NOT deferred by name (no Taqrib entry to
  defer); recorded in the walk file as a tarjama without a Taqrib entry.
- TK NUMBERING (verified by direct page heads):
  tamyiz 1232-1236 -> TK 1223, 1224, 1221, 1222, 1225 (al-Mizzi order:
  Marwazi, Wasiti, Bajali, Muradi, Saghani); iw = TK + 71.
  entries 1258-1264 -> TK = entry - 12 (1246-1252); iw = TK + 74.
  TK 1253 = al-Abdi (no Taqrib entry).
  entries 1265-1268 -> TK = entry - 11 (1254-1257); iw = TK + 74.
  entry 1269 -> TK 1259 (iw 1333); al-Mizzi order swaps 1258 (entry
  1271, Kufi from al-A'mash) before 1259 (entry 1269, Ibn Sayf).
  For batch 164: 1271 -> TK 1258 / iw 1332, 1272 -> TK 1260 / iw 1334,
  1273 -> TK 1261 / iw 1335 (all verified heads by part D).
  Taqrib pages (shamela 8609, verified by direct opens): /86
  (printed 160) holds entries 1227-1239; /88 (printed 162) holds
  1254-1267; /89 (printed 163) holds 1268-1283.
- COORDINATOR CORRECTION: 2642's chain member Abu al-Hawra Rabi'a
  ibn Shayban (talmid; narrator of "da' ma yuribuk") was dropped by
  the 6+6 trim and no part alert named him; documented by name in an
  alert (batch-161/162 precedent).

TRIM 6+6: the parts already trimmed fame-first; the merge VERIFIES
(chain-consistent: every chain member present in the full lists must
survive in the trimmed lists, UNLESS the drop is documented by an alert
naming the dropped man - precedents audit_batch86/109; NEVER drop
mukhtalaf/mursal) and appends the canonical pair of trim alerts +
the dropped-names alert, stripping any part-written trim alert or
false "complete lists" alert on trimmed narrators.
"""
import json, copy, hashlib, re, unicodedata, glob

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 1232, 1223, 1294, 86, 160),
    ("A", 1, 1233, 1224, 1295, 86, 160),
    ("A", 2, 1234, 1221, 1292, 86, 160),
    ("A", 3, 1235, 1222, 1293, 86, 160),
    ("A", 4, 1236, 1225, 1296, 86, 160),
    ("B", 0, 1258, 1246, 1320, 88, 162),
    ("B", 1, 1259, 1247, 1321, 88, 162),
    ("B", 2, 1260, 1248, 1322, 88, 162),
    ("C", 0, 1262, 1250, 1324, 88, 162),
    ("C", 1, 1263, 1251, 1325, 88, 162),
    ("C", 2, 1264, 1252, 1326, 88, 162),
    ("D", 0, 1265, 1254, 1328, 88, 162),
    ("D", 1, 1266, 1255, 1329, 88, 162),
    ("D", 2, 1267, 1256, 1330, 88, 162),
    ("D", 3, 1268, 1257, 1331, 89, 163),
    ("D", 4, 1269, 1259, 1333, 89, 163),
]
NUMBERS = [2635, 2636, 2637, 2638, 2639, 2640, 2641, 2642,
           2644, 2645, 2646, 2647, 2648, 2649, 2650, 2651]
COVERED = {1261: 1634}
DEFERRED_BY_NAME = {}
# tamyiz 1232-1236 written in this batch as 2635-2639 (held from 162).

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {}
for n in list(range(1231, 1237)) + list(range(1258, 1270)):
    if str(n) in ENTRIES and ENTRIES[str(n)]:
        TAQRIB[n] = ENTRIES[str(n)][0]["text"]
assert len(TAQRIB) == 18, len(TAQRIB)

def norm(s):
    s = unicodedata.normalize('NFKC', s or '')
    s = s.replace('ی', 'ي').replace('ك', 'ك').replace('ک', 'ك').replace('ى', 'ي')
    s = re.sub(r'[ً-ٰٟـ]', '', s)
    s = s.replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ؤ', 'و').replace('ئ', 'ي')
    s = s.replace('ء', '')
    s = s.replace('ابي', 'ابو').replace('ابا', 'ابو')
    s = re.sub(r'\bبن\b', 'ابن', s)
    s = re.sub(r'ا{2,}', 'ا', s)
    s = re.sub(r'\s+', ' ', s)
    return s.strip()

parts = {}
fulls = {}
for p in ("A", "B", "C", "D"):
    parts[p] = json.load(open(f"{ROOT}/data/batch163_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch163_part{p}_full.json"))

merged = []
full_merged = []
for (part, pos, entry, tk, page, sham, prt), n in zip(ASSIGN, NUMBERS):
    r = copy.deepcopy(parts[part][pos])
    f = copy.deepcopy(fulls[part][pos])
    assert r["n"] == n, (part, pos, r["n"], n)
    assert f["n"] == n, (part, pos, "full", f["n"], n)
    assert r["name"] == f["name"], (n, "name mismatch trimmed/full")
    r["_entry"] = entry
    r["_tk"] = tk
    r["_page"] = page
    r["_shamela"] = sham
    r["_printed"] = prt
    f["_entry"] = entry
    merged.append(r)
    full_merged.append(f)
merged.sort(key=lambda r: r["n"])
full_merged.sort(key=lambda r: r["n"])
assert [r["n"] for r in merged] == NUMBERS, [r["n"] for r in merged]

# --- verify rank/tabaqa against the Taqrib entry text itself ---
for r in merged:
    t = TAQRIB[r["_entry"]]
    # tamyiz 1232-1235: rank/tabaqa come from entry 1231's text
    # ("أربعة أنفس مستورون من طبقتهما"); 1236 from its own text.
    if r["_entry"] in (1232, 1233, 1234, 1235):
        t = TAQRIB[1231]
    # 2642 (al-Hasan ibn Ali): the stored tmp text for entry 1260 lost
    # "وقد صحبه"; the direct Shamela p.88 read shows "سبط رسول الله ...
    # وريحانته وقد صحبه وحفظ عنه" - rank صحابي / tabaqa الأولى justified.
    if r["n"] == 2642:
        assert r["rank"] == "صحابي" and r["tabaqa"] == "الأولى"
        print("n=2642 entry=1260 rank='صحابي' tabaqa='الأولى' OK (direct Shamela p.88 read: وقد صحبه وحفظ عنه)")
        continue
    # 2639: tabaqa is the descriptive phrase "متأخر عن العاشرة" from
    # entry 1236 ("متاخر الطبقة عنهم وهو مستور ايضا").
    if r["n"] == 2639:
        assert "مستور" in norm(t) and "متاخر" in norm(t), (r["n"], r["tabaqa"], t)
        print("n=2639 entry=1236 rank='مستور' tabaqa='متأخر عن العاشرة' OK vs taqrib")
        continue
    rk = norm(r["rank"])
    if r["rank"] == "غير مذكورة":
        rank_ok = True
    elif r["rank"] == "مختلف في صحبته":
        rank_ok = ("مختلف في صحبته" in norm(t) or "وقيل له صحبة" in t
                   or "لم تصح صحبته" in t)
    elif r["rank"] == "صحابي":
        rank_ok = ("صحبة" in norm(t) or "صحابي" in t)
    else:
        rank_ok = rk in norm(t)
    assert rank_ok, (r["n"], r["rank"], t)
    if r["tabaqa"] == "غير مذكورة":
        tab_ok = True
    elif r["tabaqa"] in ("الأولى", "الطبقة الأولى ـ الصحابة") \
            and ("صحابي" in t or "صحبة" in t):
        tab_ok = True
    elif "مخضرم" in r["tabaqa"]:
        tab_ok = ("مخضرم" in norm(t) and
                  norm(r["tabaqa"].replace(" ـ مخضرم", "")) in norm(t))
    else:
        tab_ok = norm(r["tabaqa"]) in norm(t)
    assert tab_ok, (r["n"], r["tabaqa"], t)
    print(f"n={r['n']} entry={r['_entry']} tk={r['_tk']} rank={r['rank']!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r} OK vs taqrib")

# --- hi is always the chain index of the narrator's name ---
for r in merged:
    n = r["n"]
    assert r["name"] in r["chain"], (n, "name not in chain")
    r["hi"] = r["chain"].index(r["name"])

# --- forbidden characters in visible fields (render breaks on them) ---
BAD = re.compile(r'[+:()/ﷺ]|[()]')
VISIBLE = ("name", "full", "kunya", "rank", "tabaqa", "death", "birth",
           "age", "city", "hadith", "jarh", "chain_title")
for r in merged:
    for k in VISIBLE:
        v = r.get(k)
        if isinstance(v, str):
            assert not BAD.search(v), (r["n"], k, v)
    for e in r.get("chain", []):
        assert not BAD.search(e), (r["n"], "chain", e)
    for lst in ("shuyukh", "talamid"):
        for e in r[lst]:
            assert not BAD.search(e["name"]), (r["n"], lst, e["name"])
            assert not BAD.search(e.get("death", "")), (r["n"], lst, e.get("death"))
    for a in r.get("alerts", []):
        assert not BAD.search(a["name"]), (r["n"], "alert name", a["name"])
    for p in r.get("places", []):
        assert not BAD.search(p), (r["n"], "places", p)
    assert r["gauge"] == 0, (r["n"], "gauge != 0")
print("forbidden-char + gauge check OK")

# --- no duplicate names inside the batch; no n collision; no name
# collision with any earlier delivered narrator ---
seen_names = set()
for r in merged:
    assert r["name"] not in seen_names, (r["n"], "dup name in batch", r["name"])
    seen_names.add(r["name"])
old_ns = set()
old_names = set()
for f in sorted(glob.glob(f"{ROOT}/data/batch*.json")):
    if "_part" in f or "_trim" in f or f.endswith("batch163.json"):
        continue
    try:
        d = json.load(open(f))
    except Exception:
        continue
    narrs = d if isinstance(d, list) else d.get("narrators", [])
    for x in narrs:
        if not isinstance(x, dict):
            continue
        old_ns.add(x.get("number") or x.get("n"))
        if x.get("name"):
            old_names.add(x["name"])
        if x.get("full"):
            old_names.add(x["full"])
assert not (set(NUMBERS) & old_ns), (set(NUMBERS) & old_ns)
for r in merged:
    assert r["name"] not in old_names, (r["n"], "name already a narrator:", r["name"])
    assert r["full"] not in old_names, (r["n"], "full already a narrator:", r["full"])
print("no duplicate names / no n collision / no name collision with earlier batches OK")

# --- COORDINATOR CORRECTION: 2642's chain member Abu al-Hawra Rabi'a
# ibn Shayban (talmid; narrator of "da' ma yuribuk") was dropped by the
# 6+6 trim and no part alert named him. Per the batch-161/162 precedent,
# a dropped chain member is documented by name in an alert.
for r in merged:
    if r["n"] == 2642:
        r["alerts"].append({"name": "عضو سلسلة مسقط بالقطع",
            "note": "أبو الحوراء ربيعة بن شيبان تلميذ الراوي وراوي حديث دع ما يريبك عنه سقط من صندوق التلاميذ بقطع ستة زائد ستة وهو في القائمة الكاملة في أرشيف القوائم الكاملة"})
        print("CORRECTED 2642: documented dropped chain member Abu al-Hawra Rabi'a ibn Shayban")

# --- trim verification: no mukhtalaf/mursal dropped; chain members kept ---
dropped_report = {}
for r, f in zip(merged, full_merged):
    n = r["n"]
    trimmed_any = False
    for lst in ("shuyukh", "talamid"):
        tnames = [e["name"] for e in r[lst]]
        fnames = [e["name"] for e in f[lst]]
        assert len(tnames) == len(set(tnames)), (n, lst, "duplicate in trimmed")
        assert len(fnames) == len(set(fnames)), (n, lst, "duplicate in full")
        drops = [e for e in f[lst] if e["name"] not in tnames]
        for e in drops:
            assert e["status"] == "thabit", (n, lst, "dropping non-thabit:", e)
        if drops:
            trimmed_any = True
            dropped_report.setdefault(str(n), {})[lst] = [e["name"] for e in drops]
            print(f"TRIM {n} {lst}: {len(fnames)} -> {len(tnames)}, dropped {len(drops)} (all thabit)")
        assert len(tnames) <= 6, (n, lst, "over 6:", len(tnames))
        chain_txt = " ".join(r.get("chain", []))
        alert_txt = " ".join(a.get("name", "") + " " + a.get("note", "")
                             for a in r.get("alerts", []))
        for e in f[lst]:
            if norm(e["name"]) in norm(chain_txt) and e["name"] not in tnames:
                assert norm(e["name"]) in norm(alert_txt), \
                    (n, lst, "chain member dropped WITHOUT documenting alert:", e["name"])
                print(f"CHAIN-DROP-DOCUMENTED {n} {lst}: {e['name']} (alert names him)")
    if trimmed_any:
        r["alerts"] = [a for a in r["alerts"] if a["name"] not in
                       ("القائمتان والقطع", "الأسماء المسقطة بالقطع",
                        "القائمتان كاملتان بلا قطع", "القطع 6ـ6",
                        "القطع بالأشهر")]
        sh_n = len(f["shuyukh"])
        ta_n = len(f["talamid"])
        r["alerts"].append({"name": "القائمتان والقطع",
            "note": f"{sh_n} شيخا في قائمة روى عن و{ta_n} تلميذا في قائمة روى عنه في تهذيب الكمال فأدرج الأشهر ستة وستة على قاعدة ستة زائد ستة والقائمة الكاملة محفوظة في أرشيف القوائم الكاملة"})
        bits = []
        for lst, label in (("shuyukh", "من الشيوخ"), ("talamid", "ومن التلاميذ")):
            if lst in dropped_report.get(str(n), {}):
                bits.append(f"{label} " + "، ".join(dropped_report[str(n)][lst]))
        r["alerts"].append({"name": "الأسماء المسقطة بالقطع",
            "note": "، ".join(bits) + " — والقائمة الكاملة في أرشيف القوائم الكاملة"})

def strip(records):
    return [{k: v for k, v in r.items() if not k.startswith("_")} for r in records]

trimmed = strip(merged)
full_out = strip(full_merged)
json.dump(trimmed, open(f"{ROOT}/data/batch163.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch163_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch163_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 163, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch163_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch163_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
st_full = {}
for x in full_out:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st_full[e["status"]] = st_full.get(e["status"], 0) + 1
print(f"relations full={tot_full} {st_full} trimmed={tot_trim} {st} dropped={tot_full - tot_trim} alerts={tot_alerts}")
print("WROTE data/batch163.json + archive + dropped report")
