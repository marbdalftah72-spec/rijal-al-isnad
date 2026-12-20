#!/usr/bin/env python3
"""Coordinator merge for batch 148: parts A, B, C, D, F, G
(Taqrib entries 935-959; narrators 2369-2384). Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch148.py

WALK (coordinator 2026-11-26, coverage pre-check + direct opens by parts):
- consumed: entries 935-959 (25 entries: 16 written + 5 covered + 2 tamyiz
  + 2 deferred-by-name).
- written: 937, 939, 940, 941, 942, 944, 946, 947, 949, 951, 952, 953,
  956, 957, 958, 959.
- covered, NOT written: 935 Jafar ibn Hayyan al-Saadi <- 1002 (batch62);
  938 Jafar ibn Rabia <- 864 (batch53); 943 Jafar ibn Abi Talib <- 322
  (batch21; part E first drafted 2375 for him, then validate_batch.py
  rejected it as a duplicate and the draft was deleted before merge --
  the coordinator's initial assignment missed the coverage check; the
  lesson is recorded: coverage MUST be checked before any writing);
  948 Jafar ibn Awn <- 1232 (batch76; audit_batch76 line 126 says
  "al-Taqrib 948" for 1232); 950 Jafar ibn Muhammad ibn Ali al-Sadiq
  <- 42 (batch3). Each verified by the part writer from the covering
  batch file + the direct TK tarjama page + the Taqrib entry text.
- tamyiz (no number, not written): 936 Jafar ibn al-Harith al-Wasiti
  (Taqrib: "tamyiz"; mentioned in the tail of TK 937, no independent
  numbered tarjama); 955 Jafar ibn Muhammad al-Wasiti al-Warraq
  al-Mafluj (Taqrib: "tamyiz"; appears only in the tail of TK 953).
  Both on the precedent of 928 in batch 147 (tamyiz entry, no book
  symbol, no independent TK tarjama -> tamyiz, NOT deferred).
- deferred by NAME (new, +2): 945 Jafar ibn Abd Allah ibn Aslam
  (symbol "kun" only; NO independent TK tarjama at all -- islamweb 994
  ends with the unnumbered referral "yati fi harf al-ha"; the printed
  tarjama is the editor's mustadrak, not al-Mizzi's -- per the
  bukh/kun ruling in PLAN.md); 954 Jafar ibn Muhammad ibn Shakir
  al-Sayigh (symbol "d"; NO independent numbered TK tarjama -- an
  unnumbered tail in TK 953, islamweb 1003, with full lists, jarh and
  death 279; a real narrator, so deferred by name rather than tamyiz).
  Deferred list becomes 20 numbers + 27 names.
- skipped out-of-scope: none.
- INVERSIONS (documented, on the batch 147 precedent): 2375 (entry 959)
  follows 2374 (entry 944) in the batch although entry 959 is later;
  2378 (entry 957) follows 2377 (entry 947); 2383 (entry 958) follows
  2382 (entry 953). All because the numbers 2375/2378/2383 were freed
  by a covered entry (948) and two no-tarjama entries (945, 954) and
  were filled from later entries. Next entry: 960.
- TK NUMBERING (verified by direct opens in this run):
  offset +1 for entries 937-944 (937<-938 ... 944<-945); offset 0 for
  946-953 (946<-946 ... 953<-953); BREAK at 954/955 (no numbered
  tarjama); offset -2 for 956-959 (956<-954 ... 959<-957).
  islamweb = TK + 48 for 937-941 (987-991); +49 for 942-953
  (992-1002, except 1003 which is the unnumbered tail of 953);
  956<-1004, 957<-1005, 958<-1006 (+49); 959<-1007 (+50).
  Pages 991, 1006 returned the volume index first; tarjama read from
  the foot of the same page (precedent 2291).
- Taqrib pages (shamela 8609): entries 935-946 on /66 (printed 140);
  entries 947-959 on /67 (printed 141).

TRIM 6+6: the parts already trimmed fame-first; the merge VERIFIES
(chain-consistent: every chain member present in the full lists must
survive in the trimmed lists; NEVER drop mukhtalaf/mursal) and appends
the canonical pair of trim alerts + the dropped-names alert, stripping
any false "complete lists" alert the parts wrote on trimmed narrators.
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 937, 938, 987, 66, 140),
    ("A", 1, 939, 940, 989, 66, 140),
    ("A", 2, 940, 941, 990, 66, 140),
    ("A", 3, 941, 942, 991, 66, 140),
    ("B", 0, 942, 943, 992, 66, 140),
    ("B", 1, 944, 945, 994, 66, 140),
    ("B", 2, 946, 946, 995, 66, 140),
    ("C", 0, 947, 947, 996, 67, 141),
    ("C", 1, 949, 949, 998, 67, 141),
    ("C", 2, 951, 951, 1000, 67, 141),
    ("D", 0, 952, 952, 1001, 67, 141),
    ("D", 1, 953, 953, 1002, 67, 141),
    ("D", 2, 956, 954, 1004, 67, 141),
    ("F", 0, 957, 955, 1005, 67, 141),
    ("F", 1, 958, 956, 1006, 67, 141),
    ("G", 0, 959, 957, 1007, 67, 141),
]
# narrator number per ASSIGN row (inversions documented above)
NUMBERS = [2369, 2370, 2371, 2372, 2373, 2374, 2376, 2377, 2379, 2380,
           2381, 2382, 2384, 2378, 2383, 2375]
COVERED = {935: 1002, 938: 864, 943: 322, 948: 1232, 950: 42}
TAMYIZ = {936: "جعفر بن الحارث الواسطي", 955: "جعفر بن محمد الواسطي الوراق المفلوج"}
DEFERRED_NEW = {945: "جعفر بن عبد الله بن أسلم", 954: "جعفر بن محمد بن شاكر الصايغ"}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {n: ENTRIES[str(n)][0]["text"] for n in range(935, 960) if str(n) in ENTRIES}

def norm(s):
    s = unicodedata.normalize('NFKC', s or '')
    s = s.replace('ی', 'ي').replace('ك', 'ك').replace('ک', 'ك').replace('ى', 'ي')
    s = re.sub(r'[ً-ٰٟـ]', '', s)
    s = s.replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ؤ', 'و').replace('ئ', 'ي')
    s = s.replace('ابي', 'ابو').replace('ابا', 'ابو')
    s = re.sub(r'\bبن\b', 'ابن', s)
    s = re.sub(r'ا{2,}', 'ا', s)
    s = re.sub(r'\s+', ' ', s)
    return s.strip()

parts = {}
fulls = {}
for p in ("A", "B", "C", "D", "F", "G"):
    parts[p] = json.load(open(f"{ROOT}/data/batch148_part{p}.json"))
    fulls[p] = json.load(open(f"{ROOT}/data/full_lists_archive/batch148_part{p}_full.json"))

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
assert [r["n"] for r in merged] == list(range(2369, 2385)), [r["n"] for r in merged]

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
    assert tab_ok, (r["n"], r["tabaqa"], t)
    print(f"n={r['n']} entry={r['_entry']} tk={r['_tk']} rank={r['rank']!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r} OK vs taqrib")

# --- hi is always the chain index of the narrator's name ---
for r in merged:
    n = r["n"]
    assert r["name"] in r["chain"], (n, "name not in chain")
    r["hi"] = r["chain"].index(r["name"])

# --- coordinator chain-consistency fix (found by the merge check) ---
# 2371: the chain (al-Tirmidhi 3868) runs ... Abd Allah ibn Burayda ->
# Abd Allah ibn Ata -> Jafar ibn Ziyad -> al-Aswad ibn Amir Shadhan ...,
# but the part trim dropped Abd Allah ibn Ata from the shuyukh although he
# is thabit in al-Mizzi's "rawa an" list. Chain-consistency requires a
# chain member to stay in the boxes, so the least famous kept shaykh
# (Mujalid ibn Said) is swapped out for him.
for r, f in zip(merged, full_merged):
    if r["n"] == 2371:
        names = [e["name"] for e in r["shuyukh"]]
        assert "عبد الله بن عطاء" not in names and "مجالد بن سعيد" in names
        ata = next(e for e in f["shuyukh"] if e["name"] == "عبد الله بن عطاء")
        r["shuyukh"] = [e if e["name"] != "مجالد بن سعيد" else copy.deepcopy(ata)
                        for e in r["shuyukh"]]
        r["alerts"].append({"name": "تصحيح المنسق للقطع",
            "note": "عبد الله بن عطاء شيخ ثابت عند المزي وهو في سلسلة حديث الترمذي 3868 فأبقي في الصناديق على قاعدة اتساق السلسلة وحل محل مجالد بن سعيد الأقل شهرة"})
        print("CHAIN-FIX 2371: kept Abd Allah ibn Ata (chain), dropped Mujalid ibn Said")
    if r["n"] == 2373:
        names = [e["name"] for e in r["talamid"]]
        assert "بشر بن هلال الصواف" not in names and "قتيبة بن سعيد" in names
        bishr = next(e for e in f["talamid"] if e["name"] == "بشر بن هلال الصواف")
        r["talamid"] = [e if e["name"] != "قتيبة بن سعيد" else copy.deepcopy(bishr)
                        for e in r["talamid"]]
        r["alerts"].append({"name": "تصحيح المنسق للقطع",
            "note": "بشر بن هلال الصواف تلميذ ثابت عند المزي وهو في سلسلة حديث الترمذي 3618 فأبقي في الصناديق على قاعدة اتساق السلسلة وحل محل قتيبة بن سعيد"})
        print("CHAIN-FIX 2373: kept Bishr ibn Hilal al-Sawwaf (chain), dropped Qutayba ibn Said")
    if r["n"] == 2381:
        # The box held the same man under his short form "Abd al-Majid ibn
        # Abi Rawwad" while the chain uses his full name "Abd al-Majid ibn
        # Abd al-Aziz ibn Abi Rawwad" (thabit in al-Mizzi's list). Expand
        # the box name to the full form so box and chain agree.
        names = [e["name"] for e in r["shuyukh"]]
        assert "عبد المجيد بن عبد العزيز بن أبي رواد" not in names
        assert "عبد المجيد بن أبي رواد" in names
        full_rec = next(e for e in f["shuyukh"] if e["name"] == "عبد المجيد بن عبد العزيز بن أبي رواد")
        r["shuyukh"] = [e if e["name"] != "عبد المجيد بن أبي رواد" else copy.deepcopy(full_rec)
                        for e in r["shuyukh"]]
        r["alerts"].append({"name": "تصحيح المنسق للاسم",
            "note": "عبد المجيد بن عبد العزيز بن أبي رواد أثبت باسمه الكامل في الصندوق ليوافق سلسلة حديث العقيقة عن عائشة وكان مختصرا عبد المجيد بن أبي رواد"})
        print("CHAIN-FIX 2381: expanded Abd al-Majid ibn Abi Rawwad to full name (chain)")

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
json.dump(trimmed, open(f"{ROOT}/data/batch148.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch148_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch148_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 148, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch148_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch148_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch148.json + archive + dropped report")
