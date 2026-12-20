#!/usr/bin/env python3
"""Coordinator merge for batch 172: reserve (part F of batch 171) + parts A, B, C, D.
Taqrib entries 1433-1449; narrators 2808-2823.

WALK (coverage pre-check + direct opens by the four part writers):
- written (16): 1434, 1435, 1436 (reserve, pre-written by part F of
  batch 171), 1437, 1438, 1439, 1440, 1441, 1442, 1443, 1444, 1445,
  1446, 1447, 1448, 1449.
- covered, NOT written: 1433 Hafs ibn Maysara <- 1091 (batch 68;
  TK 1417 / iw 1506, verified in batch 171).
- NO new deferral by name; NO narrator skipped out of scope.
- TK NUMBERING (verified by direct page heads): the +89 offset of
  batch 171 BREAKS in this range. iw 1510 is the unnumbered tail of
  the Hafs al-Laythi tarjama (after TK 1420 / iw 1509), so
  1437 -> TK 1421 / iw 1511, 1438 -> 1422 / 1512, 1439 -> 1423 / 1513
  (iw = TK + 90). iw 1514 is an unnumbered wahm-alert page about
  al-Hakam ibn Thawban (no tarjama number), so from TK 1424 onward
  iw = TK + 91: 1440 -> 1424 / 1515, 1441 -> 1425 / 1516,
  [TK 1426 al-Hakam ibn Abi Khalid / iw 1517 - a referral tarjama
  with NO Taqrib entry; "yuqal: innahu al-Hakam ibn Zahir al-Fazari",
  i.e. the same man as 2819, NOT written separately],
  1442 -> 1427 / 1518, 1443 -> 1428 / 1519, 1444 -> 1429 / 1520,
  1445 -> 1430 / 1521, 1446 -> 1431 / 1522, 1447 -> 1432 / 1523,
  1448 -> 1433 / 1524, 1449 -> 1434 / 1525. Taqrib pages (shamela
  8609): /100 (printed 174) holds entries 1432-1441; /101 (printed
  175) holds 1442 onward.
- REFERRALS (documented, not written): 1438 tail "al-Hakam ibn
  al-A'raj huwa ibn Abd Allah" (= entry 1446) and "ibn al-Aqra' huwa
  ibn Amr" (= entry 1456, covered <- 357); 1439 "al-Hakam ibn Thawban
  sawabuhu ibn Aban" (= 1438); 1441 tail "al-Hakam ibn Abi Khalid
  huwa ibn Zahir" (= entry 1445, TK 1426 referral tarjama); 1446 tail
  "al-Hakam ibn Abd Allah ibn Khattaf ... yati fi al-kuna" (kunya
  entry, not numbered here); 1436 tail "Hafs al-Laythi huwa ibn Abd
  Allah taqaddam" (= entry 1409, narrator 2789, batch 170).
- CORRECTION at merge: part D claimed TK 1431 (al-A'raj, entry 1446)
  was "already written in batch 127" - WRONG: he occurs in batch 127
  only as a shaykh inside another narrator's lists, never as a
  narrator himself (verified by a full scan of data/batch*.json
  narrator names). Entry 1446 is NOT covered; part C wrote him.
- WASTA EXCLUSION (2818, named exception to the trim rule): Abu
  Hurayra IS in al-Mizzi's "rawa 'an" list for al-Hakam ibn al-Salt,
  but Taqrib itself says "innama rawa 'an Abi Hurayra bi-wasita" -
  so he is NOT a direct shaykh and stays out of the boxes. He is kept
  in the full archive as mursal (al-Mizzi's list as it stands) and
  documented by the alert "riwayatuhu 'an Abi Hurayra bi-wasita".
  He is NOT a trim drop: the merge allows this single mursal drop
  only because the wasta alert names him and he is not a chain member.
  2818 therefore counts as untrimmed (its "complete lists" alert stands).

TRIM 6+6: the parts already trimmed fame-first; the merge VERIFIES
(chain-consistent: every chain member present in the full lists must
survive in the trimmed lists, UNLESS the drop is documented by an alert
naming the dropped man - precedents audit_batch86/109; NEVER drop
mukhtalaf/mursal by trim, except the single documented 2818 wasta
exclusion above) and appends the canonical pair of trim alerts +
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
    ("F", 1, 1434, 1418, 1507, 100, 174, 2809),
    ("F", 2, 1435, 1419, 1508, 100, 174, 2810),
    ("F", 3, 1436, 1420, 1509, 100, 174, 2811),
    ("A", 0, 1437, 1421, 1511, 100, 174, 2811),
    ("A", 1, 1438, 1422, 1512, 100, 174, 2812),
    ("A", 2, 1439, 1423, 1513, 100, 174, 2813),
    ("B", 0, 1440, 1424, 1515, 100, 174, 2814),
    ("B", 1, 1441, 1425, 1516, 100, 174, 2815),
    ("B", 2, 1442, 1427, 1518, 101, 175, 2816),
    ("C", 0, 1443, 1428, 1519, 101, 175, 2817),
    ("C", 1, 1444, 1429, 1520, 101, 175, 2818),
    ("C", 2, 1445, 1430, 1521, 101, 175, 2819),
    ("C", 3, 1446, 1431, 1522, 101, 175, 2820),
    ("D", 0, 1447, 1432, 1523, 101, 175, 2821),
    ("D", 1, 1448, 1433, 1524, 101, 175, 2822),
    ("D", 2, 1449, 1434, 1525, 101, 175, 2823),
]
NUMBERS = list(range(2808, 2824))
COVERED = {1433: 1091}
DEFERRED_BY_NAME = {}
# WASTA_EXCLUDED: (final n, list, name) - dropped from the trimmed boxes
# although present in the full archive, because the narration is via an
# intermediary (not a direct shaykh); documented by a naming alert.
WASTA_EXCLUDED = {(2818, "shuyukh", "أبو هريرة")}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {}
for n in [1434, 1435, 1436, 1437, 1438, 1439, 1440, 1441, 1442, 1443,
          1444, 1445, 1446, 1447, 1448, 1449]:
    if str(n) in ENTRIES and ENTRIES[str(n)]:
        TAQRIB[n] = ENTRIES[str(n)][0]["text"]
# entry 1441 carries a page-footer tail in taqrib_entries.json; clean text
# verified on the direct Shamela 100 page:
TAQRIB[1441] = "الحكم ابن حزن بفتح المهملة وسكون الزاي الكلفي بضم الكاف وفتح اللام ثم فاء صحابي قليل الحديث د"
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
for p in ("A", "B", "C", "D"):
    parts[p] = json.load(open(f"{ROOT}/data/batch172_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch172_part{p}_full.json"))
parts["F"] = json.load(open(f"{ROOT}/data/batch171_partF.json"))
fulls["F"] = json.load(open(f"{ROOT}/data/full_lists_archive/batch171_partF_full.json"))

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
        rank_ok = ("مختلف في صحبته" in norm(t) or "قيل له صحبة" in t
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
    if "_part" in f or "_trim" in f or f.endswith("batch172.json"):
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
wasta_report = {}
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
            if (n, lst, e["name"]) in WASTA_EXCLUDED:
                alert_txt = " ".join(a.get("name", "") + " " + a.get("note", "")
                                     for a in r.get("alerts", []))
                assert "بواسطة" in alert_txt and e["name"] in alert_txt, \
                    (n, lst, "wasta exclusion without naming alert:", e["name"])
                assert e["name"] not in " ".join(r.get("chain", [])), \
                    (n, lst, "wasta-excluded man is a chain member:", e["name"])
                wasta_report.setdefault(str(n), {})[lst] = [e["name"]]
                print(f"WASTA-EXCLUDED {n} {lst}: {e['name']} (documented, not a trim drop)")
                continue
            assert e["status"] == "thabit", (n, lst, "dropping non-thabit:", e)
        drops = [e for e in drops if (n, lst, e["name"]) not in WASTA_EXCLUDED]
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
json.dump(trimmed, open(f"{ROOT}/data/batch172.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch172_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch172_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 172, "dropped": dropped_report, "wasta_excluded": wasta_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch172_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch172_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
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
print("WROTE data/batch172.json + archive + dropped report")
