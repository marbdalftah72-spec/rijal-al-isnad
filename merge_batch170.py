#!/usr/bin/env python3
"""Coordinator merge for batch 170: parts A, A2, B, C, D, E, F
(Taqrib entries 1352-1376; narrators 2735-2758 except vacants
2734, 2740, 2741, 2748, 2750, 2751, 2754, 2755, 2757 - 16 narrators).

WALK (data/taqrib_walk_partBF.md, coverage pre-check + direct opens):
- written (16): 1353, 1354, 1355, 1356, 1357, 1360, 1361, 1362,
  1363, 1364, 1365, 1367, 1370, 1371, 1374, 1376.
- covered, NOT written (verified from the covering batch file +
  the Taqrib entry text + the covering batch's audit):
  1352 al-Husayn ibn Mansur ibn Ja'far <- 1450 (batch 90).
    Number 2734 vacant. TK 1340 / iw 1426 verified by direct open
    (part A): head matches 1450 exactly (name, kunya, symbols خ س).
  1358 al-Husayn ibn Waqid <- 976 (batch 60). Number 2740 vacant.
  1359 al-Husayn ibn al-Walid al-Qurashi (Kumayl) <- 1259 (batch 78;
    audit_batch78 states entry 1359 explicitly). Number 2741 vacant.
    NEW discovery of this walk (was not in the pre-verified facts).
  1366 Husayn ibn Jundub Abu Zabyan <- 614 (batch 38). 2748 vacant.
  1368 Husayn ibn Abd al-Rahman al-Ashhali <- 809 (batch 50).
    Number 2750 vacant.
  1369 Husayn ibn Abd al-Rahman al-Sulami <- 808 (batch 50).
    Number 2751 vacant.
- NEW DEFERRALS BY NAME #43/#44/#45: 1372 al-Ansari, 1373
  al-Shaybani, 1375 al-Hashimi (Husayn ibn Abd al-Rahman tamyiz
  entries) - no independent numbered TK tarjama at all; the
  al-Sulami tail (iw 1446-1448) holds only three numbered tamyiz
  (1359 al-Ju'fi, 1360 al-Harithi, 1361 al-Nakh'i) then closes with
  "dhakarnahum lil-tamyiz baynahum"; the investigator's footnote
  says 1373/1375 are what the author missed. Deferred list becomes
  20 numbers + 45 names. Numbers 2754, 2755, 2757 vacant.
- tamyiz WRITTEN (independent numbered TK tarjama, precedent
  2698, batch 166): 1353 al-Tawil (TK 1341), 1354 al-Kisa'i
  (TK 1342), 1355 al-Raqi (TK 1343), 1370 al-Harithi (TK 1360),
  1371 al-Ju'fi (TK 1359), 1374 al-Nakh'i (TK 1361). Note al-Mizzi
  orders al-Ju'fi (1359) before al-Harithi (1360), against Taqrib
  order; numbers follow Taqrib order.
- NO narrator skipped out of scope in this batch. Two Sahabis
  written: 1365 Husayn ibn Aws (TK 1354) and 1376 Husayn ibn Ubayd
  (TK 1362), each with a numbered TK tarjama and a narration in
  the Six Books (al-Nasa'i).
- TK NUMBERING (verified by direct page heads): 1353 -> TK 1341 /
  iw 1427, 1354 -> 1342 / 1428, 1355 -> 1343 / 1429, 1356 -> 1344 /
  1430, 1357 -> 1345 / 1431, 1360 -> 1348 / 1434, 1361 -> 1349 /
  1435, 1362 -> 1351 / 1437, 1363 -> 1352 / 1438, 1364 -> 1353 /
  1439, 1365 -> 1354 / 1440, 1367 -> 1356 / 1443, 1370 -> 1360 /
  1447, 1371 -> 1359 / 1446, 1374 -> 1361 / 1448, 1376 -> 1362 /
  1449. Unnumbered pages in this range: iw 1425 (referral "Abu
  Ulwiyya"), iw 1436 (TK 1350 "Husayn ghayr mansub", no Taqrib
  entry), iw 1442 (referral "Husayn ibn Abi al-Harr"), iw 1450
  (referral "Husayn ibn Uqba"). iw = TK + 86 for TK 1340-1355,
  +87 for TK 1356-1362 (shift caused by the 1442 referral page;
  walk file said +86 for 1356-1358 - corrected by part E's direct
  open: 1356 is on 1443, not 1442).
  Taqrib pages (shamela 8609): /94 (printed 168) holds entries
  1353-1355; /95 (printed 169) holds 1356-1367; /96 (printed 170)
  holds 1370-1376 (walk file said /95 for 1370+ - corrected by
  parts E/F direct opens).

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

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 1394, 1379, 1467, 97, 171),
    ("A", 1, 1395, 1380, 1469, 97, 171),
    ("A2", 0, 1396, 1381, 1470, 97, 171),
    ("B", 0, 1397, 1382, 1471, 97, 171),
    ("B", 1, 1398, 1383, 1472, 97, 171),
    ("B", 2, 1399, 1384, 1473, 97, 171),
    ("C", 0, 1400, 1385, 1474, 98, 172),
    ("C", 1, 1401, 1386, 1475, 98, 172),
    ("C", 2, 1402, 1387, 1476, 98, 172),
    ("D", 0, 1403, 1388, 1477, 98, 172),
    ("D", 1, 1404, 1389, 1478, 98, 172),
    ("D", 2, 1405, 1390, 1479, 98, 172),
    ("E", 0, 1406, 1391, 1480, 98, 172),
    ("E", 1, 1409, 1394, 1483, 98, 172),
    ("F", 0, 1411, 1396, 1485, 98, 172),
    ("F", 1, 1413, 1398, 1487, 98, 172),
]
NUMBERS = [2776, 2777, 2778, 2779, 2780, 2781, 2782, 2783, 2784, 2785,
           2786, 2787, 2788, 2789, 2790, 2791]
COVERED = {1407: 573, 1408: 1240, 1410: 1189, 1412: 1307}
DEFERRED_BY_NAME = {}
# covered (verified from the covering batch file + the Taqrib entry
# text + direct opening of the covering TK page in this run):
# 1407 Hafs ibn Asim <- 573 (batch 36), TK 1392 / iw 1481;
# 1408 Hafs ibn Abd Allah al-Sulami <- 1240 (batch 77), TK 1393 / iw 1482;
# 1410 Hafs ibn Abd al-Rahman al-Balkhi <- 1189 (batch 74), TK 1395 / iw 1484;
# 1412 Hafs ibn Umar al-Hawdi <- 1307 (batch 81), TK 1397 / iw 1486.
# No new deferral by name in this batch; deferred list stays 20 numbers + 46 names.
# No vacancy: numbers 2776-2791 sequential.

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {}
for n in [1394, 1395, 1396, 1397, 1398, 1399, 1400, 1401, 1402, 1403,
          1404, 1405, 1406, 1409, 1411, 1413]:
    if str(n) in ENTRIES and ENTRIES[str(n)]:
        TAQRIB[n] = ENTRIES[str(n)][0]["text"]
# entries 1394, 1399, 1409 carry tails in taqrib_entries.json; clean texts
# verified on the direct Shamela pages (97 for 1394/1399, 98 for 1409):
TAQRIB[1394] = "حصين والد داود لين الحديث من الرابعة ق"
TAQRIB[1399] = "حطان ابن عبد الله الرقاشي البصري ثقة من الثانية مات في ولاية بشر علي العراق بعد السبعين م 4"
TAQRIB[1409] = "حفص ابن عبد الله الليثي البصري مقبول من الثالثة ت س"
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
for p in ("A", "A2", "B", "C", "D", "E", "F"):
    parts[p] = json.load(open(f"{ROOT}/data/batch170_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch170_part{p}_full.json"))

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
# batch 164 lesson: also U+2014 and any non-Arabic punctuation, and
# alert NOTES too (the 164 em-dash lived in a merge-appended note).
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
    if "_part" in f or "_trim" in f or f.endswith("batch170.json"):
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
        # untrimmed narrator: keep the part-written "complete lists"
        # alert as-is (batch 165 pattern); just verify it exists and
        # no dropped-names alert is present.
        names = [a["name"] for a in r["alerts"]]
        assert "القائمتان كاملتان بلا قطع" in names, (n, "missing complete-lists alert")
        assert "الأسماء المسقطة بالقطع" not in names, (n, "dropped-names alert on untrimmed")

def strip(records):
    return [{k: v for k, v in r.items() if not k.startswith("_")} for r in records]

trimmed = strip(merged)
full_out = strip(full_merged)
json.dump(trimmed, open(f"{ROOT}/data/batch170.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch170_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch170_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 170, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch170_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch170_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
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
print("WROTE data/batch170.json + archive + dropped report")
