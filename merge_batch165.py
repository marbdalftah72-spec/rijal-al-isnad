#!/usr/bin/env python3
"""Coordinator merge for batch 165: parts A, B, C, D, E
(Taqrib entries 1292-1310; narrators 2674-2692 except vacants
2675, 2684, 2687 - 16 narrators).

WALK (data/taqrib_walk_partBC.md, coverage pre-check + direct opens):
- written (16): 1292, 1294, 1295, 1296, 1297, 1298, 1299, 1300,
  1301, 1303, 1304, 1306, 1307, 1308, 1309, 1310.
- deferred by name: 1293 al-Hasan ibn Yahya ibn al-Sakan al-Ramli (#40)
  - NO independent numbered TK tarjama (iw 1358 ends TK 1281 complete;
  iw 1359 opens TK 1282 al-Basri, no mention of al-Sakan). Number 2675 vacant.
  1305 al-Husayn ibn Ishaq al-Ahwazi (#41) - NO independent numbered TK
  tarjama (TK 1294 iw 1373 al-Wasiti, then unnumbered referral page 1374,
  then TK 1295 iw 1375 al-Tarsusi; Taqrib says "wa-qila huwa alladhi
  qablahu"). Number 2687 vacant.
- covered, NOT written (verified from the covering batch file +
  the Taqrib entry text): 1302 al-Hasan 'an Wasil al-Ahdab <- 2646
  (al-Hasan ibn Umara al-Bajali, batch 163; Taqrib "yuqalu huwa Ibn
  Umara", al-Dhahabi asserts it, al-Mizzi places the Wasil hadith in
  Ibn Umara's tarjama tail; al-Nasa'i withheld certainty - documented).
  Number 2684 vacant.
- NO narrator skipped out of scope in this batch. TK 1290/1291/1292
  (iw 1369/1370/1371, "al-Hasan ghayr mansub") are the bracketed
  cross-references after entry 1302 (Ibn Shuja' - covered; 'an Qarra -
  said to be Ibn Shuja' or al-Za'farani), NOT numbered Taqrib entries.
- TK NUMBERING (verified by direct page heads): 1292 -> TK 1281 /
  iw 1358, 1294 -> 1282 / 1359, 1295 -> 1283 / 1360, 1296 -> 1284 /
  1361, 1297 -> 1285 / 1362, 1298 -> 1286 / 1363, 1299 -> 1287 / 1364,
  1300 -> 1288 / 1365, 1301 -> 1289 / 1366, 1303 -> 1293 / 1372,
  1304 -> 1294 / 1373, 1306 -> 1295 / 1375, 1307 -> 1296 / 1376,
  1308 -> 1297 / 1377, 1309 -> 1298 / 1378, 1310 -> 1299 / 1379.
  iw = TK + 77 up to 1366, then +79 (1372) because of unnumbered pages
  1367 (al-'Arani referral) and 1368 (mawla Bani Nawfal wahm), then
  +79 to 1373, +80 from 1375 because of unnumbered referral page 1374
  (al-Husayn ibn al-Aswad). Taqrib pages (shamela 8609): /90 (printed
  164) holds entries 1284-1300; /91 (printed 165) holds 1301+.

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
actual counts (e.g. 2683: 6 shuyukh + 3 talamid).

COORDINATOR CORRECTIONS (applied to the part files before this merge):
- 2685 birth "145" was computed (216-71), not a text -> "غير مذكورة"
  (age 71 stays: it IS in the Taqrib entry text).
- 2674/2677 jarh contained ASCII "." sentence stops -> replaced with
  Arabic comma "،" / removed at end.
"""
import json, copy, hashlib, re, unicodedata, glob

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 1292, 1281, 1358, 90, 164),
    ("A", 1, 1294, 1282, 1359, 90, 164),
    ("A", 2, 1295, 1283, 1360, 90, 164),
    ("B", 0, 1296, 1284, 1361, 90, 164),
    ("B", 1, 1297, 1285, 1362, 90, 164),
    ("B", 2, 1298, 1286, 1363, 90, 164),
    ("B", 3, 1299, 1287, 1364, 90, 164),
    ("C", 0, 1300, 1288, 1365, 90, 164),
    ("C", 1, 1301, 1289, 1366, 91, 165),
    ("C", 2, 1303, 1293, 1372, 91, 165),
    ("D", 0, 1304, 1294, 1373, 91, 165),
    ("D", 1, 1306, 1295, 1375, 91, 165),
    ("D", 2, 1307, 1296, 1376, 91, 165),
    ("E", 0, 1308, 1297, 1377, 91, 165),
    ("E", 1, 1309, 1298, 1378, 91, 165),
    ("E", 2, 1310, 1299, 1379, 91, 165),
]
NUMBERS = [2674, 2676, 2677, 2678, 2679, 2680, 2681, 2682,
           2683, 2685, 2686, 2688, 2689, 2690, 2691, 2692]
COVERED = {1302: 2646}
DEFERRED_BY_NAME = {1293: "#40", 1305: "#41"}
# entries 1293, 1305 deferred by name; numbers 2675, 2687 vacant forever.
# entry 1302 covered <- 2646; number 2684 vacant forever.

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {}
for n in list(range(1292, 1311)):
    if str(n) in ENTRIES and ENTRIES[str(n)]:
        TAQRIB[n] = ENTRIES[str(n)][0]["text"]
# entry 1301 is missing from taqrib_entries.json (page break); its text
# is taken from tmp/taqrib_norm.txt, verified on shamela 8609/91 directly:
TAQRIB[1301] = "الحسن ابن يوسف الرازي نزيل قزوين مقبول من العاشرة فق"
assert len(TAQRIB) == 19, len(TAQRIB)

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
for p in ("A", "B", "C", "D", "E"):
    parts[p] = json.load(open(f"{ROOT}/data/batch165_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch165_part{p}_full.json"))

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

# --- coordinator correction asserted: 2685 birth must be "غير مذكورة" ---
for r in merged:
    if r["n"] == 2685:
        assert r["birth"] == "غير مذكورة", (r["n"], r["birth"])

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
    if "_part" in f or "_trim" in f or f.endswith("batch165.json"):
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

def strip(records):
    return [{k: v for k, v in r.items() if not k.startswith("_")} for r in records]

trimmed = strip(merged)
full_out = strip(full_merged)
json.dump(trimmed, open(f"{ROOT}/data/batch165.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch165_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch165_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 165, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch165_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch165_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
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
print("WROTE data/batch165.json + archive + dropped report")
