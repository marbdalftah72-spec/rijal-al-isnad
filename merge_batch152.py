#!/usr/bin/env python3
"""Coordinator merge for batch 152: parts A, B, C, D, E
(Taqrib entries 1020-1042; narrators 2434-2449 + 2450 + 2452, 18 narrators).
Run from ~/workspace/rijal_isnad. Usage: python3 merge_batch152.py

WALK (coordinator 2026-11-26, coverage pre-check + direct opens by parts):
- written: 1020, 1021, 1022, 1023, 1024, 1026, 1030, 1031, 1032, 1033,
  1034, 1035, 1036, 1038, 1039, 1040, 1041, 1042 (18 narrators).
- consumed entries: 1020-1042 (23 entries: 18 written + 3 covered + 2 deferred).
- covered, NOT written (each verified by the part writer from the covering
  batch file + the direct TK tarjama page + the Taqrib entry text):
  1025 al-Harith ibn Suwayd <- 557 (batch35);
  1028 al-Harith ibn Abd Allah ibn Abi Rabi'a al-Qabba' <- 570 (batch36);
  1029 al-Harith ibn Abd Allah al-A'war <- 556 (batch35).
  (1043 al-Harith ibn Qays al-Ju'fi <- 535, batch33, verified by part E as
  the boundary check for batch 153; NOT consumed here.)
- deferred BY NAME (no number consumed; new names #30 and #31):
  1027 al-Harith ibn Shibl al-Basri - tamyiz entry; no independent numbered
  TK tarjama (TK 1023 is Shubayl, 1024 is al-Qabba', contiguous; the
  tarjama head of Shubayl itself says "wa-yuqal Ibn Shibl aydan"; the
  printed margin (Fiqh school 40342/5/238) says the Basri's tarjama is in
  al-Tarikh al-Kabir, al-Kamil and al-Mizan, not in Tahdhib al-Kamal).
  1037 al-Harith ibn Amr al-Bahili - tamyiz entry; no independent numbered
  TK tarjama (islamweb 1086 expected for him is TK 1033 al-Ansari; the
  sequence 1084-1087 is contiguous with no gap; the head of TK 1032
  itself merges al-Sahmi and al-Bahili: "min Sahm Bahila la Sahm Quraysh").
  Both go to the deferred list BY NAME (20 numbers + 31 names); the
  2401/2429/2433 tamyiz precedent does NOT apply because it rested on
  independent numbered TK tarajim, which these two lack. Provisional
  numbers 2451 (1027) and 2453 (1037) were never published and stay vacant.
- 1021 WRITTEN as 2450: the "sad" symbol is Abu Dawud's "Fada'il
  al-Ansar" (Taqrib introduction: "wa-fi Fada'il al-Ansar (sad)") - a
  subsidiary work, not one of the Six Books - but he HAS an independent
  numbered TK tarjama (1018, islamweb 1070), so he is written like the
  "bakh"/"kun" entries, not skipped. His one hadith "man ahabba
  al-Ansar" is verified at Ahmad 17258 and al-Tabarani al-Kabir 3357.
- 1034 WRITTEN as 2452: tamyiz entry WITH an independent numbered TK
  tarjama (1030, islamweb 1083 - the page returned the volume index first
  and the tarjama was read from its foot, precedent 2291), with full
  "rawa 'an / rawa 'anhu" lists; on the 2401/2429/2433 precedent.
- 1032 (bakh alone) written as 2441, in scope per the subsidiary-symbol
  ruling (precedent "faq", batch 99). His two "shuyukh" (Wathila ibn
  al-Asqa' and Umm al-Darda') are ru'ya only: they stay in the FULL lists
  (they are in al-Mizzi's "rawa 'an" list) but are NOT in the trimmed
  shuyukh boxes, documented by the "ru'ya la sama'" alert which names
  them both (chain-consistency: Umm al-Darda' opens his chain).
- referrals (not entries): "al-Harith ibn Abd Allah ibn Aws" between 1026
  and 1028; "al-Harith ibn Abd al-Rahman Abu Hind [ya'ti] fi al-Kuna"
  after 1031; three referrals after 1041 (Abu al-Judi, Abu Waqid,
  Ibn Awn = Ibn Amr al-Thaqafi 1039). The three after 1041 consume
  islamweb pages 1090-1092 with no TK number.
- skipped out-of-scope: none.
- TK NUMBERING (verified by direct opens in this run):
  offset -3 for entries 1020-1026 (1020<-1017 ... 1026<-1023);
  offset -4 for entries 1028-1036 (1027 has no TK tarjama);
  offset -5 for entries 1038-1042 (1037 has no TK tarjama).
  islamweb = TK + 52 for TK 1017-1032 (pages 1069-1084), then +53 for
  TK 1033-1036 (pages 1086-1089) after one unnumbered page, then 1093
  for TK 1037 (three unnumbered referral pages 1090-1092 intervene).
  Taqrib pages (shamela 8609): entries 1020-1032 on /72 (printed 146);
  entries 1033-1042 on /73 (printed 147).

TRIM 6+6: the parts already trimmed fame-first; the merge VERIFIES
(chain-consistent: every chain member present in the full lists must survive
in the trimmed lists, UNLESS the drop is documented by an alert naming the
dropped man - precedents audit_batch86/109; here 2448 al-Ala' ibn Abd
al-Jabbar al-Attar, and 2441 Wathila/Umm al-Darda' under the ru'ya alert;
NEVER drop mukhtalaf/mursal) and appends the canonical pair of trim alerts
+ the dropped-names alert, stripping any false "complete lists" alert the
parts wrote on trimmed narrators.

RANK/TABAQA CHECKS (documented precedents):
- rank "sahabi" (2450, 2444, 2445) with tabaqa "al-tabaqa al-ula -
  al-sahaba": precedent 479/480/504.
- rank "waththaqahu al-jumhur" (2448): the Taqrib entry itself says so.
- rank "layyin al-hadith" (2435), "maqbul" (2434, 2436, 2441), "majhul"
  (2446, 2452), "saduq yahim" (2439, 2443), "saduq yukhti'" (2442),
  "da'if" (2447), "thiqa" (2438, 2449), "saduq" (2437, 2440): all literal
  from the Taqrib entries.
- tabaqa "ghayr madhkura": none in this batch (all 18 have a tabaqa).
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 1020, 1017, 1069, 72, 146),
    ("A", 1, 1022, 1019, 1071, 72, 146),
    ("A", 2, 1023, 1020, 1072, 72, 146),
    ("A", 3, 1021, 1018, 1070, 72, 146),
    ("B", 0, 1024, 1021, 1073, 72, 146),
    ("B", 1, 1026, 1023, 1075, 72, 146),
    ("C", 0, 1030, 1026, 1078, 72, 146),
    ("C", 1, 1031, 1027, 1079, 72, 146),
    ("C", 2, 1032, 1028, 1080, 72, 146),
    ("C", 3, 1033, 1029, 1082, 73, 147),
    ("C", 4, 1034, 1030, 1083, 73, 147),
    ("D", 0, 1035, 1031, 1084, 73, 147),
    ("D", 1, 1036, 1032, 1085, 73, 147),
    ("D", 2, 1038, 1033, 1086, 73, 147),
    ("E", 0, 1039, 1034, 1087, 73, 147),
    ("E", 1, 1040, 1035, 1088, 73, 147),
    ("E", 2, 1041, 1036, 1089, 73, 147),
    ("E", 3, 1042, 1037, 1093, 73, 147),
]
# narrator number per ASSIGN row (writing order; 2450 and 2452 are the
# late-confirmed entries, 2451 and 2453 stay vacant - deferred tamyiz men)
NUMBERS = [2434, 2435, 2436, 2450, 2437, 2438, 2439, 2440, 2441, 2442,
           2452, 2443, 2444, 2445, 2446, 2447, 2448, 2449]
COVERED = {1025: 557, 1028: 570, 1029: 556}
DEFERRED_BY_NAME = {1027: "الحارث بن شبل البصري",
                    1037: "الحارث بن عمرو الباهلي"}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {}
for n in range(1020, 1043):
    if str(n) in ENTRIES and ENTRIES[str(n)]:
        TAQRIB[n] = ENTRIES[str(n)][0]["text"]
assert len(TAQRIB) == 23, len(TAQRIB)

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
    parts[p] = json.load(open(f"{ROOT}/data/batch152_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch152_part{p}_full.json"))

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
assert [r["n"] for r in merged] == list(range(2434, 2450)) + [2450, 2452], [r["n"] for r in merged]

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
                        "القائمتان كاملتان بلا قطع")]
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
json.dump(trimmed, open(f"{ROOT}/data/batch152.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch152_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch152_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 152, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch152_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch152_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch152.json + archive + dropped report")
