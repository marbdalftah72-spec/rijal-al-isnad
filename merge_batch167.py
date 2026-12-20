#!/usr/bin/env python3
"""Coordinator merge for batch 167: parts A, B, C, D, E, F, G
(Taqrib entries 1331-1351; narrators 2713-2733 except vacants
2716, 2717, 2719, 2727, 2730 - 16 narrators).

WALK (data/taqrib_walk_partBE.md, coverage pre-check + direct opens):
- written (16): 1331, 1332, 1333, 1336, 1338, 1339, 1340, 1341,
  1342, 1343, 1344, 1346, 1347, 1349, 1350, 1351.
- covered, NOT written (verified from the covering batch file +
  the Taqrib entry text + the covering batch's audit):
  1334 al-Husayn ibn 'Ali ibn Abi Talib <- 282 (batch 18).
    Number 2716 vacant.
  1335 al-Husayn ibn 'Ali ibn al-Walid al-Ju'fi <- 1207 (batch 75).
    Number 2717 vacant.
  1345 al-Husayn ibn Muhammad ibn Bahram <- 1293 (batch 80; audit
    states entry 1345 explicitly). Number 2727 vacant.
  1348 al-Husayn ibn Muhammad ibn Ziyad al-Qabbani <- 1665
    (batch 104). Number 2730 vacant.
- NEW DEFERRAL BY NAME #42: 1337 al-Husayn ibn 'Ali ibn Yazid
  al-Karabisi - no independent numbered TK tarjama at all (iw
  1408/1409/1410 run 1325/1326/1327 with no gap; Tahdhib
  al-Tahdhib appends him to al-Sada'i's tarjama). Deferred list
  becomes 20 numbers + 42 names. Number 2719 vacant.
- tamyiz WRITTEN (independent numbered TK tarjama, precedent
  2698, batch 166): 1346 al-Husayn ibn Muhammad al-Marwazi
  (TK 1334) and 1351 al-Husayn ibn al-Mundhir (TK 1339).
- NO narrator skipped out of scope in this batch.
- TK NUMBERING (verified by direct page heads): 1331 -> TK 1320 /
  iw 1403, 1332 -> 1321 / 1404, 1333 -> 1322 / 1405,
  1336 -> TK 1325 / iw 1408, 1338 -> 1326 / 1409,
  1339 -> 1327 / 1410, 1340 -> 1328 / 1411, 1341 -> 1329 / 1412,
  1342 -> 1330 / 1413, 1343 -> 1331 / 1415, 1344 -> 1332 / 1416,
  1346 -> 1334 / 1418, 1347 -> 1335 / 1419, 1349 -> 1337 / 1421,
  1350 -> 1338 / 1422, 1351 -> 1339 / 1424.
  Covered entries by position: 1334 -> TK 1323 / iw 1406,
  1335 -> TK 1324 / iw 1407, 1345 -> TK 1333 / iw 1417,
  1348 -> TK 1336 / iw 1420 (TK numbers NOT asserted with
  certainty here; their covering batches' audits likewise).
  Unnumbered pages in this range: iw 1414 (referral "al-Husayn
  ibn Abi Kabsha huwa Ibn Salama taqaddam" - shifts offset from
  +83 to +84 for TK 1331 onward), iw 1423 (wahm page "wa-min
  al-awham: al-Husayn ibn al-Mundhir al-Khurasani" - sawabuhu
  Husayn ibn Waqid, already written 976). iw = TK + 83 for TK
  1320-1330, +84 for TK 1331-1339.
  Taqrib pages (shamela 8609): /93 (printed 167) holds entries
  1331-1339; /94 (printed 168) holds 1340-1355.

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
    ("A", 0, 1331, 1320, 1403, 93, 167),
    ("A", 1, 1332, 1321, 1404, 93, 167),
    ("A", 2, 1333, 1322, 1405, 93, 167),
    ("B", 0, 1336, 1325, 1408, 93, 167),
    ("B", 1, 1338, 1326, 1409, 93, 167),
    ("C", 0, 1339, 1327, 1410, 93, 167),
    ("C", 1, 1340, 1328, 1411, 94, 168),
    ("C", 2, 1341, 1329, 1412, 94, 168),
    ("D", 0, 1342, 1330, 1413, 94, 168),
    ("D", 1, 1343, 1331, 1415, 94, 168),
    ("D", 2, 1344, 1332, 1416, 94, 168),
    ("E", 0, 1346, 1334, 1418, 94, 168),
    ("E", 1, 1347, 1335, 1419, 94, 168),
    ("E", 2, 1349, 1337, 1421, 94, 168),
    ("F", 0, 1350, 1338, 1422, 94, 168),
    ("G", 0, 1351, 1339, 1424, 94, 168),
]
NUMBERS = [2713, 2714, 2715, 2718, 2720, 2721, 2722, 2723, 2724, 2725,
           2726, 2728, 2729, 2731, 2732, 2733]
COVERED = {1334: 282, 1335: 1207, 1345: 1293, 1348: 1665}
DEFERRED_BY_NAME = {1337: "الحسين بن علي بن يزيد الكرابيسي"}
# entries 1334, 1335, 1345, 1348 covered; entry 1337 deferred by
# name (#42); numbers 2716, 2717, 2719, 2727, 2730 vacant forever.

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {}
for n in list(range(1331, 1352)):
    if str(n) in ENTRIES and ENTRIES[str(n)]:
        TAQRIB[n] = ENTRIES[str(n)][0]["text"]
# entry 1339 carries page-break junk in taqrib_entries.json; clean text
# verified on shamela 8609/93 directly:
TAQRIB[1339] = "الحسين ابن عياش بتحتانية ومعجمة ابن حازم السلمي مولاهم ابو بكر الباجدايي بموحدة وجيم مضمومة ودال ثقيلة وبعد الالف همزة ثقة من العاشرة مات سنة اربع ومايتين س"
assert len(TAQRIB) == 21, len(TAQRIB)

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
for p in ("A", "B", "C", "D", "E", "F", "G"):
    parts[p] = json.load(open(f"{ROOT}/data/batch167_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch167_part{p}_full.json"))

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
    if "_part" in f or "_trim" in f or f.endswith("batch167.json"):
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
json.dump(trimmed, open(f"{ROOT}/data/batch167.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch167_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch167_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 167, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch167_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch167_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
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
print("WROTE data/batch167.json + archive + dropped report")
