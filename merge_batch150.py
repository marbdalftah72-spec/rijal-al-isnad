#!/usr/bin/env python3
"""Coordinator merge for batch 150: parts A, B, C, D
(Deferred 967 + 969 first, then Taqrib entries 981-997; narrators 2401-2416).
Run from ~/workspace/rijal_isnad. Usage: python3 merge_batch150.py

WALK (coordinator 2026-11-26, coverage pre-check + direct opens by parts):
- written: 967, 969 (deferred-by-name #29/#30, data from audit149_partB.md,
  re-verified on direct pages in this run), 981, 982, 983, 984, 985, 986,
  987, 989, 990->NO (see below), 991, 992, 993, 995, 996, 997.
- consumed entries: 967, 969 (deferred), 981-997 (17 entries: 14 written
  + 3 covered). Total consumed span: 967, 969, 981-997.
- covered, NOT written (each verified by the part writer from the covering
  batch file + the direct TK tarjama page + the Taqrib entry text, or from
  the covering batch's own audit record):
  988 Juwayriya ibn Asma <- 1020 (batch63/149 audits);
  994 Hatim ibn Ismail <- 1138 (audit_batch71 says "al-Taqrib 994");
  998 Hatim ibn Abi Saghir <- 903 (batch56).
- 989 Juwayriya ibn Qudama is NOT Jariya ibn Qudama (2332): separate
  numbered TK tarajim (987 vs 886), different lists, ranks and symbols;
  written as 2410 (part C, full evidence in audit150_partC.md).
- 990 al-Jallah Abu Kathir al-Misri: NOT written (part C's fixed quota);
  direct pages opened (TK 988, islamweb 1038, printed 177-178; Taqrib
  8609/69), NOT covered, has an independent tarjama; full data saved in
  audit150_partC.md for batch 151. CORRECTION: his name is al-Jallah,
  not Lahiq as the assignment draft said. He is the OVERFLOW (fayd)
  for batch 151, not a new deferred name.
- deferred list UNCHANGED: 20 numbers + 28 names (967 #29 and 969 #30
  are now written as 2401/2402, so the name list drops from 30 to 28).
  NEXT: batch 151 writes overflow 990 al-Jallah first (2417), then
  resumes the walk at entry 999 (Hatim ibn Maymun).
- skipped out-of-scope: none. No tamyiz-only entries in this span.
- no inversions: numbers 2401-2416 follow entry order.
- TK NUMBERING (verified by direct opens in this run):
  offset -2 for the whole span (967<-965 ... 997<-995); islamweb =
  TK + 50 throughout (1015-1045). Taqrib pages (shamela 8609):
  entries 967, 969 on /68 (printed 142); 981-991 on /69 (printed 143);
  992-997 on /70 (printed 144). Pages 1031, 1033 returned the volume
  index first; tarjama read from the foot of the same page (precedent
  2291). Entries 984 and 986 are MISSING from tmp/taqrib_entries.json
  (merged lines); their verbatim texts are taken from audit150_partB.md
  (shamela 8609/69) and added to tmp/taqrib_entries.json by this run.

TRIM 6+6: the parts already trimmed fame-first; the merge VERIFIES
(chain-consistent: every chain member present in the full lists must
survive in the trimmed lists; NEVER drop mukhtalaf/mursal) and appends
the canonical pair of trim alerts + the dropped-names alert, stripping
any false "complete lists" alert the parts wrote on trimmed narrators.

RANK/TABAQA CHECKS (documented precedents):
- rank "ghayr madhkura" (2402) accepted: the Taqrib gives no rank at
  all; precedent 2099/2102/2104.
- rank "mukhtalaf fi suhbatihi" (2407 literal in the entry; 2412 from
  "wa-qila lahu suhba") accepted; precedent: 11 earlier narrators
  (480, 481, 504, 513, 530, 1867, 2097, 2102, 2294, 2296, 2299).
- tabaqa "al-tabaqa al-ula - al-sahaba" for 2412/2413 accepted when the
  entry says "sahabi" or "lahu suhba" (2412: "mukhadram... wa-qila lahu
  suhba"); precedent 479/480/504.
- tabaqa "ghayr madhkura" (2402, 2407, 2411) accepted; precedent
  2097/2102.
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 967, 965, 1015, 68, 142),
    ("A", 1, 969, 967, 1017, 68, 142),
    ("A", 2, 981, 979, 1029, 69, 143),
    ("A", 3, 982, 980, 1030, 69, 143),
    ("B", 0, 983, 981, 1031, 69, 143),
    ("B", 1, 984, 982, 1032, 69, 143),
    ("B", 2, 985, 983, 1033, 69, 143),
    ("B", 3, 986, 984, 1034, 69, 143),
    ("C", 0, 987, 985, 1035, 69, 143),
    ("C", 1, 989, 987, 1037, 69, 143),
    ("C", 2, 991, 989, 1039, 69, 143),
    ("C", 3, 992, 990, 1040, 70, 144),
    ("D", 0, 993, 991, 1041, 70, 144),
    ("D", 1, 995, 993, 1043, 70, 144),
    ("D", 2, 996, 994, 1044, 70, 144),
    ("D", 3, 997, 995, 1045, 70, 144),
]
# narrator number per ASSIGN row (entry order, no inversions)
NUMBERS = list(range(2401, 2417))
COVERED = {988: 1020, 994: 1138, 998: 903}
OVERFLOW_NEXT = {990: "الجلاح أبو كثير المصري"}

# verbatim Taqrib texts for entries missing from tmp/taqrib_entries.json
# (merged lines; from audit150_partB.md, read off shamela 8609/69)
FALLBACK_TAQRIB = {
    984: "جَوَّاب بتثقيل الواو وآخره موحدة ابن عبيد الله التيمي الكوفي صدوق رمي بالإرجاء من السادسة ر عس",
    986: "جَوْن بسكون الواو ابن قتادة ابن الأعور ابن ساعدة التميمي ثم السعدي البصري لم تصح صحبته ولأبيه صحبة وهو مقبول من الثانية د س",
}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
# add the two missing entries to the parsed index for future runs
for n, txt in FALLBACK_TAQRIB.items():
    if str(n) not in ENTRIES:
        ENTRIES[str(n)] = [{"line": 1878 if n == 984 else 1881, "text": txt}]
        print(f"ADDED missing entry {n} to tmp/taqrib_entries.json")
json.dump(ENTRIES, open(f"{ROOT}/tmp/taqrib_entries.json", "w"), ensure_ascii=False, indent=1)

TAQRIB = {}
for n in [967, 969] + list(range(981, 998)):
    if str(n) in ENTRIES:
        TAQRIB[n] = ENTRIES[str(n)][0]["text"]
TAQRIB.update(FALLBACK_TAQRIB)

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
    parts[p] = json.load(open(f"{ROOT}/data/batch150_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch150_part{p}_full.json"))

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
assert [r["n"] for r in merged] == list(range(2401, 2417)), [r["n"] for r in merged]

# --- verify rank/tabaqa against the Taqrib entry text itself ---
for r in merged:
    t = TAQRIB[r["_entry"]]
    rk = norm(r["rank"])
    if r["rank"] == "غير مذكورة":
        rank_ok = True  # Taqrib gives no rank at all; precedent 2099/2102/2104
    elif r["rank"] == "مختلف في صحبته":
        rank_ok = ("مختلف في صحبته" in norm(t) or "وقيل له صحبة" in t
                   or "لم تصح صحبته" in t)
    elif r["rank"] == "صحابي":
        rank_ok = ("صحبة" in norm(t) or "صحابي" in t)
    else:
        rank_ok = rk in norm(t)
    assert rank_ok, (r["n"], r["rank"], t)
    if r["tabaqa"] == "غير مذكورة":
        tab_ok = True  # documented convention, precedent 2097/2102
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
        # chain-consistent: chain members present in the full lists survive
        chain_txt = " ".join(r.get("chain", []))
        for e in f[lst]:
            if norm(e["name"]) in norm(chain_txt) and e["name"] not in tnames:
                raise AssertionError((n, lst, "chain member dropped:", e["name"]))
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
json.dump(trimmed, open(f"{ROOT}/data/batch150.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch150_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch150_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 150, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch150_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch150_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch150.json + archive + dropped report")
