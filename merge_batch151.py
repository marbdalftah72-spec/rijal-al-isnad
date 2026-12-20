#!/usr/bin/env python3
"""Coordinator merge for batch 151: parts A, B, C, D, E
(Overflow 990 first, then Taqrib entries 999-1019; narrators 2417-2433, 17 narrators).
Run from ~/workspace/rijal_isnad. Usage: python3 merge_batch151.py

WALK (coordinator 2026-11-26, coverage pre-check + direct opens by parts):
- written: 990 (overflow from batch 150), 999, 1000, 1001, 1002, 1005, 1006,
  1008, 1009, 1010, 1011, 1012, 1013, 1015, 1017, 1018, 1019 (17 narrators).
- consumed entries: 990 + 999-1019 (22 entries: 17 written + 4 covered + 1 deferred).
- covered, NOT written (each verified by the part writer from the covering
  batch file + the direct TK tarjama page + the Taqrib entry text, or from
  the covering batch's own audit record):
  1003 Hatim ghayr mansub <- 2416 (Taqrib itself: "ahsubu annahu Hatim ibn Siyah");
  1004 Hajib ibn Sulayman <- 1614 (batch100);
  1007 Hajib ibn al-Walid <- 1416 (batch88);
  1014 al-Harith ibn al-Harith al-Ash'ari <- 394 (batch25).
- deferred BY NAME (no number consumed): 1016 al-Harith ibn Hatib al-Ansari
  (#29) - no independent tarjama in Tahdhib al-Kamal at all (islamweb 1065 is
  TK 1013 al-Jamhi, 1066 is TK 1014 Hassan, contiguous); Taqrib itself ends
  his entry with "tamyiz"; al-Isaba says "la riwaya lahu". His assigned
  number 2429 was NEVER published (batch 151 undelivered), so it is
  reassigned to al-Muhasibi (1009) below; the deferred man is recorded by
  NAME only in the deferred list (20 numbers + 29 names).
- TAMYIZ RULING (coordinator): entries 1009 al-Muhasibi and 1010 al-Sinjari
  ARE written, as 2429 and 2433, on the batch-150 precedent of 2401
  (Taqrib 967 tamyiz, independent numbered TK tarjama 965, written as 2401;
  "al-tamyiz sabab al-ifrad la nafyuh" - audit150_partA.md). Both have
  independent numbered TK tarajim (1007, 1008) with full "rawa 'an / rawa
  'anhu" lists, read on the direct pages by part E. They sit AFTER 2428 in
  number order (their Taqrib position precedes 1011, but numbers follow
  writing order; precedent: deferred 967/969 written first as 2401-2402).
  Batch 151 therefore has 17 narrators, not 16 - documented, not hidden.
- the referral "al-Harith ibn al-Barsa' huwa Ibn Malik ya'ti" between 1012
  and 1013 is a cross-reference, not an entry (TK tarjama without number,
  islamweb 1061).
- skipped out-of-scope: none. No tamyiz-only entry without a TK tarjama in
  this span except 1016 (deferred by name, above).
- TK NUMBERING (verified by direct opens in this run):
  offset -2 for the whole span (990<-988 ... 1015<-1013); offset -3 from 1017
  (1017<-1014, 1018<-1015, 1019<-1016) because entry 1016 has no TK tarjama
  and the numbering skips it. islamweb = TK + 50 for 990-1013 (1038-1065),
  then +52 (1066-1068) after the unnumbered al-Barsa' referral consumed
  page 1061. Taqrib pages (shamela 8609): 990 on /69 (printed 143);
  999-1002 and 1005 on /70 (printed 144); 1006-1018 on /71 (printed 145);
  1019 on /72 (printed 146). Pages 1048, 1056 returned the volume index
  first; tarjama read from the foot of the same page (precedent 2291).
- entries 990 and 1016 are MISSING from tmp/taqrib_entries.json (merged
  lines); their verbatim texts are taken from audit151_partA.md (990) and
  audit151_partD.md (1016) and added to tmp/taqrib_entries.json by this run.

TRIM 6+6: the parts already trimmed fame-first; the merge VERIFIES
(chain-consistent: every chain member present in the full lists must survive
in the trimmed lists, UNLESS the drop is documented by an alert naming the
dropped man - precedents audit_batch86/109: a hadith chain passing through
a trim-dropped shaykh/talmid stays, documented in the audit and preserved
in the full archive; here 2420 Ziyad ibn Yahya and 2422 Abd al-Samad ibn
Abd al-Warith, both thabit, both documented by name in alerts; NEVER drop
mukhtalaf/mursal) and appends the canonical pair of trim alerts + the
dropped-names alert, stripping any false "complete lists" alert the parts
wrote on trimmed narrators.

RANK/TABAQA CHECKS (documented precedents):
- rank "mukhtalaf fi suhbatihi" (2426 literal; 2432 literal) accepted;
  precedent: 11 earlier narrators (480, 481, 504, 513, 530, 1867, 2097,
  2102, 2294, 2296, 2299).
- tabaqa "al-tabaqa al-ula - al-sahaba" for 2426 accepted although the entry
  says only "mukhtalaf fi suhbatihi": precedent 480 Jundub al-Khayr, same
  wording, same tabaqa (audit151_partC.md).
- tabaqa "ghayr madhkura" (2432) accepted; precedent 2097/2102.
- tabaqa "al-tabaqa al-ula - al-sahaba" for 2425/2428/2430 accepted when the
  entry says "sahabi"; precedent 479/480/504.
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 990, 988, 1038, 69, 143),
    ("A", 1, 999, 997, 1047, 70, 144),
    ("A", 2, 1000, 998, 1048, 70, 144),
    ("A", 3, 1001, 999, 1049, 70, 144),
    ("B", 0, 1002, 1000, 1050, 70, 144),
    ("B", 1, 1005, 1003, 1053, 70, 144),
    ("B", 2, 1006, 1004, 1054, 71, 145),
    ("B", 3, 1008, 1006, 1056, 71, 145),
    ("C", 0, 1011, 1009, 1059, 71, 145),
    ("C", 1, 1012, 1010, 1060, 71, 145),
    ("C", 2, 1013, 1011, 1062, 71, 145),
    ("C", 3, 1015, 1013, 1065, 71, 145),
    ("D", 0, 1017, 1014, 1066, 71, 145),
    ("D", 1, 1018, 1015, 1067, 71, 145),
    ("D", 2, 1019, 1016, 1068, 72, 146),
    ("E", 0, 1009, 1007, 1057, 71, 145),
    ("E", 1, 1010, 1008, 1058, 71, 145),
]
# narrator number per ASSIGN row (writing order; 2429 and 2433 are the tamyiz men)
NUMBERS = [2417, 2418, 2419, 2420, 2421, 2422, 2423, 2424, 2425, 2426, 2427,
           2428, 2430, 2431, 2432, 2429, 2433]
COVERED = {1003: 2416, 1004: 1614, 1007: 1416, 1014: 394}
DEFERRED_BY_NAME = {1016: "الحارث بن حاطب الأنصاري"}

# verbatim Taqrib texts for entries missing from tmp/taqrib_entries.json
# (merged lines; 990 from audit151_partA.md, 1016 from audit151_partD.md,
# both read off shamela 8609/69 and 8609/71)
FALLBACK_TAQRIB = {
    990: "الجلاح بضم ولام خفيفة وآخره مهملة أبو كثير المصري مولى الأمويين صدوق من السادسة مات سنة عشرين ومائة م د ت س",
    1016: "الحارث ابن حاطب ابن عمرو ابن عبيد الانصاري صحابي اخر رده النبي من بدر ووهم من خلطه بالذي قبله تمييز",
}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
# add the two missing entries to the parsed index for future runs
for n, txt in FALLBACK_TAQRIB.items():
    if str(n) not in ENTRIES or ENTRIES.get(str(n)) is None:
        ENTRIES[str(n)] = [{"line": 0, "text": txt}]
        print(f"ADDED missing entry {n} to tmp/taqrib_entries.json")
json.dump(ENTRIES, open(f"{ROOT}/tmp/taqrib_entries.json", "w"), ensure_ascii=False, indent=1)

TAQRIB = {}
for n in [990, 1009, 1010] + list(range(999, 1020)):
    if str(n) in ENTRIES and ENTRIES[str(n)]:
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
for p in ("A", "B", "C", "D", "E"):
    parts[p] = json.load(open(f"{ROOT}/data/batch151_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch151_part{p}_full.json"))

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
assert [r["n"] for r in merged] == list(range(2417, 2434)), [r["n"] for r in merged]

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
    elif r["_entry"] == 1012 and r["tabaqa"] == "الطبقة الأولى ـ الصحابة" \
            and "مختلف في صحبته" in t:
        tab_ok = True  # precedent 480 Jundub al-Khayr, same wording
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
# Exception (documented precedents audit_batch86/109): a chain member dropped
# by the 6+6 trim stays dropped ONLY if an alert names him (the hadith route
# is real; the full list in the archive preserves him). Otherwise fail.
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
json.dump(trimmed, open(f"{ROOT}/data/batch151.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch151_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch151_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 151, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch151_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch151_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch151.json + archive + dropped report")
