#!/usr/bin/env python3
"""Coordinator merge for batch 160: parts A, B, C, D, E, F, G
(Taqrib entries 1188-1207; narrators 2579-2595 except vacant 2588, 16 narrators).
Run from ~/workspace/rijal_isnad. Usage: python3 merge_batch160.py

WALK (coordinator 2026-11-26, coverage pre-check + direct opens):
- written: 1170 (part A, held over from batch 158), 1171, 1172, 1173,
  1174, 1176, 1177, 1178, 1179, 1180, 1181, 1182, 1183, 1185, 1186,
  1187 (16 narrators).
- consumed entries: 1170-1187 (18 entries: 16 written + 2 covered).
- covered, NOT written (each verified from the covering batch file +
  the direct TK tarjama page + the Taqrib entry text):
  1175 Harmala ibn Yahya al-Tujibi <- 190 (batch12; TK 1166, islamweb 1229);
  1184 Hariz ibn Uthman al-Rahbi <- 954 (batch60; TK 1175, islamweb 1239).
- deferred BY NAME (new): none expected in this batch; the parts report
  any deferral and the coordinator substitutes the next entry.
- 1172 WRITTEN as 2565: Harmala ibn Abd Allah al-Tamimi HAS an
  independent numbered TK tarjama (1163, islamweb 1227, printed 542-543),
  so the Taqrib note "it is said he is Harmala ibn Iyas" is an identity
  dispute only, documented in part B notes and in the audit; he is NOT
  the same person as 1171 (TK 1162, islamweb 1226).
- TK NUMBERING (verified by direct opens; TK = Taqrib entry - 9):
  islamweb offset drifts as unnumbered pages intervene: +63 to TK 1161,
  +64 for TK 1162-1169 (1226-1233), +65 for TK 1170-1172 (1235-1237;
  page 1234 is mostly index, page 1238 an unnumbered referral,
  Harith ibn Qubaysa), +66 from TK 1173 (1239-1244). Every page head
  was verified directly by the parts.
  1170->1161/1224, 1171->1162/1226, 1172->1163/1227, 1173->1164/1228,
  1174->1165/1229, 1176->1167/1231, 1177->1168/1232, 1178->1169/1233,
  1179->1170/1235, 1180->1171/1236, 1181->1172/1237, 1182->1173/1239,
  1183->1174/1240, 1185->1176/1242, 1186->1177/1243, 1187->1178/1244.
  (1175->1166/1230, 1184->1175/1241 are the covered entries' TK pages,
  opened for coverage verification.)
  Taqrib pages (shamela 8609, verified by direct opens): shamela /81
  (printed 155) ends at entry 1173; shamela /82 (printed 156) holds
  entries 1174-1184; shamela /83 (printed 157) holds entries 1185-1187.

TRIM 6+6: the parts already trimmed fame-first; the merge VERIFIES
(chain-consistent: every chain member present in the full lists must survive
in the trimmed lists, UNLESS the drop is documented by an alert naming the
dropped man - precedents audit_batch86/109; NEVER drop mukhtalaf/mursal) and
appends the canonical pair of trim alerts + the dropped-names alert,
stripping any part-written trim alert or false "complete lists" alert on
trimmed narrators.
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 1188, 1179, 1245, 83, 157),
    ("A", 1, 1189, 1180, 1246, 83, 157),
    ("A", 2, 1190, 1181, 1247, 83, 157),
    ("B", 0, 1191, 1182, 1248, 83, 157),
    ("B", 1, 1192, 1183, 1249, 83, 157),
    ("B", 2, 1193, 1184, 1250, 83, 157),
    ("C", 0, 1195, 1186, 1252, 83, 157),
    ("C", 1, 1196, 1187, 1254, 83, 157),
    ("C", 2, 1198, 1189, 1257, 84, 158),
    ("D", 0, 1200, 1190, 1258, 84, 158),
    ("D", 1, 1201, 1191, 1259, 84, 158),
    ("E", 0, 1202, 1192, 1260, 84, 158),
    ("E", 1, 1203, 1193, 1261, 84, 158),
    ("F", 0, 1205, 1195, 1263, 84, 158),
    ("F", 1, 1206, 1196, 1264, 84, 158),
    ("G", 0, 1207, 1197, 1265, 84, 158),
]
# narrator number per ASSIGN row (writing order; 1194, 1197, 1204 covered;
# 1199 deferred by name, so 2588 stays VACANT and is never reused)
NUMBERS = [2579, 2580, 2581, 2582, 2583, 2584, 2585, 2586, 2587, 2589,
           2590, 2591, 2592, 2593, 2594, 2595]
COVERED = {1194: 1146, 1197: 463, 1204: 819}
DEFERRED_BY_NAME = {1199: "حسان بن حسان الواسطي"}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {}
for n in range(1188, 1208):
    if str(n) in ENTRIES and ENTRIES[str(n)]:
        TAQRIB[n] = ENTRIES[str(n)][0]["text"]
# 1190-1192 have no own keys in taqrib_entries.json (embedded in 1189);
# texts below are verbatim from the direct Shamela 8609/83 page, as recorded
# in parts A and B notes (verified by the parts against the live page).
TAQRIB[1190] = "حزم بسكون الزاي ابن أبي حزم القطعي بضم القاف وفتح الطاء أبو عبد الله البصري صدوق يهم من السابعة مات سنة خمس وسبعين خ"
TAQRIB[1191] = "حزم ابن أبي كعب الأنصاري السلمي بفتحتين المدني صحابي قليل الحديث د"
TAQRIB[1192] = "حزن بوزن الذي قبله لكن آخره نون ابن أبي وهب ابن عمرو ابن عائذ ابن عمران ابن مخزوم صحابي استشهد باليمامة وهو جد سعيد ابن المسيب خ د"
assert len(TAQRIB) == 20, len(TAQRIB)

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
for p in ("A", "B", "C", "D", "E", "F", "G"):
    parts[p] = json.load(open(f"{ROOT}/data/batch160_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch160_part{p}_full.json"))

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
        tab_ok = True  # Sahaba are Ibn Hajar's first tabaqa by definition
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
        # chain-consistent: chain members present in the full lists survive,
        # unless an alert documents the drop by name.
        chain_txt = " ".join(r.get("chain", []))
        alert_txt = " ".join(a.get("name", "") + " " + a.get("note", "")
                             for a in r.get("alerts", []))
        for e in f[lst]:
            if norm(e["name"]) in norm(chain_txt) and e["name"] not in tnames:
                assert norm(e["name"]) in norm(alert_txt), \
                    (n, lst, "chain member dropped WITHOUT documenting alert:", e["name"])
                print(f"CHAIN-DROP-DOCUMENTED {n} {lst}: {e['name']} (alert names him)")
    if trimmed_any:
        # strip any false "complete lists" claim the part wrote, then add
        # the canonical pair of trim alerts (batch 144 precedent).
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
json.dump(trimmed, open(f"{ROOT}/data/batch160.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch160_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch160_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 160, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch160_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch160_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch160.json + archive + dropped report")
