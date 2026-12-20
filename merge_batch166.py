#!/usr/bin/env python3
"""Coordinator merge for batch 166: parts A, B, C, D, E
(Taqrib entries 1311-1330; narrators 2693-2712 except vacants
2696, 2697, 2701, 2702 - 16 narrators).

WALK (data/taqrib_walk_partBD.md, coverage pre-check + direct opens):
- written (16): 1311, 1312, 1313, 1316, 1317, 1318,
  1321, 1322, 1323, 1324, 1325, 1326, 1327, 1328, 1329, 1330.
- NO new deferral by name in this batch (0). Deferred list stays:
  20 numbers + 41 names.
- covered, NOT written (verified from the covering batch file +
  the Taqrib entry text + the covering batch's audit):
  1314 al-Husayn ibn Hurayth al-Khuza'i <- 1457 (batch 91; audit
    confirms entry 1314 "thiqa min al-'ashira mat sanat arba' wa-arba'in";
    TK number not fixed with certainty in audit 91). Number 2696 vacant.
  1315 al-Husayn ibn al-Hasan ibn Harb al-Sulami <- 1540 (batch 96;
    audit confirms entry 1315, shamela 8609/92; TK number not fixed
    with certainty). Number 2697 vacant.
  1319 al-Husayn ibn Hafs al-Hamadani <- 1313 (batch 82; audit proves
    al-Hasan ibn Hafs = al-Husayn ibn Hafs, one man; entry 1319 text
    matches: nisba, qadi, death 210/211). Number 2701 vacant.
  1320 al-Husayn ibn Dhakwan al-Mu'allim <- 928 (batch 57; audit
    confirms "al-Husayn ibn Dhakwan al-Mu'allim al-'Awdhi al-Maktab").
    Number 2702 vacant.
- NO narrator skipped out of scope in this batch.
- TK NUMBERING (verified by direct page heads): 1311 -> TK 1300 /
  iw 1381, 1312 -> 1301 / 1382, 1313 -> 1302 / 1383,
  1316 -> TK 1306 / iw 1387, 1317 -> TK 1305 / iw 1386 (al-Mizzi's
  order swaps 1316/1317 - tamyiz precedent, batch 163),
  1318 -> 1307 / 1388, 1321 -> 1310 / 1391, 1322 -> 1311 / 1392,
  1323 -> 1312 / 1394, 1324 -> 1313 / 1395, 1325 -> 1314 / 1396,
  1326 -> 1315 / 1397, 1327 -> 1316 / 1399, 1328 -> 1317 / 1400,
  1329 -> 1318 / 1401, 1330 -> 1319 / 1402.
  Unnumbered pages in this range: iw 1380 (referral "al-Husayn ibn
  Ja'far: two men - al-Ahmar and al-Naysaburi"), iw 1393 (referral
  "al-Husayn ibn 'Ali ibn Abi al-Sari al-'Asqalani, huwa al-Husayn
  ibn al-Mutawakkil, ya'ti fima ba'd" - entry 1343, later batch),
  iw 1398 (wahm page "al-Husayn ibn 'Abd Allah al-Harawi, sawabuhu
  'Abd al-Rahman ibn al-Husayn"). iw = TK + 81 for TK 1300-1311,
  +82 for TK 1312-1315 (after 1393), +83 for TK 1316-1319 (after 1398).
  The covered entries' TK tarjamas lie on iw 1384/1385 (1314/1315)
  and iw 1389/1390 (1319/1320) by position between verified
  neighbours; their TK numbers are NOT asserted here (their
  covering batches' audits likewise leave them unfixed).
  Taqrib pages (shamela 8609): /91 (printed 165) holds entries
  1311-1312; /92 (printed 166) holds 1313-1324; /93 (printed 167)
  holds 1325-1330.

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

COORDINATOR CORRECTIONS (applied to the part files before this merge):
- 2711 rank "وثقه النسائي" -> "غير مذكورة" (precedent 2692, batch 165:
  Taqrib gives no explicit rank word, only "ruwiya 'anhu al-Nasa'i
  wa-waththaqahu"; the worker's alert "al-rutba min tawthiq al-Nasa'i"
  is renamed "al-rutba ghayr madhkurah" with its note kept verbatim,
  documenting the al-Nasa'i wording).
"""
import json, copy, hashlib, re, unicodedata, glob

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 1311, 1300, 1381, 91, 165),
    ("A", 1, 1312, 1301, 1382, 91, 165),
    ("A", 2, 1313, 1302, 1383, 92, 166),
    ("B", 0, 1316, 1306, 1387, 92, 166),
    ("B", 1, 1317, 1305, 1386, 92, 166),
    ("B", 2, 1318, 1307, 1388, 92, 166),
    ("C", 0, 1321, 1310, 1391, 92, 166),
    ("C", 1, 1322, 1311, 1392, 92, 166),
    ("C", 2, 1323, 1312, 1394, 92, 166),
    ("D", 0, 1324, 1313, 1395, 92, 166),
    ("D", 1, 1325, 1314, 1396, 93, 167),
    ("D", 2, 1326, 1315, 1397, 93, 167),
    ("E", 0, 1327, 1316, 1399, 93, 167),
    ("E", 1, 1328, 1317, 1400, 93, 167),
    ("E", 2, 1329, 1318, 1401, 93, 167),
    ("E", 3, 1330, 1319, 1402, 93, 167),
]
NUMBERS = [2693, 2694, 2695, 2698, 2699, 2700, 2703, 2704, 2705,
           2706, 2707, 2708, 2709, 2710, 2711, 2712]
COVERED = {1314: 1457, 1315: 1540, 1319: 1313, 1320: 928}
DEFERRED_BY_NAME = {}
# entries 1314, 1315, 1319, 1320 covered; numbers 2696, 2697, 2701,
# 2702 vacant forever. No new deferral in this batch.

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {}
for n in list(range(1311, 1331)):
    if str(n) in ENTRIES and ENTRIES[str(n)]:
        TAQRIB[n] = ENTRIES[str(n)][0]["text"]
# entry 1325 carries page-break junk in taqrib_entries.json; clean text
# verified on shamela 8609/93 directly:
TAQRIB[1325] = "الحسين ابن طلحة مجهول من الثامنة قد"
assert len(TAQRIB) == 20, len(TAQRIB)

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
    parts[p] = json.load(open(f"{ROOT}/data/batch166_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch166_part{p}_full.json"))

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

# --- coordinator correction asserted: 2711 rank must be "غير مذكورة" ---
for r in merged:
    if r["n"] == 2711:
        assert r["rank"] == "وثقه النسائي", (r["n"], r["rank"])
        r["rank"] = "غير مذكورة"
        for a in r["alerts"]:
            if a["name"] == "الرتبة من توثيق النسائي":
                a["name"] = "الرتبة غير مذكورة"
        assert any(a["name"] == "الرتبة غير مذكورة" for a in r["alerts"]), r["n"]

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
    if "_part" in f or "_trim" in f or f.endswith("batch166.json"):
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
json.dump(trimmed, open(f"{ROOT}/data/batch166.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch166_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch166_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 166, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch166_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch166_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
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
print("WROTE data/batch166.json + archive + dropped report")
