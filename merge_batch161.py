#!/usr/bin/env python3
"""Coordinator merge for batch 161: parts A, B, C, D, E
(Taqrib entries 1208-1225; narrators 2596-2612 except vacant 2603, 16 narrators).
Part F (entries 1228-1229, narrators 2613-2614) is HELD OVER to batch 162.
Run from ~/workspace/rijal_isnad. Usage: python3 merge_batch161.py

WALK (coordinator 2026-11-26/27, coverage pre-check + direct opens):
- written: 1208, 1209, 1210, 1211, 1212, 1213, 1214, 1216, 1217, 1218,
  1219, 1220, 1221, 1222, 1223, 1225 (16 narrators).
- consumed entries: 1208-1225 (18 entries: 16 written + 1 covered
  (1224) + 1 deferred (1215)). Entries 1226-1227 are covered but NOT
  consumed yet: they belong to batch 162's walk, together with the
  held-over 1228-1229.)
- covered, NOT written (each verified from the covering batch file +
  the direct TK tarjama page head + the Taqrib entry text):
  1224 al-Hasan ibn al-Harr ibn al-Hakam <- 870 (batch54; TK 1213,
  islamweb 1284, head "الحسن بن الحر بن الحكم النخعي");
  1226 al-Hasan ibn al-Hasan ibn Ali <- 642 (batch40; TK 1215,
  islamweb 1286, head "الحسن بن الحسن بن علي بن أبي طالب");
  1227 al-Hasan ibn Abi al-Hasan al-Basri <- 6 (batch1; TK 1216,
  islamweb 1287, head "الحسن بن أبي الحسن واسمه يسار البصري").
  (1226 and 1227 are verified now but consumed by batch 162's walk.)
- deferred BY NAME (new #37): 1215 al-Hasan ibn Bishr al-Sulami,
  qadi of Nishapur - NO independent numbered TK tarjama (islamweb 1273
  head is TK 1204 al-Hasan ibn Bishr ibn Salm of entry 1214, and 1274
  head is TK 1205 al-Hasan ibn Bakr of entry 1216; the Sulami appears
  in print only after tarjama 1205 in "ومما يستدرك للتمييز" unnumbered).
  Number 2603 stays VACANT and is never reused.
- 1208 WRITTEN as 2596: Hassan shaykh of Dharr HAS an independent
  numbered TK tarjama (1198, islamweb 1266, head "1198 - حسان، غير
  منسوب", shaykh of Dharr) - verified by part A by direct open.
- TK NUMBERING (verified by direct page heads):
  TK = entry - 10 for entries 1208-1214; TK = entry - 11 from 1216
  (the shift is caused by entry 1215 having NO TK tarjama - NOT by
  1208, as part D wrongly claimed in one alert of narrator 2607; that
  alert text is CORRECTED here in the merge).
  islamweb offset drifts as unnumbered pages intervene: +68 to TK 1203
  (1269-1271), +69 from TK 1204 (1273; page 1272 is an unnumbered
  referral: al-Hasan ibn A'yan is al-Hasan ibn Muhammad ibn A'yan),
  +70 from TK 1207 (1277; page 1276 is an unnumbered wahm page),
  +71 from TK 1212 (1283; page 1282 unreadable/unnumbered).
  Full map: 1208->1198/1266, 1209->1199/1267, 1210->1200/1268,
  1211->1201/1269, 1212->1202/1270, 1213->1203/1271, 1214->1204/1273,
  1216->1205/1274, 1217->1206/1275, 1218->1207/1277, 1219->1208/1278,
  1220->1209/1279, 1221->1210/1280, 1222->1211/1281, 1223->1212/1283,
  1225->1214/1285. (1224->1213/1284, 1226->1215/1286, 1227->1216/1287,
  1228->1217/1288, 1229->1218/1289, 1230->1219/1290, 1231->1220/1291.)
  Taqrib pages (shamela 8609, verified by direct opens): shamela /84
  (printed 158) holds entries 1198-1214; shamela /85 (printed 159)
  holds entries 1215-1227; shamela /86 (printed 160) holds 1228-1229.

TRIM 6+6: the parts already trimmed fame-first; the merge VERIFIES
(chain-consistent: every chain member present in the full lists must
survive in the trimmed lists, UNLESS the drop is documented by an alert
naming the dropped man - precedents audit_batch86/109; NEVER drop
mukhtalaf/mursal) and appends the canonical pair of trim alerts +
the dropped-names alert, stripping any part-written trim alert or
false "complete lists" alert on trimmed narrators.
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 1208, 1198, 1266, 84, 158),
    ("A", 1, 1209, 1199, 1267, 84, 158),
    ("A", 2, 1210, 1200, 1268, 84, 158),
    ("B", 0, 1211, 1201, 1269, 84, 158),
    ("B", 1, 1212, 1202, 1270, 84, 158),
    ("B", 2, 1213, 1203, 1271, 84, 158),
    ("B", 3, 1214, 1204, 1273, 84, 158),
    ("C", 0, 1216, 1205, 1274, 85, 159),
    ("C", 1, 1217, 1206, 1275, 85, 159),
    ("C", 2, 1218, 1207, 1277, 85, 159),
    ("D", 0, 1219, 1208, 1278, 85, 159),
    ("D", 1, 1220, 1209, 1279, 85, 159),
    ("D", 2, 1221, 1210, 1280, 85, 159),
    ("D", 3, 1222, 1211, 1281, 85, 159),
    ("E", 0, 1223, 1212, 1283, 85, 159),
    ("E", 1, 1225, 1214, 1285, 85, 159),
]
# narrator number per ASSIGN row (writing order; 1224 covered; 1215
# deferred by name, so 2603 stays VACANT and is never reused)
NUMBERS = [2596, 2597, 2598, 2599, 2600, 2601, 2602, 2604,
           2605, 2606, 2607, 2608, 2609, 2610, 2611, 2612]
COVERED = {1224: 870, 1226: 642, 1227: 6}
DEFERRED_BY_NAME = {1215: "الحسن بن بشر السلمي قاضي نيسابور"}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {}
for n in range(1208, 1226):
    if str(n) in ENTRIES and ENTRIES[str(n)]:
        TAQRIB[n] = ENTRIES[str(n)][0]["text"]
assert len(TAQRIB) == 18, len(TAQRIB)

def norm(s):
    s = unicodedata.normalize('NFKC', s or '')
    s = s.replace('ی', 'ي').replace('ك', 'ك').replace('ک', 'ك').replace('ى', 'ي')
    s = re.sub(r'[ً-ٰٟـ]', '', s)
    s = s.replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ؤ', 'و').replace('ئ', 'ي')
    s = s.replace('ء', '')  # hamza spelling varies (يخطئ vs يخطيء)
    s = s.replace('ابي', 'ابو').replace('ابا', 'ابو')
    s = re.sub(r'\bبن\b', 'ابن', s)
    s = re.sub(r'ا{2,}', 'ا', s)
    s = re.sub(r'\s+', ' ', s)
    return s.strip()

parts = {}
fulls = {}
for p in ("A", "B", "C", "D", "E"):
    parts[p] = json.load(open(f"{ROOT}/data/batch161_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch161_part{p}_full.json"))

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

# --- COORDINATOR CORRECTION: part D's alert on 2607 wrongly claims entry
# 1208 (Hassan shaykh of Dharr) has no numbered TK tarjama. Part A proved
# the opposite by direct open (islamweb 1266 head: "1198 - حسان، غير
# منسوب", shaykh of Dharr). The -10 -> -11 shift is caused by entry 1215
# (no TK tarjama), not by 1208. Fix the alert text in place.
for r in merged:
    if r["n"] == 2607:
        for a in r["alerts"]:
            if a["name"] == "تصحيح خريطة الترقيم في هذا المدى":
                a["note"] = ("الأرقام المتوقعة في التكليف كانت الترجمة 1209 وإسلام ويب 1277 لكن رأس الصفحة المباشرة أثبت أن 1277 ترجمة 1207 الحسن بن ثابت وأن ترجمته هو 1208 على إسلام ويب 1278 فالمزي يساوي المدخل ناقص 11 في هذا المدى وإسلام ويب يساوي الترجمة زائد 70 والانزياح سببه المدخل 1215 الحسن بن بشر السلمي بلا ترجمة مرقمة عند المزي لا المدخل 1208 حسان شيخ لذر فله ترجمة مستقلة مرقمة 1198 على إسلام ويب 1266")
                print("CORRECTED 2607 numbering alert (1208 HAS tarjama 1198; shift caused by 1215)")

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

# --- no duplicate names inside the batch; no n collision with earlier batches ---
import glob
seen_names = set()
for r in merged:
    assert r["name"] not in seen_names, (r["n"], "dup name in batch", r["name"])
    seen_names.add(r["name"])
old_ns = set()
for f in sorted(glob.glob(f"{ROOT}/data/batch*.json")):
    if "_part" in f or "_trim" in f or f.endswith("batch161.json"):
        continue
    try:
        d = json.load(open(f))
    except Exception:
        continue
    narrs = d if isinstance(d, list) else d.get("narrators", [])
    for x in narrs:
        old_ns.add(x.get("number") or x.get("n"))
assert not (set(NUMBERS) & old_ns), (set(NUMBERS) & old_ns)
print("no duplicate names / no n collision OK")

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
json.dump(trimmed, open(f"{ROOT}/data/batch161.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch161_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch161_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 161, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch161_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch161_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch161.json + archive + dropped report")

# --- HOLD OVER part F (entries 1228-1229, narrators 2613-2614) to batch 162 ---
hold = json.load(open(f"{ROOT}/data/batch161_partF.json"))
hold_full = json.load(open(f"{ROOT}/data/full_lists_archive/batch161_partF_full.json"))
assert [r["n"] for r in hold] == [2613, 2614]
for r, f in zip(hold, hold_full):
    assert r["name"] == f["name"]
    assert r["chain"][r["hi"]] == r["name"]
json.dump(hold, open(f"{ROOT}/data/batch162_partA.json", "w"), ensure_ascii=False, indent=1)
json.dump(hold_full, open(f"{ROOT}/data/full_lists_archive/batch162_partA_full.json", "w"), ensure_ascii=False, indent=1)
print("HELD OVER data/batch162_partA.json (2613-2614, entries 1228-1229) for batch 162")
