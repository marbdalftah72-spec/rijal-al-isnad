#!/usr/bin/env python3
"""Coordinator merge for batch 162: parts A, B, B2, C, D, E, F, H, K
(Taqrib entries 1226-1257; narrators 2613-2634 except vacants
2620, 2626, 2628, 2629, 2631, 2632 - 16 narrators).
Run from ~/workspace/rijal_isnad. Usage: python3 merge_batch162.py

WALK (coordinator 2026-11-27, coverage pre-check + direct opens):
- written (16): 1228, 1229, 1231, 1237, 1238, 1239, 1240, 1242, 1243,
  1244, 1246, 1247, 1249, 1252, 1256, 1257.
- consumed entries: 1226-1257 (32 entries: 16 written + 10 covered +
  1 deferred by name (1245) + 5 tamyiz WITH numbered TK tarajim,
  HELD for batch 163 as its part A: 1232-1236 -> numbers 2635-2639).
- covered, NOT written (each verified from the covering batch file +
  the direct TK tarjama page head + the Taqrib entry text):
  1226 al-Hasan ibn al-Hasan ibn Ali <- 642 (batch40; TK 1215, iw 1286)
  1227 al-Hasan ibn Abi al-Hasan al-Basri <- 6 (batch1; TK 1216, iw 1287)
  1230 al-Hasan ibn Hammad ibn Kusayb Sajjada <- 1454 (TK 1219, iw 1290)
  1241 al-Hasan ibn al-Rabi' al-Bajali <- 1326 (batch82; TK 1230, iw 1302)
  1248 al-Hasan ibn Shuja' al-Balkhi <- 1539 (batch96; TK 1236, iw 1310)
  1250 al-Hasan ibn Salih ibn Hayy <- 165 (batch11; TK 1238, iw 1312)
  1251 al-Hasan ibn al-Sabbah al-Bazzar <- 1541 (batch96; TK 1239, iw 1313)
  1253 al-Hasan ibn Abd al-Aziz al-Jarwi <- 1587 (batch99; TK 1241, iw 1315)
  1254 al-Hasan ibn Ubayd Allah ibn Urwa <- 858 (batch53; TK 1242, iw 1316)
  1255 al-Hasan ibn Arafa <- 1497 (batch93; TK 1243, iw 1317)
- deferred BY NAME (new #38): 1245 al-Hasan ibn Sallam al-Wasiti -
  NO independent numbered TK tarjama (islamweb 1306 ends with TK 1233
  al-Ajali of entry 1244, and 1307 opens directly with TK 1234
  al-Hasan ibn Suhayl of entry 1246; no tarjama for al-Wasiti between
  them). Number 2626 was NOT assigned to him: the numbers follow the
  written order, and the vacancy pattern is: 2620 (1241 covered),
  2626 (1248 covered), 2628 (1250 covered), 2629 (1251 covered),
  2631 (1253 covered), 2632 (1254 covered). All vacants stay vacant.
- TAMYIZ WITH NUMBERED TK TARAJIM (coordinator decision 2026-11-27):
  entries 1232-1236 (the four mastur men called al-Hasan ibn Hammad
  + the fifth al-Saghani) EACH have an independent numbered TK tarjama
  marked [تمييز] with "روى عن / روى عنه" lists - verified by the
  coordinator himself on islamweb 1292 (head: "1221 - [تمييز] - الحسن
  بن حماد بن حمران المروزي العطار") and by part B on 1292-1296:
  1232 -> TK 1223 [تمييز] al-Bajali, iw 1294;
  1233 -> TK 1224 [تمييز] al-Muradi, iw 1295;
  1234 -> TK 1221 [تمييز] al-Hasan ibn Hammad ibn Hamran al-Marwazi
  al-Attar, iw 1292; 1235 -> TK 1222 [تمييز] Abu Ali al-Wasiti,
  iw 1293; 1236 -> TK 1225 [تمييز] al-Hasan ibn Hammad al-Saghani
  (al-Saghani with ghayn in al-Mizzi's head), iw 1296, printed 138.
  Per the scope rule (a narrator is numbered iff he has a TK/Taqrib
  tarjama) they ARE in scope and must be written - but their
  entry-order numbers (2616-2620) are already taken by written
  narrators, so they are written FIRST in batch 163 as numbers
  2635-2639 (out-of-order overflow, precedent: batch 151 overflow
  entry 990 written first as 2417). NOT deferred by name, NOT
  skipped: they have tarajim and (for 1234/1236) full names.
- 2616/2617: part B first failed to open islamweb 1298/1299 because
  it used line_start=1400 on 25/29-line pages; the repair part B2
  opened both from the start and wrote them. No source was ever
  inaccessible.
- TK NUMBERING (verified by direct page heads):
  TK = entry - 11 for entries 1228-1244; TK = entry - 12 from 1246
  (the shift is caused by entry 1245 having NO TK tarjama).
  islamweb offset drifts as unnumbered pages intervene: +71 to TK 1225
  (iw 1296), +72 from TK 1226 (iw 1298; page 1297 is an unnumbered
  referral: al-Hasan ibn Hayy is Ibn Salih ibn Hayy), +72 to TK 1230
  (iw 1302), +73 from TK 1231 (iw 1304; page 1303 is an unnumbered
  referral: al-Hasan ibn Abi al-Rabi' al-Jurjani is al-Hasan ibn Yahya
  ibn al-Ja'd), +73 to TK 1235 (iw 1308), +74 from TK 1236 (iw 1310;
  page 1309 is an unnumbered referral: al-Hasan ibn Shadhan).
  Full map: 1228->1217/1288, 1229->1218/1289, 1230->1219/1290,
  1231->1220/1291, 1232->1223/1294, 1233->1224/1295, 1234->1221/1292,
  1235->1222/1293, 1236->1225/1296, 1237->1226/1298, 1238->1227/1299,
  1239->1228/1300, 1240->1229/1301, 1241->1230/1302, 1242->1231/1304,
  1243->1232/1305, 1244->1233/1306, 1245->(no TK tarjama),
  1246->1234/1307, 1247->1235/1308, 1248->1236/1310, 1249->1237/1311,
  1250->1238/1312, 1251->1239/1313, 1252->1240/1314, 1253->1241/1315,
  1254->1242/1316, 1255->1243/1317, 1256->1244/1318, 1257->1245/1319.
  Taqrib pages (shamela 8609, verified by direct opens): /86
  (printed 160) holds entries 1227-1239; /87 (printed 161) holds
  1240-1253; /88 (printed 162) holds 1254-1267.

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
    ("A", 0, 1228, 1217, 1288, 86, 160),
    ("A", 1, 1229, 1218, 1289, 86, 160),
    ("B", 0, 1231, 1220, 1291, 86, 160),
    ("B2", 0, 1237, 1226, 1298, 86, 160),
    ("B2", 1, 1238, 1227, 1299, 86, 160),
    ("C", 0, 1239, 1228, 1300, 86, 160),
    ("C", 1, 1240, 1229, 1301, 87, 161),
    ("D", 0, 1242, 1231, 1304, 87, 161),
    ("D", 1, 1243, 1232, 1305, 87, 161),
    ("D", 2, 1244, 1233, 1306, 87, 161),
    ("E", 0, 1246, 1234, 1307, 87, 161),
    ("E", 1, 1247, 1235, 1308, 87, 161),
    ("F", 0, 1249, 1237, 1311, 87, 161),
    ("H", 0, 1252, 1240, 1314, 87, 161),
    ("K", 0, 1256, 1244, 1318, 88, 162),
    ("K", 1, 1257, 1245, 1319, 88, 162),
]
NUMBERS = [2613, 2614, 2615, 2616, 2617, 2618, 2619, 2621,
           2622, 2623, 2624, 2625, 2627, 2630, 2633, 2634]
COVERED = {1226: 642, 1227: 6, 1230: 1454, 1241: 1326, 1248: 1539,
           1250: 165, 1251: 1541, 1253: 1587, 1254: 858, 1255: 1497}
DEFERRED_BY_NAME = {1245: "الحسن بن سلم الواسطي"}
TAMYIZ_HELD = {1232: 1223, 1233: 1224, 1234: 1221, 1235: 1222, 1236: 1225}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {}
for n in range(1226, 1258):
    if str(n) in ENTRIES and ENTRIES[str(n)]:
        TAQRIB[n] = ENTRIES[str(n)][0]["text"]
assert len(TAQRIB) == 32, len(TAQRIB)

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
for p in ("A", "B", "B2", "C", "D", "E", "F", "H", "K"):
    parts[p] = json.load(open(f"{ROOT}/data/batch162_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch162_part{p}_full.json"))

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
    if "_part" in f or "_trim" in f or f.endswith("batch162.json"):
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

# --- COORDINATOR CORRECTION: 2614's chain member Abu Sabra al-Nakha'i
# (shaykh in the Tirmidhi 3222 chain) was dropped by the 6+6 trim and
# no part alert named him. Per the batch-161 precedent, a dropped chain
# member is documented by name in an alert, not silently dropped.
for r in merged:
    if r["n"] == 2614:
        r["alerts"].append({"name": "عضو سلسلة مسقط بالقطع",
            "note": "أبو سبرة النخعي شيخ الراوي في سلسلة حديث فروة بن مسيك عند الترمذي 3222 سقط من صندوق الشيوخ بقطع ستة زائد ستة وهو في القائمة الكاملة في أرشيف القوائم الكاملة"})
        print("CORRECTED 2614: documented dropped chain member Abu Sabra al-Nakha'i")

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
                        "القائمتان كاملتان بلا قطع", "القطع 6ـ6")]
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
json.dump(trimmed, open(f"{ROOT}/data/batch162.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch162_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch162_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 162, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch162_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch162_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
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
print("WROTE data/batch162.json + archive + dropped report")
