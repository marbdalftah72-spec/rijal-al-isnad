#!/usr/bin/env python3
"""Coordinator merge for batch 164: parts A, B, C, D
(Taqrib entries 1270-1291; narrators 2653-2673 except vacants
2652, 2657, 2663, 2666, 2670, 2672 - 16 narrators).

WALK (data/taqrib_walk_partBB.md, coverage pre-check + direct opens):
- written (16): 1271, 1272, 1273, 1274, 1276, 1277, 1278, 1279,
  1280, 1282, 1283, 1285, 1286, 1287, 1289, 1291.
- deferred by name (#39): 1270 al-Hasan ibn Amr al-Sijistani - NO
  independent numbered TK tarjama at all (TK 1257-1261 run unbroken
  1331-1335, none for him; only Ibn Hibban's saying inside al-Sadusi's
  tarjama + the unnumbered "wa-mimman yusamma" list). Number 2652 vacant.
- covered, NOT written (verified from the covering batch file +
  the Taqrib entry text): 1275 <- 1506 (2657), 1281 <- 1563 (2663),
  1284 <- 247 (2666), 1288 <- 1268 (2670), 1290 <- 1595 (2672).
  Numbers stay vacant.
- NO narrator skipped out of scope in this batch. TK 1269 [tamyiz]
  Ibn Shu'ba (iw 1345) has no Taqrib entry - out of scope, recorded
  in the walk file only (precedent: TK 1253 in batch 163).
- TK NUMBERING (verified by direct page heads): 1271 -> TK 1258 /
  iw 1332, 1272 -> TK 1260 / 1334, 1273 -> TK 1261 / 1335,
  1274 -> 1262 / 1336, 1276 -> 1264 / 1339, 1277 -> 1265 / 1340,
  1278 -> 1266 / 1341, 1279 -> 1267 / 1342, 1280 -> 1268 / 1343,
  1282 -> 1271 / 1347, 1283 -> 1272 / 1348, 1285 -> 1274 / 1351,
  1286 -> 1275 / 1352, 1287 -> 1276 / 1353, 1289 -> 1278 / 1355,
  1291 -> 1280 / 1357. iw = TK + 74 up to 1337, then +75 (1339-1344),
  +76 (1346-1349), +77 (1351+) because of the unnumbered referral
  pages 1338 (al-Qummisi), 1345 (Ibn Shu'ba tamyiz) and 1350 (al-Balkhi).
  Taqrib pages (shamela 8609): /89 (printed 163) holds entries
  1268-1283; /90 (printed 164) holds 1284-1300.
- 1288/1290 TK numbers (1277/1354, 1279/1356) are inferred from
  sequence only, pages NOT opened as text (precedent: entry 1261 in
  batch 163); their coverage is verified from the covering batch files.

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
    ("A", 0, 1271, 1258, 1332, 89, 163),
    ("A", 1, 1272, 1260, 1334, 89, 163),
    ("A", 2, 1273, 1261, 1335, 89, 163),
    ("B", 0, 1274, 1262, 1336, 89, 163),
    ("B", 1, 1276, 1264, 1339, 89, 163),
    ("B", 2, 1277, 1265, 1340, 89, 163),
    ("B", 3, 1278, 1266, 1341, 89, 163),
    ("C", 0, 1279, 1267, 1342, 89, 163),
    ("C", 1, 1280, 1268, 1343, 89, 163),
    ("C", 2, 1282, 1271, 1347, 89, 163),
    ("C", 3, 1283, 1272, 1348, 89, 163),
    ("D", 0, 1285, 1274, 1351, 90, 164),
    ("D", 1, 1286, 1275, 1352, 90, 164),
    ("D", 2, 1287, 1276, 1353, 90, 164),
    ("D", 3, 1289, 1278, 1355, 90, 164),
    ("D", 4, 1291, 1280, 1357, 90, 164),
]
NUMBERS = [2653, 2654, 2655, 2656, 2658, 2659, 2660, 2661,
           2662, 2664, 2665, 2667, 2668, 2669, 2671, 2673]
COVERED = {1275: 1506, 1281: 1563, 1284: 247, 1288: 1268, 1290: 1595}
DEFERRED_BY_NAME = {1270: "#39"}
# entry 1270 deferred by name #39; number 2652 stays vacant forever.

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {}
for n in list(range(1271, 1292)):
    if str(n) in ENTRIES and ENTRIES[str(n)]:
        TAQRIB[n] = ENTRIES[str(n)][0]["text"]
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
for p in ("A", "B", "C", "D"):
    parts[p] = json.load(open(f"{ROOT}/data/batch164_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch164_part{p}_full.json"))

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
    if "_part" in f or "_trim" in f or f.endswith("batch164.json"):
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

# --- (no coordinator correction applied yet; see audit) ---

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
json.dump(trimmed, open(f"{ROOT}/data/batch164.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch164_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch164_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 164, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch164_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch164_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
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
print("WROTE data/batch164.json + archive + dropped report")
