#!/usr/bin/env python3
"""Coordinator merge for batch 171: parts A, B, C, D, E, F (first 16 in entry order).
Taqrib entries 1414-1432; narrators 2792-2807.

WALK (coverage pre-check + direct opens by the six part writers):
- written (16): 1414, 1415, 1417, 1418, 1419, 1420, 1421, 1422, 1423,
  1424, 1425, 1426, 1427, 1428, 1429, 1432.
- covered, NOT written (verified from the covering batch file +
  the Taqrib entry text + direct opening of the covering TK page):
  1416 al-Duri <- 1494 (batch 93; TK 1401 / iw 1490, part A).
  1430 Hafs ibn Ghiyath al-Nakha'i <- 170 (batch 11; TK 1415 / iw 1504, part E).
  1433 Hafs ibn Maysara <- 1091 (batch 68; TK 1417 / iw 1506, part F).
- NEW DEFERRAL BY NAME #47: 1431 Hafs ibn Ghiyath, shaykh of Maymun
  ibn Mihran (tamyiz) - no independent numbered TK tarjama at all;
  after TK 1415 (al-Nakha'i, iw 1504) comes directly TK 1416
  (Hafs ibn Ghaylan, iw 1505); the word "Maymun ibn Mihran" and the
  word "tamyiz" do not occur on iw 1504 (part E, direct open).
  Deferred list becomes 20 numbers + 47 names.
- tamyiz WRITTEN (independent numbered TK tarjama, precedent 2698,
  batch 166): 1422 Hafs ibn Hamza (TK 1407 [tamyiz], iw 1496),
  1423 al-Halwani (TK 1408 [tamyiz], iw 1497), 1424 Muhammad ibn
  Uthman (TK 1409 [tamyiz], iw 1498, ends "dhakarnah lil-tamyiz
  baynahum"). Part D independently opened iw 1496-1498 and confirmed
  the three heads. 1424 has NO rank and NO tabaqa in Taqrib (both
  "ghayr madhkurah", documented in a special alert).
- NO narrator skipped out of scope in this batch.
- TK NUMBERING (verified by direct page heads): 1414 -> TK 1399 /
  iw 1488, 1415 -> 1400 / 1489, 1416 -> 1401 / 1490 (covered),
  1417 -> 1402 / 1491, 1418 -> 1403 / 1492, 1419 -> 1404 / 1493,
  1420 -> 1405 / 1494, 1421 -> 1406 / 1495, 1422 -> 1407 / 1496,
  1423 -> 1408 / 1497, 1424 -> 1409 / 1498, 1425 -> 1410 / 1499,
  1426 -> 1411 / 1500, 1427 -> 1412 / 1501, 1428 -> 1413 / 1502,
  1429 -> 1414 / 1503, 1430 -> 1415 / 1504 (covered), 1431 -> NO TK
  tarjama (deferred), 1432 -> 1416 / 1505, 1433 -> 1417 / 1506
  (covered), 1434 -> 1418 / 1507, 1435 -> 1419 / 1508, 1436 -> 1420 /
  1509. iw = TK + 89 throughout, no new referral page.
  Taqrib pages (shamela 8609): /98 (printed 172) holds entries
  1414-1415; /99 (printed 173) holds 1416-1431; /100 (printed 174)
  holds 1432 onward (part F).
- RESERVE for batch 172 (pre-written by part F, NOT in this batch):
  1434 Hafs ibn Hashim (prov. 2809), 1435 Hafs ibn al-Walid
  (prov. 2810), 1436 Hafs ibn akhi Anas (prov. 2811) - provisional
  numbers are one higher than their final batch-172 numbers
  (2808/2809/2810); batch-172 merge renumbers. Their part-F files
  stay untouched.
- 1419 tabaqa: Shamela text "maqbul min al-sabi'a [al-sadisa]" -
  part B took "al-sadisa" (the bracketed editor's correction on the
  direct page), with "al-sabi'a" preserved in an alert + notes.

TRIM 6+6: the parts already trimmed fame-first; the merge VERIFIES
(chain-consistent: every chain member present in the full lists must
survive in the trimmed lists, UNLESS the drop is documented by an alert
naming the dropped man - precedents audit_batch86/109; NEVER drop
mukhtalaf/mursal) and appends the canonical pair of trim alerts +
the dropped-names alert, stripping any part-written trim alert or
false "complete lists" alert on trimmed narrators.
LESSON batch 164: the dropped-names alert note used U+2014 (" — ")
which render.py txt() does NOT sanitize - use tatweel " ـ " instead.
LESSON batch 164: the trim wording "fa-adraja al-ashhar sitta wa-sitta"
is said ONLY when 6+6 were actually included; otherwise state the
actual counts.
"""
import json, copy, hashlib, re, unicodedata, glob

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page, provisional n)
ASSIGN = [
    ("A", 0, 1414, 1399, 1488, 98, 172, 2792),
    ("A", 1, 1415, 1400, 1489, 98, 172, 2793),
    ("A", 2, 1417, 1402, 1491, 99, 173, 2794),
    ("B", 0, 1418, 1403, 1492, 99, 173, 2795),
    ("B", 1, 1419, 1404, 1493, 99, 173, 2796),
    ("B", 2, 1420, 1405, 1494, 99, 173, 2797),
    ("C", 0, 1421, 1406, 1495, 99, 173, 2798),
    ("C", 1, 1422, 1407, 1496, 99, 173, 2799),
    ("C", 2, 1423, 1408, 1497, 99, 173, 2800),
    ("C", 3, 1424, 1409, 1498, 99, 173, 2801),
    ("D", 0, 1425, 1410, 1499, 99, 173, 2802),
    ("D", 1, 1426, 1411, 1500, 99, 173, 2803),
    ("D", 2, 1427, 1412, 1501, 99, 173, 2804),
    ("E", 0, 1428, 1413, 1502, 99, 173, 2805),
    ("E", 1, 1429, 1414, 1503, 99, 173, 2806),
    ("F", 0, 1432, 1416, 1505, 100, 174, 2808),
]
NUMBERS = list(range(2792, 2808))
COVERED = {1416: 1494, 1430: 170, 1433: 1091}
DEFERRED_BY_NAME = {1431: "حفص بن غياث شيخ يروي عن ميمون بن مهران"}
# covered (verified from the covering batch file + the Taqrib entry
# text + direct opening of the covering TK page in this run):
# 1416 al-Duri <- 1494 (batch 93), TK 1401 / iw 1490;
# 1430 Hafs ibn Ghiyath al-Nakha'i <- 170 (batch 11), TK 1415 / iw 1504;
# 1433 Hafs ibn Maysara <- 1091 (batch 68), TK 1417 / iw 1506.
# New deferral by name #47: 1431 (see docstring). Deferred list
# becomes 20 numbers + 47 names. No vacancy: numbers 2792-2807 sequential
# (F's 1432 renumbered 2808 -> 2807; F's 1434/1435/1436 stay reserve).

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {}
for n in [1414, 1415, 1417, 1418, 1419, 1420, 1421, 1422, 1423, 1424,
          1425, 1426, 1427, 1428, 1429, 1432]:
    if str(n) in ENTRIES and ENTRIES[str(n)]:
        TAQRIB[n] = ENTRIES[str(n)][0]["text"]
# entry 1415 carries a page-footer tail in taqrib_entries.json; clean text
# verified on the direct Shamela 98 page:
TAQRIB[1415] = "حفص ابن عمر ابن عبد الرحمن الرازي ابو عمر المهرقاني بقاف صدوق من العاشرة س"
assert len(TAQRIB) == 16, len(TAQRIB)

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
for p in ("A", "B", "C", "D", "E", "F"):
    parts[p] = json.load(open(f"{ROOT}/data/batch171_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch171_part{p}_full.json"))

merged = []
full_merged = []
for (part, pos, entry, tk, page, sham, prt, prov), n in zip(ASSIGN, NUMBERS):
    r = copy.deepcopy(parts[part][pos])
    f = copy.deepcopy(fulls[part][pos])
    assert r["n"] == prov, (part, pos, r["n"], prov)
    assert f["n"] == prov, (part, pos, "full", f["n"], prov)
    assert r["name"] == f["name"], (prov, "name mismatch trimmed/full")
    r["n"] = n
    f["n"] = n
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
    rk = norm(r["rank"])
    if r["rank"] == "غير مذكورة":
        rank_ok = True
    elif r["rank"] == "مختلف في صحبته":
        rank_ok = ("مختلف في صحبته" in norm(t) or "وقيل له صحبة" in t
                   or "لم تصح صحبته" in t)
    elif r["rank"] == "صحابي":
        rank_ok = ("صحبة" in norm(t) or "صحابي" in t or "الصحابة" in t)
    else:
        rank_ok = rk in norm(t)
    assert rank_ok, (r["n"], r["rank"], t)
    if r["tabaqa"] == "غير مذكورة":
        tab_ok = True
    elif r["tabaqa"] in ("الأولى", "الطبقة الأولى ـ الصحابة") \
            and ("صحابي" in t or "صحبة" in t or "الصحابة" in t):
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
BAD = re.compile(r'[A-Za-z+:]|[()\[\]{}<>/\\|@#$%^&*_~`\'"=;,.!?]|\u2014|\u2013|\u2026')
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
        assert not BAD.search(a.get("note", "")), (r["n"], "alert note", a.get("note", "")[:80])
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
    if "_part" in f or "_trim" in f or f.endswith("batch171.json"):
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
        tsh = len(r["shuyukh"])
        tta = len(r["talamid"])
        if tsh == 6 and tta == 6:
            cut_phrase = "فأدرج الأشهر ستة وستة على قاعدة ستة زائد ستة"
        else:
            cut_phrase = (f"فأدرج الأشهر {tsh} من الشيوخ و{tta} من التلاميذ "
                          "على قاعدة ستة زائد ستة")
        r["alerts"].append({"name": "القائمتان والقطع",
            "note": f"{sh_n} شيخا في قائمة روى عن و{ta_n} تلميذا في قائمة روى عنه في تهذيب الكمال {cut_phrase} والقائمة الكاملة محفوظة في أرشيف القوائم الكاملة"})
        bits = []
        for lst, label in (("shuyukh", "من الشيوخ"), ("talamid", "ومن التلاميذ")):
            if lst in dropped_report.get(str(n), {}):
                bits.append(f"{label} " + "، ".join(dropped_report[str(n)][lst]))
        r["alerts"].append({"name": "الأسماء المسقطة بالقطع",
            "note": "، ".join(bits) + " ـ والقائمة الكاملة في أرشيف القوائم الكاملة"})
    else:
        names = [a["name"] for a in r["alerts"]]
        assert "القائمتان كاملتان بلا قطع" in names, (n, "missing complete-lists alert")
        assert "الأسماء المسقطة بالقطع" not in names, (n, "dropped-names alert on untrimmed")

def strip(records):
    return [{k: v for k, v in r.items() if not k.startswith("_")} for r in records]

trimmed = strip(merged)
full_out = strip(full_merged)
json.dump(trimmed, open(f"{ROOT}/data/batch171.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch171_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch171_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 171, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch171_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch171_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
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
print("WROTE data/batch171.json + archive + dropped report")
