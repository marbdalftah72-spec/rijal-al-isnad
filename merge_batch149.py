#!/usr/bin/env python3
"""Coordinator merge for batch 149: parts A, B, C, D
(Taqrib entries 960-980; narrators 2385-2400). Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch149.py

WALK (coordinator 2026-11-26, coverage pre-check + direct opens by parts):
- consumed: entries 960-980 (21 entries: 16 written + 3 covered + 2 deferred-by-name).
- written: 960, 961, 962, 963, 964, 965, 966, 968, 970, 971, 972, 974,
  976, 978, 979, 980.
- covered, NOT written (each verified by the part writer from the covering
  batch file + the direct TK tarjama page + the Taqrib entry text):
  973 Junada ibn Abi Umayya <- 530 (batch33; audit_batch33 says "al-Taqrib 973");
  975 Jundub ibn Abd Allah al-Bajali <- 479 (batch30; audit_batch30 says
  "al-Taqrib: al-madkhal 975"); 977 Jundub al-Khayr al-Azdi <- 480
  (batch30; audit_batch30 says "al-Taqrib: al-madkhal 977").
- deferred by NAME (new, +2, coordinator decisions):
  967 Jumuay ibn Umayr al-Basri (#29 -- Taqrib itself says "tamyiz";
  TK tarjama 965 exists, islamweb 1015, "dhakarnahu lil-tamyiz baynahuma",
  with shaykh Mutamir ibn Sulayman and two talamid; on the precedent of
  936 #26, tamyiz + full tamyiz tarjama -> deferred by name);
  969 Jumuay jadd al-Walid (#30 -- Taqrib says "kadha dhakaruhu wa-huwa
  khata"; TK tarjama 967 exists, islamweb 1017, with shaykh Umm Waraqa
  (mukhtalaf) and talmid al-Walid ibn Abd Allah ibn Jumuay and the hadith
  of Umm Waraqa at Abu Dawud 591-592; a real TK narrator, so deferred by
  name rather than skipped; full data preserved in audit149_partB.md so
  batch 150 writes him without re-research).
  Deferred list becomes 20 numbers + 30 names.
  NEXT: batch 150 writes deferred 967 (2401) and 969 (2402) FIRST, then
  resumes the walk at entry 981 (Junayd an Ibn Umar).
- skipped out-of-scope: none.
- no inversions in this batch: numbers 2385-2400 follow entry order.
- TK NUMBERING (verified by direct opens in this run):
  offset -2 for entries 960-980 (960<-958 ... 980<-978); the offset broke
  to -2 in batch 148 (entries 945/954 have no numbered tarjama) and did
  NOT break again here because 967 and 969 DO have numbered tarajim
  (965 and 967). islamweb = TK + 50 throughout (1008-1028).
  Taqrib pages (shamela 8609): entries 960-963 on /67 (printed 141);
  entries 964-977 on /68 (printed 142); entries 978-980 on /69
  (printed 143). Pages 1010, 1013, 1015, 1017 returned the volume index
  first; tarjama read from the foot of the same page (precedent 2291).

TRIM 6+6: the parts already trimmed fame-first; the merge VERIFIES
(chain-consistent: every chain member present in the full lists must
survive in the trimmed lists; NEVER drop mukhtalaf/mursal) and appends
the canonical pair of trim alerts + the dropped-names alert, stripping
any false "complete lists" alert the parts wrote on trimmed narrators.

COORDINATOR CORRECTION (1): 2388 Jil ibn Ziyad -- tabaqa normalised
from "al-ula" to "al-tabaqa al-ula - al-sahaba" on the batch 30 precedent
(479/480 use exactly that form for Sahaba); Sahaba are Ibn Hajar's
first tabaqa by definition, so the merge's tabaqa check accepts the
Sahaba form whenever the Taqrib text says "sahabi" or "lahu suhba".
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 960, 958, 1008, 67, 141),
    ("A", 1, 961, 959, 1009, 67, 141),
    ("A", 2, 962, 960, 1010, 67, 141),
    ("A", 3, 963, 961, 1011, 67, 141),
    ("B", 0, 964, 962, 1012, 68, 142),
    ("B", 1, 965, 963, 1013, 68, 142),
    ("B", 2, 966, 964, 1014, 68, 142),
    ("B", 3, 968, 966, 1016, 68, 142),
    ("C", 0, 970, 968, 1018, 68, 142),
    ("C", 1, 971, 969, 1019, 68, 142),
    ("C", 2, 972, 970, 1020, 68, 142),
    ("C", 3, 974, 972, 1022, 68, 142),
    ("D", 0, 976, 974, 1024, 68, 142),
    ("D", 1, 978, 976, 1026, 69, 143),
    ("D", 2, 979, 977, 1027, 69, 143),
    ("D", 3, 980, 978, 1028, 69, 143),
]
# narrator number per ASSIGN row (entry order, no inversions)
NUMBERS = list(range(2385, 2401))
COVERED = {973: 530, 975: 479, 977: 480}
DEFERRED_NEW = {967: "جميع بن عمير البصري", 969: "جميع جد الوليد بن عبد الله"}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {n: ENTRIES[str(n)][0]["text"] for n in range(960, 981) if str(n) in ENTRIES}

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
    parts[p] = json.load(open(f"{ROOT}/data/batch149_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch149_part{p}_full.json"))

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
assert [r["n"] for r in merged] == list(range(2385, 2401)), [r["n"] for r in merged]

# --- coordinator correction: 2388 tabaqa to the batch-30 Sahaba form ---
for r in merged:
    if r["n"] == 2388 and r["tabaqa"] == "الأولى":
        r["tabaqa"] = "الطبقة الأولى ـ الصحابة"
        r["alerts"].append({"name": "تصحيح المنسق للطبقة",
            "note": "الطبقة الأولى ـ الصحابة أثبتت بصيغة الدفعات السابقة للصحابة على سابقة الراويين 479 و480 فالصحابة هم الطبقة الأولى عند ابن حجر"})
        print("CORRECTION 2388: tabaqa -> الطبقة الأولى ـ الصحابة")

# --- verify rank/tabaqa against the Taqrib entry text itself ---
for r in merged:
    t = TAQRIB[r["_entry"]]
    rk = norm(r["rank"])
    rank_ok = rk in norm(t)
    if not rank_ok and r["rank"] == "صحابي" and "صحبة" in norm(t):
        rank_ok = True
    assert rank_ok, (r["n"], r["rank"], t)
    tab_ok = norm(r["tabaqa"]) in norm(t)
    if not tab_ok and r["tabaqa"] == "غير مذكورة":
        tab_ok = True  # documented convention, precedent 2097/2102
    if not tab_ok and r["tabaqa"] in ("الأولى", "الطبقة الأولى ـ الصحابة") \
            and ("صحابي" in t or "صحبة" in t):
        tab_ok = True  # Sahaba are Ibn Hajar's first tabaqa by definition
        # (raw text: norm() turns "صحابي" into "صحابو", so check t itself)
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
json.dump(trimmed, open(f"{ROOT}/data/batch149.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch149_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch149_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 149, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch149_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch149_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch149.json + archive + dropped report")
