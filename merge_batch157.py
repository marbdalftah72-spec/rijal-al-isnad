#!/usr/bin/env python3
"""Coordinator merge for batch 157: parts A, B, C, D, E
(Taqrib entries 1123-1148; narrators 2530-2538, 2540-2546, 16 narrators).
Run from ~/workspace/rijal_isnad. Usage: python3 merge_batch157.py

WALK (coordinator 2026-11-26, coverage pre-check + direct opens + scouts):
- written: 1127, 1128, 1129, 1130, 1132, 1134, 1137, 1138,
  1139, 1142, 1143, 1144, 1145, 1146, 1147, 1148 (16 narrators).
- consumed entries: 1123-1148 (26 entries: 16 written + 8 covered +
  2 deferred by name). Number 2539 stays VACANT, never published
  (entry 1140 covered; on the 2515 precedent of batch 156).
- covered, NOT written (each verified from the covering batch file +
  the direct TK tarjama page + the Taqrib entry text):
  1123 Hajjaj ibn Hajjaj al-Bahili <- 868 (batch54; TK 1116, islamweb 1179);
  1124 Hajjaj ibn Hassan <- 967 (batch60; TK 1117, islamweb 1180);
  1125 Hajjaj ibn Dinar <- 968 (batch60; TK 1118, islamweb 1181);
  1126 Hajjaj ibn Abi Zaynab <- 966 (batch60; TK 1119, islamweb 1182);
  1131 Hajjaj ibn Abi Uthman <- 965 (batch60; TK 1123, islamweb 1186);
  1133 Hajjaj ibn Farafisa <- 969 (batch60; TK 1125, islamweb 1188);
  1135 Hajjaj ibn Muhammad al-Masisi <- 208 (batch13; TK 1127, islamweb 1190);
  1140 Hajjaj ibn Abi Ya'qub (Ibn al-Sha'ir) <- 1571 (batch98; TK 1131,
  islamweb 1194). COVERAGE CORRECTION (part C, verified by coordinator
  from batch98.json + audit_batch98.md line 21 + siyar scan line 46):
  the coordinator's initial substring check missed it because Taqrib
  names him "Hajjaj ibn Abi Ya'qub Yusuf ibn Hajjaj" (by his father's
  kunya) while narrator 1571 is filed as "Hajjaj ibn Yusuf ibn Hajjaj
  ... al-ma'ruf bi-Ibn al-Sha'ir" - identical rank (thiqa hafiz),
  11th tabaqa, d. 259, and audit_batch98.md states entry 1140
  explicitly. Lesson: coverage matching must also try the name with
  "ibn Abi X" kunya segments dropped and match on the laqab
  (Ibn al-Sha'ir), not only on the first tokens.
- deferred BY NAME (new): #34 entry 1136 Hajjaj ibn Muhammad al-Khawlani
  al-Himsi (no independent TK tarjama at all: TK 1127 = entry 1135 on
  islamweb 1190 and TK 1128 = entry 1137 on islamweb 1191, no number
  between them); #35 entry 1141 Hajjaj ibn Yusuf al-Thaqafi al-Amir
  (tamyiz, "laysa bi-ahl an yurwa anhu": no independent TK tarjama:
  TK 1131 = entry 1140 Ibn al-Sha'ir on islamweb 1194, then TK 1132 =
  entry 1128 on islamweb 1195 and TK 1133 = entry 1142 on islamweb
  1196, no number between 1131 and 1132 for him). Deferred list
  becomes 20 numbers + 35 names.
- 1128 WRITTEN as 2531 (not deferred): Taqrib says "lam yadhkurhu
  al-Mizzi" but al-Mizzi DID give him an independent numbered tarjama
  (1132, islamweb 1195) headed "Hajjaj, worker of Umar ibn Abd
  al-Aziz over al-Rabadha", ending "fa-yahtamil an yakuna hadha
  wa-Allahu a'lam"; Taqrib itself identifies him as that worker.
  The identification with Hajjaj ibn Safwan rests on Abu Hatim's
  statement quoted by al-Mizzi; documented in alerts.
- 1146 WRITTEN as 2544: independent numbered TK tarjama (1137,
  islamweb 1200, printed 477) headed "Hajjar al-Adawi", with shaykh
  Ali ibn Abi Talib and talmid al-Hakam ibn Jahl inside the text
  itself (no separate rawa an/anhu lists); the tarjama itself notes
  the alternative isnad via Hujayya ibn Adi, matching Taqrib's
  "qil huwa Hujayya ibn Adi".
- 1142 WRITTEN as 2540: TK tarjama 1133 (islamweb 1196, tail), headed
  "Hajjaj al-Darir", no separate lists; shaykh/talmid from the text.
- skipped out-of-scope: none.
- TK NUMBERING (verified by direct opens; NOT a constant offset in
  this range - al-Mizzi's order differs from Taqrib's order):
  1123->1116/1179, 1124->1117/1180, 1125->1118/1181, 1126->1119/1182,
  1127->1120/1183, 1128->1132/1195, 1129->1121/1184, 1130->1122/1185,
  1131->1123/1186, 1132->1124/1187, 1133->1125/1188, 1134->1126/1189,
  1135->1127/1190, 1137->1128/1191, 1138->1129/1192, 1139->1130/1193,
  1140->1131/1194, 1142->1133/1196, 1143->1134/1197, 1144->1135/1198,
  1145->1136/1199, 1146->1137/1200, 1147->1138/1201, 1148->1139/1202.
  (1136 and 1141 have no TK tarjama; islamweb = TK + 63 throughout.)
  Taqrib pages (shamela 8609, CORRECTED by parts A/B/D from direct opens):
  shamela /78 (printed 152) ends at entry 1125; entries 1126-1142
  are on /79 (printed 153); entries 1143-1148 are on /80
  (printed 154; printed 154 starts at entry 1143).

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
    ("A", 0, 1127, 1120, 1183, 79, 153),
    ("A", 1, 1128, 1132, 1195, 79, 153),
    ("A", 2, 1129, 1121, 1184, 79, 153),
    ("A", 3, 1130, 1122, 1185, 79, 153),
    ("B", 0, 1132, 1124, 1187, 79, 153),
    ("B", 1, 1134, 1126, 1189, 79, 153),
    ("B", 2, 1137, 1128, 1191, 79, 153),
    ("B", 3, 1138, 1129, 1192, 79, 153),
    ("C", 0, 1139, 1130, 1193, 79, 153),
    ("C", 1, 1142, 1133, 1196, 79, 153),
    ("C", 2, 1143, 1134, 1197, 80, 154),
    ("D", 0, 1144, 1135, 1198, 80, 154),
    ("D", 1, 1145, 1136, 1199, 80, 154),
    ("D", 2, 1146, 1137, 1200, 80, 154),
    ("D", 3, 1147, 1138, 1201, 80, 154),
    ("E", 0, 1148, 1139, 1202, 80, 154),
]
# narrator number per ASSIGN row (writing order; no vacant numbers in
# this batch - 1136 and 1141 are deferred BY NAME, they consume no n)
NUMBERS = [2530, 2531, 2532, 2533, 2534, 2535, 2536, 2537,
           2538, 2540, 2541, 2542, 2543, 2544, 2545, 2546]
COVERED = {1123: 868, 1124: 967, 1125: 968, 1126: 966,
           1131: 965, 1133: 969, 1135: 208, 1140: 1571}
DEFERRED_BY_NAME = {1136: "حجاج بن محمد الخولاني الحمصي",
                    1141: "حجاج بن يوسف بن أبي عقيل الثقفي الأمير"}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {}
for n in range(1123, 1149):
    if str(n) in ENTRIES and ENTRIES[str(n)]:
        TAQRIB[n] = ENTRIES[str(n)][0]["text"]
assert len(TAQRIB) == 26, len(TAQRIB)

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
    parts[p] = json.load(open(f"{ROOT}/data/batch157_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch157_part{p}_full.json"))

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
json.dump(trimmed, open(f"{ROOT}/data/batch157.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch157_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch157_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 157, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch157_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch157_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch157.json + archive + dropped report")
