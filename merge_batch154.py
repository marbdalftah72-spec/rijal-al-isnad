#!/usr/bin/env python3
"""Coordinator merge for batch 154: parts A, B, C, D, E
(Taqrib entries 1064-1082; narrators 2474-2478, 2480-2486, 2488-2492,
17 narrators - 1075 was WRITTEN, not deferred, so the batch has 17,
on the batch 152 precedent of 18).
Run from ~/workspace/rijal_isnad. Usage: python3 merge_batch154.py

WALK (coordinator 2026-11-26, coverage pre-check + direct opens by parts):
- written: 1064, 1065, 1066, 1067, 1068, 1070, 1071, 1072, 1073, 1074,
  1075, 1076, 1078, 1079, 1080, 1081, 1082 (17 narrators).
- consumed entries: 1064-1082 (19 entries: 17 written + 2 covered +
  0 deferred).
- covered, NOT written (each verified by the part writer from the covering
  batch file + the direct TK tarjama page + the Taqrib entry text):
  1069 Hibban ibn Hilal <- 1299 (batch81; rank thiqa thabit, 9th tabaqa,
  d. 216; kunya Abu Habib);
  1077 Hibban ibn Musa ibn Sawwar <- 1412 (batch88; thiqa, 10th, d. 233).
- deferred BY NAME: none new in this batch. Deferred list stays
  20 numbers + 31 names.
- vacant numbers (never published): 2479 (1069), 2487 (1077) - on the
  2451/2453 precedent (batch 152).
- 1075 WRITTEN as 2485: "Hibban ibn Atiyya al-Sulami" HAS an independent
  numbered TK tarjama (1070, islamweb 1133, "1070 - (kh): Hibban ibn
  Atiyya al-Sulami"); Taqrib's "la a'rif lahu riwaya" explains his empty
  lists, not the absence of a tarjama; written with empty lists, rank
  "ghayr madhkurah", chain of mention not narration, on the Uways
  al-Qarani (525) precedent.
- 1078 WRITTEN as 2488: tamyiz entry WITH an independent numbered TK
  tarjama (1073, islamweb 1136), text ends "dhakarnahu lil-tamyiz
  baynahuma"; on the 2401/2429/2433/2452 precedent. He is a different man
  from Hibban ibn Musa ibn Sawwar (1412), as batch 88's audit states.
- 1071 "bakh" alone written as 2481, 1073/1074 "bakh" alone as 2483/2484,
  1082 "bakh q" as 2492 - in scope per the subsidiary-symbol ruling
  (precedent "faq", batch 99).
- referrals (not entries): "Hazim ibn Muhammad al-Abdi" = Khazim
  al-Anazi (islamweb 1122, between TK 1060 and 1061); "Hamid ibn
  Isma'il" = Hatim ibn Isma'il (islamweb 1124, between TK 1061 and
  1062). islamweb 1135 (TK 1072, entry 1077's tarjama) not opened
  directly - its owner is covered; number inferred from the 1134/1136
  sequence.
- skipped out-of-scope: none.
- TK NUMBERING (verified by direct opens in this run):
  offset -5 throughout (entry - 5 = TK tarjama) for entries 1064-1082.
  islamweb = TK + 63 in this range (TK 1059-1077 -> pages 1120-1140,
  with the two unnumbered referral pages 1122/1124 shifting the run).
  Taqrib pages (shamela 8609): entries 1064-1076 on /75 (printed 149);
  entries 1077-1082 on /76 (printed 150).
- Entry 1070 was MISSING from tmp/taqrib_entries.json (merged line,
  like 984/986/990/1016 before); its literal text was verified by part B
  from the direct Shamela 8609/75 reading and is inserted here:
  "hban abn was' abn hban abn mnqdh abn 'mrw alansary thm almazny
  almdny sdwq mn alkhamsh m d t q".

TRIM 6+6: the parts already trimmed fame-first; the merge VERIFIES
(chain-consistent: every chain member present in the full lists must survive
in the trimmed lists, UNLESS the drop is documented by an alert naming the
dropped man - precedents audit_batch86/109; here 2486 Yazid ibn Abi Ziyad
(shaykh) and Bakr ibn Yahya ibn Zaban (talmid), chain members of Ibn
Maja 270, documented by name in the "عضوا السلسلة المسقطان بالقطع"
alert; NEVER drop mukhtalaf/mursal) and appends the canonical pair of
trim alerts + the dropped-names alert, stripping any part-written trim
alert ("القطع 6ـ6") or false "complete lists" alert on trimmed narrators.

RANK/TABAQA CHECKS (documented precedents):
- rank "sahabi" (2455, 2470) with tabaqa "al-tabaqa al-ula - al-sahaba":
  precedent 479/480/504.
- rank "majhul al-hal" (2457): literal from the Taqrib entry itself.
- rank "thiqa thabit abid" (2467), "thiqa faqih" (2468): literal from
  the Taqrib entries.
- ranks "thiqa" (2454, 2473), "majhul" (2456, 2471), "saduq" (2458,
  2463), "saduq yahim" (2460), "matruk" (2461), "da'if" (2462, 2466):
  all literal from the Taqrib entries.
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 1064, 1059, 1120, 75, 149),
    ("A", 1, 1065, 1060, 1121, 75, 149),
    ("A", 2, 1066, 1061, 1123, 75, 149),
    ("A", 3, 1067, 1062, 1125, 75, 149),
    ("A", 4, 1068, 1063, 1126, 75, 149),
    ("B", 0, 1070, 1065, 1128, 75, 149),
    ("B", 1, 1071, 1066, 1129, 75, 149),
    ("B", 2, 1072, 1067, 1130, 75, 149),
    ("C", 0, 1073, 1068, 1131, 75, 149),
    ("C", 1, 1074, 1069, 1132, 75, 149),
    ("C", 2, 1075, 1070, 1133, 75, 149),
    ("C", 3, 1076, 1071, 1134, 75, 149),
    ("D", 0, 1078, 1073, 1136, 76, 150),
    ("D", 1, 1079, 1074, 1137, 76, 150),
    ("D", 2, 1080, 1075, 1138, 76, 150),
    ("E", 0, 1081, 1076, 1139, 76, 150),
    ("E", 1, 1082, 1077, 1140, 76, 150),
]
# narrator number per ASSIGN row (writing order; 2479 and 2487 stay
# vacant - covered entries, never published)
NUMBERS = [2474, 2475, 2476, 2477, 2478, 2480, 2481, 2482, 2483, 2484,
           2485, 2486, 2488, 2489, 2490, 2491, 2492]
COVERED = {1069: 1299, 1077: 1412}
DEFERRED_BY_NAME = {}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
# entry 1070 is missing from the json (merged line); literal text verified
# by part B from the direct Shamela 8609/75 reading:
ENTRIES["1070"] = [{"line": 2054, "text": "حبان ابن واسع ابن حبان ابن منقذ ابن عمرو الانصاري ثم المازني المدني صدوق من الخامسة م د ت ق"}]
TAQRIB = {}
for n in range(1064, 1083):
    if str(n) in ENTRIES and ENTRIES[str(n)]:
        TAQRIB[n] = ENTRIES[str(n)][0]["text"]
assert len(TAQRIB) == 19, len(TAQRIB)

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
    parts[p] = json.load(open(f"{ROOT}/data/batch154_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch154_part{p}_full.json"))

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
json.dump(trimmed, open(f"{ROOT}/data/batch154.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch154_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch154_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 154, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch154_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch154_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch154.json + archive + dropped report")
