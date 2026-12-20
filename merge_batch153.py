#!/usr/bin/env python3
"""Coordinator merge for batch 153: parts A, B, C, D, E, F
(Taqrib entries 1043-1063; narrators 2454-2458, 2460-2463, 2466-2468,
2470-2473, 16 narrators).
Run from ~/workspace/rijal_isnad. Usage: python3 merge_batch153.py

WALK (coordinator 2026-11-26, coverage pre-check + direct opens by parts):
- written: 1044, 1045, 1046, 1047, 1048, 1050, 1051, 1052, 1053, 1056,
  1057, 1058, 1060, 1061, 1062, 1063 (16 narrators).
- consumed entries: 1043-1063 (21 entries: 16 written + 5 covered + 0 deferred).
- covered, NOT written (each verified by the part writer from the covering
  batch file + the direct TK tarjama page + the Taqrib entry text):
  1043 al-Harith ibn Qays al-Ju'fi <- 535 (batch33; TK 1038, islamweb 1094);
  1049 al-Harith ibn Maskin <- 1508 (batch94; TK 1044, islamweb 1101);
  1054 al-Harith ibn Nawfal <- 427 (batch27);
  1055 al-Harith ibn Hisham <- 632 (batch39);
  1059 al-Harith ibn Ya'qub <- 932 (batch58; TK 1054, islamweb 1113).
- deferred BY NAME: none new in this batch. Deferred list stays
  20 numbers + 31 names.
- vacant numbers (never published): 2459 (1049), 2464 (1054), 2465 (1055),
  2469 (1059) - on the 2451/2453 precedent (batch 152).
- 1053 WRITTEN as 2463: tamyiz entry WITH an independent numbered TK
  tarjama (1048, islamweb 1106), text ends "dhakarnahu lil-tamyiz
  baynahuma"; on the 2401/2429/2433/2452 precedent.
- 1061 WRITTEN as 2471: "al-Harith 'an Ali" - Ibn Abi Hatim suggested he
  may be al-Harith ibn Nawfal (427), but he HAS an independent numbered
  TK tarjama (1056, "al-Harith jadd Sulayman ibn Abd Allah ibn
  al-Harith"), so he is written per the PLAN ruling on "yahtamil an
  yakun huwa" entries (independent TK tarjama = write).
- 1045 "bakh" alone written as 2455, in scope per the subsidiary-symbol
  ruling (precedent "faq", batch 99).
- referrals (not entries): "al-Harith ibn Qays al-Asadi" (islamweb 1095,
  between TK 1038 and 1039); "al-Harith ibn Waqish" (islamweb 1110,
  between TK 1051 and 1052); "al-Harith al-A'war huwa Ibn Abd Allah"
  and "al-Harith al-Ukli huwa Ibn Yazid" (islamweb 1114, 1115, between
  TK 1054 and 1055).
- skipped out-of-scope: none.
- TK NUMBERING (verified by direct opens in this run):
  offset -5 throughout (entry - 5 = TK tarjama) for entries 1044-1063.
  islamweb = TK + 57 for TK 1039-1042 (pages 1096-1099), then +57 for
  TK 1043-1044 (1100, 1101), then +58 for TK 1045-1048 (1103-1106)
  after one unnumbered page (1102), then +58 for TK 1051 (1109),
  then +59 for TK 1052-1053 (1111, 1112) after referral page 1110,
  then +61 for TK 1055-1058 (1116-1119) after referral pages 1114-1115.
  Taqrib pages (shamela 8609): entries 1044-1047 on /73 (printed 147);
  entries 1048-1061 on /74 (printed 148); entries 1062-1063 on /75
  (printed 149).
- NOTE for batch 154: entry 1070 is MISSING from tmp/taqrib_entries.json
  (merged line, like 984/986/990/1016 before); the next coordinator must
  add its literal text from the part's direct reading of Shamela 8609.

TRIM 6+6: the parts already trimmed fame-first; the merge VERIFIES
(chain-consistent: every chain member present in the full lists must survive
in the trimmed lists, UNLESS the drop is documented by an alert naming the
dropped man - precedents audit_batch86/109; here 2473 Furat ibn Hayyan
al-Ajli, a chain member of Abu Dawud 2652, documented by name in the
alerts; NEVER drop mukhtalaf/mursal) and appends the canonical pair of
trim alerts + the dropped-names alert, stripping any false "complete
lists" alert the parts wrote on trimmed narrators.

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
    ("A", 0, 1044, 1039, 1096, 73, 147),
    ("A", 1, 1045, 1040, 1097, 73, 147),
    ("A", 2, 1046, 1041, 1098, 73, 147),
    ("A", 3, 1047, 1042, 1099, 73, 147),
    ("B", 0, 1048, 1043, 1100, 74, 148),
    ("B", 1, 1050, 1045, 1103, 74, 148),
    ("B", 2, 1051, 1046, 1104, 74, 148),
    ("C", 0, 1052, 1047, 1105, 74, 148),
    ("C", 1, 1053, 1048, 1106, 74, 148),
    ("D", 0, 1056, 1051, 1109, 74, 148),
    ("D", 1, 1057, 1052, 1111, 74, 148),
    ("D", 2, 1058, 1053, 1112, 74, 148),
    ("E", 0, 1060, 1055, 1116, 74, 148),
    ("E", 1, 1061, 1056, 1117, 74, 148),
    ("F", 0, 1062, 1057, 1118, 75, 149),
    ("F", 1, 1063, 1058, 1119, 75, 149),
]
# narrator number per ASSIGN row (writing order; 2459, 2464, 2465, 2469
# stay vacant - covered entries, never published)
NUMBERS = [2454, 2455, 2456, 2457, 2458, 2460, 2461, 2462, 2463, 2466,
           2467, 2468, 2470, 2471, 2472, 2473]
COVERED = {1043: 535, 1049: 1508, 1054: 427, 1055: 632, 1059: 932}
DEFERRED_BY_NAME = {}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {}
for n in range(1043, 1064):
    if str(n) in ENTRIES and ENTRIES[str(n)]:
        TAQRIB[n] = ENTRIES[str(n)][0]["text"]
assert len(TAQRIB) == 21, len(TAQRIB)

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
for p in ("A", "B", "C", "D", "E", "F"):
    parts[p] = json.load(open(f"{ROOT}/data/batch153_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch153_part{p}_full.json"))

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
json.dump(trimmed, open(f"{ROOT}/data/batch153.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch153_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch153_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 153, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch153_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch153_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch153.json + archive + dropped report")
