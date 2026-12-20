#!/usr/bin/env python3
"""Coordinator merge for batch 155: parts A, B, C, D
(Taqrib entries 1083-1102; narrators 2493, 2495-2497, 2500-2506, 2508-2512,
16 narrators).
Run from ~/workspace/rijal_isnad. Usage: python3 merge_batch155.py

WALK (coordinator 2026-11-26, coverage pre-check + scout + direct opens by parts):
- written: 1083, 1085, 1086, 1087, 1090, 1091, 1092, 1093, 1094, 1095,
  1096, 1098, 1099, 1100, 1101, 1102 (16 narrators).
- consumed entries: 1083-1102 (20 entries: 16 written + 2 covered +
  2 deferred by name).
- covered, NOT written (each verified by the part writer from the covering
  batch file + the direct TK tarjama page + the Taqrib entry text):
  1084 Habib ibn Abi Thabit <- 227 (batch15; thiqa faqih jalil, 3rd tabaqa,
  d. 119; kunya Abu Yahya);
  1097 Habib ibn al-Shahid al-Azdi <- 957 (batch59; thiqa thabit, 5th,
  d. 145, aged 66).
- deferred BY NAME (new #32, #33): 1088 Habib ibn Abi Habib al-Khartuti
  and 1089 Habib ibn Abi Habib al-Basri - tamyiz entries with NO independent
  TK tarjama at all (TK numbering jumps 1082 -> 1083); deferred list becomes
  20 numbers + 33 names.
- vacant numbers (never published): 2494 (1084), 2498 (1088), 2499 (1089),
  2507 (1097) - on the 2451/2453 precedent (batch 152).
- 1095 WRITTEN as 2505 and 1096 WRITTEN as 2506: tamyiz entries WITH
  independent numbered TK tarjamas (1088, 1089) ending "dhakarnahuma
  lil-tamyiz baynahum"; on the 2401/2429/2433/2452 precedent. 2505 has no
  "rawa an" list at all (Shurayh is not a shaykh of narration); 2506 has
  one shaykh (Bakr ibn Abd Allah al-Muzani) and one talmid (Mu'tamir).
- 1083 ends with symbol "tm" (al-Tirmidhi in al-Shama'il) - subsidiary
  symbol in scope, on the "bakh"/"kun"/"faq" precedent. 1099 "bakh" alone
  written as 2509, on the same precedent.
- referrals (not entries): "Habib ibn Khalad huwa Ibn Zayd ya'ti" after
  entry 1089 refers to entry 1091 (narrator 2501); "Habib ibn al-Shahid
  Abu Marzuq al-Tajibi al-Misri" in the kunas is another man.
- skipped out-of-scope: none.
- TK NUMBERING (verified by direct opens in this run):
  offset -5 for entries 1083-1087 (entry - 5 = TK tarjama); offset -7 for
  entries 1090-1102 (the two tarjama-less entries 1088/1089 shift it by 2).
  islamweb = TK + 63 throughout (TK 1078-1095 -> pages 1141-1158).
  Taqrib pages (shamela 8609): entries 1083-1091 on /76 (printed 150);
  entries 1092-1102 on /77 (printed 151).
- Entry 1091 text in tmp/taqrib_entries.json carries Shamela metadata noise
  ("4 al-hadith ..."); part B read the entry from the direct page instead.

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
    ("A", 0, 1083, 1078, 1141, 76, 150),
    ("A", 1, 1085, 1080, 1143, 76, 150),
    ("A", 2, 1086, 1081, 1144, 76, 150),
    ("A", 3, 1087, 1082, 1145, 76, 150),
    ("B", 0, 1090, 1083, 1146, 76, 150),
    ("B", 1, 1091, 1084, 1147, 76, 150),
    ("B", 2, 1092, 1085, 1148, 77, 151),
    ("B", 3, 1093, 1086, 1149, 77, 151),
    ("C", 0, 1094, 1087, 1150, 77, 151),
    ("C", 1, 1095, 1088, 1151, 77, 151),
    ("C", 2, 1096, 1089, 1152, 77, 151),
    ("C", 3, 1098, 1091, 1154, 77, 151),
    ("D", 0, 1099, 1092, 1155, 77, 151),
    ("D", 1, 1100, 1093, 1156, 77, 151),
    ("D", 2, 1101, 1094, 1157, 77, 151),
    ("D", 3, 1102, 1095, 1158, 77, 151),
]
# narrator number per ASSIGN row (writing order; 2479 and 2487 stay
# vacant - covered entries, never published)
NUMBERS = [2493, 2495, 2496, 2497, 2500, 2501, 2502, 2503, 2504, 2505,
           2506, 2508, 2509, 2510, 2511, 2512]
COVERED = {1084: 227, 1097: 957}
DEFERRED_BY_NAME = {1088: "Habib ibn Abi Habib al-Khartuti", 1089: "Habib ibn Abi Habib al-Basri"}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {}
for n in range(1083, 1103):
    if str(n) in ENTRIES and ENTRIES[str(n)]:
        TAQRIB[n] = ENTRIES[str(n)][0]["text"]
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
for p in ("A", "B", "C", "D"):
    parts[p] = json.load(open(f"{ROOT}/data/batch155_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch155_part{p}_full.json"))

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
json.dump(trimmed, open(f"{ROOT}/data/batch155.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch155_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch155_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 155, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch155_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch155_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch155.json + archive + dropped report")
