#!/usr/bin/env python3
"""Coordinator merge for batch 173: parts A, B, C, D.
Taqrib entries 1450-1471; narrators 2824-2839.

WALK (coverage pre-check verified by coordinator from data/batch*.json):
- written (16): 1450, 1451, 1452, 1455, 1457, 1458, 1459, 1460, 1461,
  1463, 1465, 1466, 1467, 1468, 1469, 1471.
- covered, NOT written (5): 1453 الحكم بن عتيبة <- 135 (batch 9);
  1456 الحكم بن عمرو الغفاري <- 357 (batch 22); 1462 الحكم بن موسى
  <- 1399 (batch 87); 1464 الحكم بن نافع <- 144 (batch 9);
  1470 حكيم بن حزام <- 306 (batch 20).
- deferred by name (1): 1454 الحكم بن عتيبة بن النهاس العجلي
  ("لا اعرف له رواية... تمييز") - NO independent numbered TK tarjama;
  mentioned only inside TK 1438 (iw 1529): "وليس بالحكم بن عتيبة بن
  النهاس العجلي الذي كان قاضيا بالكوفة، فان ذاك لم يرو عنه شيء من
  الحديث". Deferred per the 1391 precedent.
- TK NUMBERING (verified by direct page heads): the +89 offset of
  batch 171 broke twice. iw = TK + 91 from TK 1435 (1526) through
  TK 1449 (1540): 1450 -> 1435/1526, 1451 -> 1436/1527,
  1452 -> 1437/1528, [1453 -> 1438/1529 covered], [1454 no tarjama],
  1455 -> 1439/1530, [1456 -> 1440/1531 covered], 1457 -> 1441/1532,
  1458 -> 1442/1533, 1459 -> 1443/1534, 1460 -> 1444/1535,
  1461 -> 1445/1536, [1462 -> 1446/1537 covered], 1463 -> 1447/1538,
  [1464 -> 1448/1539 covered], 1465 -> 1449/1540. iw 1541 is an
  unnumbered wahm page ("ومن الاوهام: س: الحكم الزرقي"، صوابه مسعود
  بن الحكم), so from TK 1450 onward iw = TK + 92: 1466 -> 1450/1542,
  1467 -> 1451/1543, 1468 -> 1452/1544, 1469 -> 1453/1545,
  [1470 -> 1454/1546 covered], 1471 -> 1455/1547. Taqrib pages
  (shamela 8609): /101 (printed 175) holds entries 1442-1457;
  /102 (printed 176) holds 1458 onward.
- REFERRALS (documented, not written): 1465 tail "الحكم الزرقي
  صوابه مسعود بن الحكم" (the unnumbered iw 1541 wahm page); 1446
  tail in batch 172 "الحكم بن عبد الله بن خطاف ياتي في الكنى" does
  not apply here. 2833: بلال رؤي ولم يثبت شيخا. 2834: يحيى بن سعيد
  بن ابان الاموي قرين لا شيخ (في الاقران).
- TRIM 6+6: the parts already trimmed fame-first; the merge VERIFIES
  (chain-consistent: every chain member present in the full lists must
  survive in the trimmed lists, UNLESS the drop is documented by an
  alert naming the dropped man - precedents audit_batch86/109; NEVER
  drop mukhtalaf/mursal by trim) and appends the canonical pair of
  trim alerts + the dropped-names alert, stripping any part-written
  trim alert or false "complete lists" alert on trimmed narrators.
  LESSON batch 164: the dropped-names alert note used U+2014 - use
  tatweel instead. Trim wording "فادرح الاشهر ستة وستة" only when
  6+6 were actually included; otherwise state the actual counts.
"""
import json, copy, hashlib, re, unicodedata, glob

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page, provisional n)
ASSIGN = [
    ("A", 0, 1450, 1435, 1526, 101, 175, 2824),
    ("A", 1, 1451, 1436, 1527, 101, 175, 2825),
    ("A", 2, 1452, 1437, 1528, 101, 175, 2826),
    ("A", 3, 1455, 1439, 1530, 101, 175, 2827),
    ("B", 0, 1457, 1441, 1532, 101, 175, 2828),
    ("B", 1, 1458, 1442, 1533, 102, 176, 2829),
    ("B", 2, 1459, 1443, 1534, 102, 176, 2830),
    ("B", 3, 1460, 1444, 1535, 102, 176, 2831),
    ("C", 0, 1461, 1445, 1536, 102, 176, 2832),
    ("C", 1, 1463, 1447, 1538, 102, 176, 2833),
    ("C", 2, 1465, 1449, 1540, 102, 176, 2834),
    ("C", 3, 1466, 1450, 1542, 102, 176, 2835),
    ("D", 0, 1467, 1451, 1543, 102, 176, 2836),
    ("D", 1, 1468, 1452, 1544, 102, 176, 2837),
    ("D", 2, 1469, 1453, 1545, 102, 176, 2838),
    ("D", 3, 1471, 1455, 1547, 102, 176, 2839),
]
NUMBERS = list(range(2824, 2840))
COVERED = {1453: 135, 1456: 357, 1462: 1399, 1464: 144, 1470: 306}
DEFERRED_BY_NAME = {1454: "الحكم بن عتيبة بن النهاس العجلي"}
# WASTA_EXCLUDED: (final n, list, name) - dropped from the trimmed boxes
# although present in the full archive, because the narration is via an
# intermediary (not a direct shaykh); documented by a naming alert.
WASTA_EXCLUDED = set()

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {}
for n in [1450, 1451, 1452, 1455, 1457, 1458, 1459, 1460,
          1461, 1463, 1465, 1466, 1467, 1468, 1469, 1471]:
    if str(n) in ENTRIES and ENTRIES[str(n)]:
        TAQRIB[n] = ENTRIES[str(n)][0]["text"]
# entries with page-footer tails in taqrib_entries.json; clean text verified
# on the direct Shamela pages:
TAQRIB[1457] = "الحكم ابن فروخ اخره معجمة ابو بكار الغزال البصري ثقة من السادسة س"
TAQRIB[1465] = "الحكم ابن هشام ابن عبد الرحمن الثقفي مولاهم ابو محمد الكوفي نزيل دمشق صدوق من السابعة سق"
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
    parts[p] = json.load(open(f"{ROOT}/data/batch173_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch173_part{p}_full.json"))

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
    if "_part" in f or "_trim" in f or f.endswith("batch173.json"):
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
json.dump(trimmed, open(f"{ROOT}/data/batch173.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch173_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch173_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 173, "dropped": dropped_report, "wasta_excluded": wasta_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch173_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch173_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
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
print("WROTE data/batch173.json + archive + dropped report")
