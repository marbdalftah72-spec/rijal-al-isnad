#!/usr/bin/env python3
"""Coordinator merge for batch 156: parts A, B, C, D
(Taqrib entries 1103-1121; narrators 2513-2528, 16 narrators).
Run from ~/workspace/rijal_isnad. Usage: python3 merge_batch156.py

WALK (coordinator 2026-11-26, coverage pre-check + direct opens):
- written: 1103, 1105, 1107, 1108, 1109, 1110, 1111, 1112, 1113, 1114,
  1116, 1117, 1118, 1120, 1121, 1122 (16 narrators).
- consumed entries: 1103-1122 (20 entries: 16 written + 4 covered +
  0 deferred by name).
- COVERAGE CORRECTION (part A, verified by coordinator from batch30.json
  and audit_batch30.md): entry 1106 Habib ibn Maslama al-Fihri is COVERED
  by narrator 481 (batch30; TK 1099; rank "mukhtalaf fi suhbatihi",
  tabaqa "al-tabaqa al-ula - al-sahaba", d. 42). The coordinator's initial
  exact-match coverage check missed it because narrator 481's name carries
  the laqab "al-Fihri". Number 2515 stays VACANT, never published.
  Lesson: coverage checks must match by substring/laqab, not exact name.
- covered, NOT written (each verified by the part writer from the covering
  batch file + the direct TK tarjama page + the Taqrib entry text):
  1104 Habib ibn Muhammad al-Ajami <- 857 (batch53; thiqa abid, 6th tabaqa);
  1106 Habib ibn Maslama al-Fihri <- 481 (batch30; TK 1099; mukhtalaf fi
  suhbatihi, d. 42);
  1115 Habib al-Mu'allim <- 904 (batch56; saduq, 6th, kunya Abu Muhammad,
  mawla Ma'qil ibn Yasar);
  1119 Hajjaj ibn Artat <- 964 (batch60; saduq kathir al-khata wa-l-tadlis,
  7th, d. 145).
- deferred BY NAME: none new. Deferred list stays 20 numbers + 33 names.
- 1110 WRITTEN as 2519: tamyiz entry WITH an independent numbered TK
  tarjama (1103, islamweb 1166) ending "dhakarnahu lil-tamyiz baynahuma";
  on the 2401/2429/2433/2452 precedent (and 2505/2506 in batch 155).
  Its TK text: "1103 - Habib ibn Yasar. Yarwi an Sulayman al-A'mash.
  Qala Ibn Abi Hatim, an abihi: la a'rifuhu. Dhakarnahu lil-tamyiz
  baynahuma." Shaykh al-A'mash alone; jarh is Abu Hatim "la a'rifuhu".
- 1122 Hajjaj ibn Hajjaj al-Aslami (tamyiz) WRITTEN as 2529 (part E):
  TK tarjama 1115 (islamweb 1178) exists, text ends "dhakarnahu
  lil-tamyiz baynahuma"; on the 2401/2429/2433/2452 precedent. Its TK
  text: "1115 - Hajjaj ibn Hajjaj al-Aslami, wa-kana imamahum. Yarwi
  an abihi... wa-yarwi anhu Shu'ba ibn al-Hajjaj. Wa-huwa muta'akhkhir
  an al-ladhi qablahu. Dhakarnahu lil-tamyiz baynahuma."
- skipped out-of-scope: none.
- TK NUMBERING (verified by direct opens in this run):
  offset -7 for entries 1103-1122 (entry - 7 = TK tarjama); covered
  entries have TK tarjamas too so the offset does not shift.
  islamweb = TK + 63 throughout (TK 1096-1115 -> pages 1159-1178).
  Taqrib pages (shamela 8609): entries 1103-1106 on /77 (printed 151);
  entries 1107-1122 on /78 (printed 152).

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
    ("A", 0, 1103, 1096, 1159, 77, 151),
    ("A", 1, 1105, 1098, 1161, 77, 151),
    ("A", 2, 1107, 1100, 1163, 78, 152),  # part A wrote 3 only: 1106 covered <- 481
    ("B", 0, 1108, 1101, 1164, 78, 152),
    ("B", 1, 1109, 1102, 1165, 78, 152),
    ("B", 2, 1110, 1103, 1166, 78, 152),
    ("B", 3, 1111, 1104, 1167, 78, 152),
    ("C", 0, 1112, 1105, 1168, 78, 152),
    ("C", 1, 1113, 1106, 1169, 78, 152),
    ("C", 2, 1114, 1107, 1170, 78, 152),
    ("C", 3, 1116, 1109, 1172, 78, 152),
    ("D", 0, 1117, 1110, 1173, 78, 152),
    ("D", 1, 1118, 1111, 1174, 78, 152),
    ("D", 2, 1120, 1113, 1176, 78, 152),
    ("D", 3, 1121, 1114, 1177, 78, 152),
    ("E", 0, 1122, 1115, 1178, 78, 152),
]
# narrator number per ASSIGN row (writing order; 2515 stays vacant -
# entry 1106 covered by 481, never published)
NUMBERS = [2513, 2514, 2516, 2517, 2518, 2519, 2520, 2521, 2522, 2523,
           2524, 2525, 2526, 2527, 2528, 2529]
COVERED = {1104: 857, 1106: 481, 1115: 904, 1119: 964}
DEFERRED_BY_NAME = {}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {}
for n in range(1103, 1123):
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
for p in ("A", "B", "C", "D", "E"):
    parts[p] = json.load(open(f"{ROOT}/data/batch156_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch156_part{p}_full.json"))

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
json.dump(trimmed, open(f"{ROOT}/data/batch156.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch156_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch156_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 156, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch155_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch156_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch156.json + archive + dropped report")
