#!/usr/bin/env python3
"""Coordinator merge for batch 158: parts A, B, C, D, E, F
(Taqrib entries 1149-1170; narrators 2547-2562, 16 narrators).
Run from ~/workspace/rijal_isnad. Usage: python3 merge_batch158.py

WALK (coordinator 2026-11-26, coverage pre-check + direct opens + scouts):
- written: 1150, 1151, 1152, 1153, 1154, 1155, 1157, 1158,
  1159, 1160, 1161, 1162, 1163, 1164, 1167, 1169 (16 narrators).
- consumed entries: 1149-1170 (22 entries: 16 written + 4 covered +
  1 passed by (1149, deferred by name since batch 81) + 1 written
  in the NEXT batch (1170 held as 2563, see below)). No vacant
  number in this batch: coverage was pre-checked before numbering.
- covered, NOT written (each verified from the covering batch file +
  the direct TK tarjama page + the Taqrib entry text):
  1156 Hudhayfa ibn al-Yaman <- 267 (batch17; TK 1147, islamweb 1210);
  1165 Harb ibn Shaddad <- 993 (batch62; TK 1156, islamweb 1219);
  1166 Harb ibn Abi al-Aaliya <- 992 (batch61; TK 1157, islamweb 1220);
  1168 Harb ibn Maymun al-Akbar <- 991 (batch61; TK 1159, islamweb 1222).
- 1169 WRITTEN as 2562 (part F): Harb ibn Maymun al-Asghar DOES have
  an independent numbered TK tarjama (1160, islamweb 1223, printed
  533-538, with rawa an/anhu lists and critics' statements), so the
  batch-61 record ("no independent TK tarjama") is WRONG on direct
  opening; corrected in part F notes and in the audit. Because 1169
  precedes 1170 in Taqrib order, 1170 (Harb ibn Wahshi, written by
  part E as 2562) is HELD for batch 159 as 2563 (files
  data/batch159_partA.json + full_lists_archive/batch159_partA_full.json
  + data/batch159_partA_notes.md); batch 158 keeps 16 narrators
  2547-2562 ending at entry 1169, and batch 159 resumes at entry 1170.
- deferred BY NAME (new): none in this batch. 1149 Hujayn ibn
  al-Muthanna was passed by (deferred by name since batch 81, no
  number consumed). Deferred list stays 20 numbers + 35 names.
- TK NUMBERING (verified by direct opens; constant offset -9 in this
  range: TK = Taqrib entry - 9; islamweb = TK + 63):
  1150->1141/1204, 1151->1142/1205, 1152->1143/1206, 1153->1144/1207,
  1154->1145/1208, 1155->1146/1209, 1157->1148/1211, 1158->1149/1212,
  1159->1150/1213, 1160->1151/1214, 1161->1152/1215, 1162->1153/1216,
  1163->1154/1217, 1164->1155/1218, 1167->1158/1221, 1169->1160/1223.
  (1156->1147/1210, 1165->1156/1219, 1166->1157/1220, 1168->1159/1222
  are the covered entries' TK pages, opened for coverage verification.)
  Taqrib pages (shamela 8609, verified by direct opens): shamela /80
  (printed 154) holds entries 1149-1158; shamela /81 (printed 155)
  holds entries 1159-1170.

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
    ("A", 0, 1150, 1141, 1204, 80, 154),
    ("A", 1, 1151, 1142, 1205, 80, 154),
    ("A", 2, 1152, 1143, 1206, 80, 154),
    ("A", 3, 1153, 1144, 1207, 80, 154),
    ("B", 0, 1154, 1145, 1208, 80, 154),
    ("B", 1, 1155, 1146, 1209, 80, 154),
    ("B", 2, 1157, 1148, 1211, 80, 154),
    ("C", 0, 1158, 1149, 1212, 80, 154),
    ("C", 1, 1159, 1150, 1213, 81, 155),
    ("C", 2, 1160, 1151, 1214, 81, 155),
    ("D", 0, 1161, 1152, 1215, 81, 155),
    ("D", 1, 1162, 1153, 1216, 81, 155),
    ("D", 2, 1163, 1154, 1217, 81, 155),
    ("D", 3, 1164, 1155, 1218, 81, 155),
    ("E", 0, 1167, 1158, 1221, 81, 155),
    ("F", 0, 1169, 1160, 1223, 81, 155),
]
# narrator number per ASSIGN row (writing order; 1149 passed by and
# 1170 held for batch 159, so no vacant numbers in this batch)
NUMBERS = [2547, 2548, 2549, 2550, 2551, 2552, 2553, 2554,
           2555, 2556, 2557, 2558, 2559, 2560, 2561, 2562]
COVERED = {1156: 267, 1165: 993, 1166: 992, 1168: 991}
DEFERRED_BY_NAME = {}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {}
for n in range(1149, 1171):
    if str(n) in ENTRIES and ENTRIES[str(n)]:
        TAQRIB[n] = ENTRIES[str(n)][0]["text"]
assert len(TAQRIB) == 22, len(TAQRIB)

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
    parts[p] = json.load(open(f"{ROOT}/data/batch158_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch158_part{p}_full.json"))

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
json.dump(trimmed, open(f"{ROOT}/data/batch158.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch158_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch158_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 158, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch158_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch158_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch158.json + archive + dropped report")
