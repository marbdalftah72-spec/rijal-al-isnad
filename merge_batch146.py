#!/usr/bin/env python3
"""Coordinator merge for batch 146: parts A, B, C, D
(Taqrib entries 892-913; narrators 2337-2352). Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch146.py

COVERAGE (coordinator 2026-11-26, rebuilt cov index + direct opens by parts):
- covered, NOT written: 893 Jabr ibn Atik <- 440 (batch27);
  897 Jabala ibn Suhaym <- 789 (batch49); 903 Jubayr ibn Mut'im <- 476
  (batch30); 904 Jubayr ibn Nufayr <- 536 (batch33); 908 al-Jarrah ibn
  Mulayh al-Ru'asi <- 1161 (batch72); 911 Jarir ibn Hazim <- 975 (batch60).
  Each verified by the part writer from the covering batch file + the direct
  TK tarjama page + the Taqrib entry text. No false-positive flags this batch.
- deferred by NAME: none. Deferred list stays 20 numbers + 25 names.
- Walk consumed: entries 892-913 (16 written + 6 covered + 0 deferred +
  0 skipped). Next entry: 914 Jarir ibn Sahm.
- WAHM tarjama (no Taqrib entry, not numbered, not written): TK 906
  al-Jahhaf (islamweb 954, "wa-min al-awham") — al-Mizzi: he narrated from
  Jami' ibn Umayr and Abd al-Salam ibn Harb narrated from him; it is an
  error, it is Abu al-Jahhaf whose name is Dawud ibn Abi Awf. It sits
  between TK 905 and 907 and breaks the offset from +1 to +2 at entry 905.
- Unnumbered referral page (no TK number, not a tarjama): islamweb 950
  "Jubayr ibn Abida al-Sha'ir, wa-yuqal: Jabr, taqaddam" between TK 902 and
  903; it breaks the islamweb offset from +47 to +48 at TK 903.
- Part D's worry (islamweb 942 open failed once with a local agent error)
  is superseded: part A opened 942 directly (TK 895, printed 495-496), and
  every islamweb page 940-949 and 951-963 was opened directly by some part;
  the offset chain is fully covered by direct opens.

TK NUMBERING (verified by direct opens in this run):
- offset +1 for entries 892-904 (892<-893 ... 904<-905); breaks to +2 at
  entry 905 (905<-907) because of the wahm tarjama 906; stays +2 through
  913 (913<-915).
- islamweb = TK + 47 for TK 893-902 (940-949); = TK + 48 for TK 903-915
  (951-963) because of the referral page 950.
- Taqrib pages (shamela 8609): entries 892-894 on /63 (printed 137);
  entries 895-913 on /64 (printed 138).

CHAIN CORRECTIONS (coordinator; the part chains jumped from a 2nd/3rd-century
talmid straight to a compiler born a century later — impossible links;
each fix restores the book's own isnad from the cited source):
- 2345: Wahb ibn Jarir (d. 206) -> Abu Dawud impossible. Abu Dawud 4726:
  "haddathana Abd al-A'la ibn Hammad wa-Muhammad ibn al-Muthanna wa-Muhammad
  ibn Bashshar ... qalu haddathana Wahb ibn Jarir". Insert Muhammad ibn
  al-Muthanna between Wahb and Abu Dawud.
- 2346: Abd Allah ibn Utba (d. ~74) -> Abu Dawud impossible; al-Jarrah is a
  witness in the matn, not a narrator in the isnad. Abu Dawud 2116:
  "haddathana Ubayd Allah ibn Umar, haddathana Yazid ibn Zuray, haddathana
  Sa'id ibn Abi Aruba, an Qatada, an Khilas, wa-Abi Hassan, an Abd Allah
  ibn Utba". Chain rebuilt: al-Jarrah -> Ibn Utba (who narrated the story
  from him, cf. part C alert) -> Khilas ibn Amr -> Qatada ibn Di'ama ->
  Sa'id ibn Abi Aruba -> Yazid ibn Zuray -> Ubayd Allah ibn Umar -> Abu Dawud.
- 2347: al-Jarrah -> al-Tirmidhi unattested (al-Tirmidhi is not in his
  "ruwa anh" list). Tirmidhi 3586: "haddathana Muhammad ibn Humayd,
  haddathana Ali ibn Abi Bakr, an al-Jarrah ibn al-Dahhak, an Abi Shayba,
  an Abd Allah ibn Ukaym, an Umar". Chain rebuilt with Ali ibn Abi Bakr
  (a talmid in al-Mizzi's list) and Muhammad ibn Humayd before al-Tirmidhi.
- 2349: Hisham ibn Ammar (d. 245) -> Ibn Adi (b. 277) impossible.
  al-Kamil 2/583-584: "haddathana Muhammad ibn al-Hasan ibn Qutayba
  wa-Ja'far ibn Ahmad ibn Asim, qala haddathana Hisham ibn Ammar,
  haddathana al-Jarrah ibn Mulayh". Insert Muhammad ibn al-Hasan ibn
  Qutayba between Hisham and Ibn Adi.
- 2350: Malik (d. 179) -> Abu Dawud impossible. Abu Dawud 4014:
  "haddathana Abd Allah ibn Maslama, an Malik, an Abi al-Nadr, an Zar'a
  ibn Abd al-Rahman ibn Jarhad, an abihi, an jaddihi". Insert Abd Allah
  ibn Maslama al-Qa'nabi between Malik and Abu Dawud.
- 2351: Yunus ibn Khabbab (d. ~120s) -> al-Nasa'i impossible; the Yunus
  route is in Musnad Ahmad, not in al-Nasa'i (whose taswiyat al-qubur
  route is via Abi al-Hayyaj directly, Nasa'i 2031). Musnad Ahmad 847:
  "haddathana Abd Allah, haddathana Shayban Abu Muhammad, haddathana
  Hammad ibn Salama, anba'ana Yunus ibn Khabbab, an Jarir ibn Hayyan,
  an abihi, anna Aliyyan qala...". Chain rebuilt via Hammad ibn Salama
  and Shayban ibn Farrukh to Ahmad; chain_title and hadith tail corrected
  to Ahmad 847.
- 2352: Wahb ibn Jarir (d. 206) -> al-Bukhari impossible. Bukhari 5790:
  "haddathani Abd Allah ibn Muhammad, haddathana Wahb ibn Jarir,
  akhbarana abi, an ammihi Jarir ibn Zayd". Insert Abd Allah ibn Muhammad
  al-Musnadi between Wahb and al-Bukhari.
- hi fixes: 2345 hi 6 -> 3, 2347 hi 7 -> 4, 2348 hi 10 -> 5 (part C wrote
  hi values that do not match the chain index of the narrator's name;
  hi is recomputed from the chain for every narrator here).

TRIM 6+6 (coordinator, fame-first; chain-consistent; NEVER drop mukhtalaf/mursal):
- 2338 talamid 7 -> 6 (keeps: Mujalid ibn Sa'id [chain], Isma'il ibn Abi
  Khalid, Abu Ishaq al-Sabi'i, Yunus ibn Abi Ishaq, Ali ibn Abi Talha,
  Qays ibn Wahb; drops Abu al-Tayyah Yazid ibn Humayd).
- 2347 shuyukh 7 -> 6 (keeps: Abu Shayba [chain], Jabir ibn Yazid
  al-Ju'fi, Abu Ishaq al-Sabi'i, Alqama ibn Marthad, Abd Allah ibn Isa,
  Kurayb al-Kindi; drops Mahdi ibn al-Aswad al-Kindi); talamid 10 -> 6
  (keeps: Ali ibn Abi Bakr [chain], Jarir ibn Abd al-Hamid, Salama ibn
  al-Fadl, Ishaq ibn Sulayman al-Razi, Abd al-Rahman ibn Mus'ab al-Qattan,
  Ali ibn Mujahid; drops Hukkam ibn Salm, Abd al-Samad ibn Abd al-Aziz
  al-Muqri, Muhammad ibn Khalid al-Hanzali, Muhammad ibn al-Mu'alla
  al-Hamdani).
- 2348 shuyukh 32 -> 6 (keeps: Umar ibn Yunus al-Yamami [chain], Sufyan
  ibn Uyayna, Rawh ibn Ubada, Sulayman ibn Harb, al-Dahhak ibn Makhlad
  al-Nabil Abu Asim, Abd al-Samad ibn Abd al-Warith); talamid 24 -> 6
  (keeps: Ahmad ibn Ali al-Mawsili Abu Ya'la [chain], Abu Dawud,
  al-Tirmidhi, Muhammad ibn Isma'il al-Bukhari, Abd Allah ibn Muhammad
  ibn Abi al-Dunya Abu Bakr, Yahya ibn Muhammad ibn Sa'id).
- 2349 shuyukh 11 -> 6 (keeps: Muhammad ibn al-Walid al-Zubaydi [chain],
  Shu'ba ibn al-Hajjaj, al-Hajjaj ibn Artah, Ibrahim ibn Tahman, Artah
  ibn al-Mundhir, al-Ahwas ibn Hakim); talamid 10 -> 6 (keeps: Hisham ibn
  Ammar [chain], Sulayman ibn Abd al-Rahman, al-Haytham ibn Kharija, Musa
  ibn Ayyub al-Nasibi, Khalid ibn Khali al-Kala'i, Muhammad ibn Ubayda
  al-Mula'i).
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 892, 893, 940, 63, 137),
    ("A", 1, 894, 895, 942, 63, 137),
    ("A", 2, 895, 896, 943, 64, 138),
    ("A", 3, 896, 897, 944, 64, 138),
    ("B", 0, 898, 899, 946, 64, 138),
    ("B", 1, 899, 900, 947, 64, 138),
    ("B", 2, 900, 901, 948, 64, 138),
    ("B", 3, 901, 902, 949, 64, 138),
    ("C", 0, 902, 903, 951, 64, 138),
    ("C", 1, 905, 907, 955, 64, 138),
    ("C", 2, 906, 908, 956, 64, 138),
    ("C", 3, 907, 909, 957, 64, 138),
    ("D", 0, 909, 911, 959, 64, 138),
    ("D", 1, 910, 912, 960, 64, 138),
    ("D", 2, 912, 914, 962, 64, 138),
    ("D", 3, 913, 915, 963, 64, 138),
]
COVERED = {893: 440, 897: 789, 903: 476, 904: 536, 908: 1161, 911: 975}
DEFERRED_NEW = {}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {n: ENTRIES[str(n)][0]["text"] for n in range(892, 914) if str(n) in ENTRIES}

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
for p in ("A", "B", "C", "D"):
    parts[p] = json.load(open(f"{ROOT}/data/batch146_part{p}.json"))

merged = []
for idx, (part, pos, entry, tk, page, sham, prt) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    assert r["n"] == 2337 + idx, (part, pos, r["n"], 2337 + idx)
    r["_entry"] = entry
    r["_tk"] = tk
    r["_page"] = page
    r["_shamela"] = sham
    r["_printed"] = prt
    merged.append(r)
merged.sort(key=lambda r: r["n"])
assert [r["n"] for r in merged] == list(range(2337, 2353)), [r["n"] for r in merged]

# --- verify rank/tabaqa against the Taqrib entry text itself ---
for r in merged:
    t = TAQRIB[r["_entry"]]
    rk = norm(r["rank"])
    rank_ok = rk in norm(t)
    if not rank_ok and r["rank"] == "صحابي" and "صحبة" in norm(t):
        rank_ok = True  # entry says "له صحبة" (2350), same meaning as rank "صحابي"
    assert rank_ok, (r["n"], r["rank"], t)
    tab_ok = norm(r["tabaqa"]) in norm(t)
    if not tab_ok and r["rank"].startswith("صحابي") and r["tabaqa"] == "الطبقة الأولى ـ الصحابة":
        tab_ok = True  # Sahaba convention, cf. 294, 426, 1, 2
    if not tab_ok and r["tabaqa"] == "غير مذكورة":
        tab_ok = True  # documented convention, precedent 2097/2102
    assert tab_ok, (r["n"], r["tabaqa"], t)
    print(f"n={r['n']} entry={r['_entry']} tk={r['_tk']} rank={r['rank']!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r} OK vs taqrib")

# --- coordinator chain corrections (see docstring) ---
CHAIN_FIXES = {
    2345: (["رسول الله", "جبير بن مطعم", "محمد بن جبير بن مطعم",
            "جبير بن محمد بن جبير بن مطعم", "يعقوب بن عتبة", "محمد بن إسحاق",
            "جرير بن حازم", "وهب بن جرير بن حازم", "محمد بن المثنى", "أبو داود"],
           "أبو داود 4726 حدثنا عبد الأعلى بن حماد ومحمد بن المثنى ومحمد بن بشار وأحمد بن سعيد الرباطي قالوا حدثنا وهب بن جرير عن أبيه عن محمد بن إسحاق عن يعقوب بن عتبة عن جبير بن محمد عن أبيه عن جده فأدرج محمد بن المثنى بين وهب بن جرير وأبي داود لأن وهب بن جرير مات سنة 206 وأبو داود ولد سنة 202 فلا يصح أن يروي عنه مباشرة"),
    2346: (["رسول الله", "الجراح بن أبي الجراح الأشجعي", "عبد الله بن عتبة بن مسعود",
            "خلاس بن عمرو", "قتادة بن دعامة", "سعيد بن أبي عروبة", "يزيد بن زريع",
            "عبيد الله بن عمر", "أبو داود"],
           "أبو داود 2116 حدثنا عبيد الله بن عمر حدثنا يزيد بن زريع حدثنا سعيد بن أبي عروبة عن قتادة عن خلاس وأبي حسان عن عبد الله بن عتبة بن مسعود والجراح شاهد في المتن لا راو في الإسناد فمرت السلسلة به عبر عبد الله بن عتبة الذي روى عنه قصة بروع على نص المزي ثم بإسناد أبي داود نفسه إلى آخره"),
    2347: (["رسول الله", "عمر بن الخطاب", "عبد الله بن عكيم", "أبو شيبة",
            "الجراح بن الضحاك بن قيس الكندي", "علي بن أبي بكر", "محمد بن حميد",
            "الترمذي"],
           "الترمذي 3586 حدثنا محمد بن حميد حدثنا علي بن أبي بكر عن الجراح بن الضحاك عن أبي شيبة عن عبد الله بن عكيم عن عمر فأدرج علي بن أبي بكر وهو من تلاميذ الجراح عند المزي ومحمد بن حميد بين الجراح والترمذي لأن الترمذي ليس في قائمة روى عنه عند المزي"),
    2349: (["رسول الله", "ثوبان مولى رسول الله", "عبد الأعلى بن عدي البهراني",
            "لقمان بن عامر الوصابي", "محمد بن الوليد الزبيدي",
            "الجراح بن مليح البهراني", "هشام بن عمار", "محمد بن الحسن بن قتيبة",
            "ابن عدي"],
           "الكامل لابن عدي الجزء الثاني ص 583 حدثنا محمد بن الحسن بن قتيبة وجعفر بن أحمد بن عاصم قالا حدثنا هشام بن عمار حدثنا الجراح بن مليح البهراني عن محمد بن الوليد الزبيدي عن لقمان بن عامر عن عبد الأعلى بن عدي عن ثوبان فأدرج محمد بن الحسن بن قتيبة بين هشام بن عمار وابن عدي لأن هشام بن عمار مات سنة 245 وابن عدي ولد سنة 277"),
    2350: (["رسول الله", "جرهد بن رزاح الأسلمي", "عبد الرحمن بن جرهد",
            "زرعة بن عبد الرحمن بن جرهد", "سالم أبو النضر", "مالك بن أنس",
            "عبد الله بن مسلمة القعنبي", "أبو داود"],
           "أبو داود 4014 حدثنا عبد الله بن مسلمة عن مالك عن أبي النضر عن زرعة بن عبد الرحمن بن جرهد عن أبيه عن جده فأدرج عبد الله بن مسلمة القعنبي بين مالك وأبي داود لأن مالكا مات سنة 179 وأبو داود ولد سنة 202"),
    2351: (["رسول الله", "علي بن أبي طالب", "أبو الهياج الأسدي", "جرير بن حيان",
            "يونس بن خباب", "حماد بن سلمة", "شيبان بن فروخ", "أحمد بن حنبل"],
           "طريق يونس بن خباب عن جرير بن حيان في مسند أحمد لا في سنن النسائي فالنسائي 2031 يروي حديث تسوية القبور عن أبي الهياج مباشرة ومسند أحمد 847 حدثنا عبد الله حدثنا شيبان أبو محمد حدثنا حماد بن سلمة أنبأنا يونس بن خباب عن جرير بن حيان عن أبيه أن عليا قال أبعثك فيما بعثني فيه رسول الله فصارت السلسلة إلى أحمد لا إلى النسائي وصحح عنوان السلسلة ونص الحديث تبعا لذلك"),
    2352: (["رسول الله", "أبو هريرة", "سالم بن عبد الله", "جرير بن زيد",
            "جرير بن حازم", "وهب بن جرير", "عبد الله بن محمد المسندي", "البخاري"],
           "البخاري 5790 حدثني عبد الله بن محمد حدثنا وهب بن جرير أخبرنا أبي عن عمه جرير بن زيد قال كنت مع سالم بن عبد الله بن عمر على باب داره فقال سمعت أبا هريرة سمع النبي صلى الله عليه وسلم نحوه فأدرج عبد الله بن محمد المسندي بين وهب بن جرير والبخاري لأن وهب بن جرير مات سنة 206 والبخاري ولد سنة 194"),
}
for r in merged:
    n = r["n"]
    if n in CHAIN_FIXES:
        new_chain, note = CHAIN_FIXES[n]
        old_hi = r.get("hi")
        r["chain"] = new_chain
        if n == 2351:
            r["chain_title"] = "سلسلة حديث تسوية القبور وطمس التماثيل عند أحمد في مسنده برقم 847"
            old_tail = "ـ رواه النسائي في مسند علي هذا الحديث الواحد من طريق يونس بن خباب عن جرير بن حيان عن أبيه عن علي"
            new_tail = "ـ رواه أحمد في مسنده برقم 847 من طريق شيبان أبي محمد عن حماد بن سلمة عن يونس بن خباب عن جرير بن حيان عن أبيه عن علي"
            assert old_tail in r["hadith"], r["hadith"]
            r["hadith"] = r["hadith"].replace(old_tail, new_tail)
        r["alerts"].append({"name": "تصحيح المنسق للسلسلة", "note": note})
        print(f"CHAIN-FIXED {n}: hi {old_hi} -> {new_chain.index(r['name'])}")
    # hi is always the chain index of the narrator's name
    assert r["name"] in r["chain"], (n, "name not in chain")
    r["hi"] = r["chain"].index(r["name"])

# --- full archive (before trim) ---
full = copy.deepcopy(merged)

# --- coordinator trim 6+6, fame-first; NEVER drop mukhtalaf/mursal ---
KEEPS = {
 2338: {"talamid": ["مجالد بن سعيد",
                    "إسماعيل بن أبي خالد",
                    "أبو إسحاق السبيعي",
                    "يونس بن أبي إسحاق",
                    "علي بن أبي طلحة",
                    "قيس بن وهب"]},
 2347: {"shuyukh": ["أبو شيبة",
                     "جابر بن يزيد الجعفي",
                     "أبو إسحاق السبيعي",
                     "علقمة بن مرثد",
                     "عبد الله بن عيسى",
                     "كريب الكندي"],
         "talamid": ["علي بن أبي بكر",
                     "جرير بن عبد الحميد",
                     "سلمة بن الفضل",
                     "إسحاق بن سليمان الرازي",
                     "عبد الرحمن بن مصعب القطان",
                     "علي بن مجاهد"]},
 2348: {"shuyukh": ["عمر بن يونس اليمامي",
                     "سفيان بن عيينة",
                     "روح بن عبادة",
                     "سليمان بن حرب",
                     "الضحاك بن مخلد النبيل أبو عاصم",
                     "عبد الصمد بن عبد الوارث"],
         "talamid": ["أحمد بن علي الموصلي أبو يعلى",
                     "أبو داود",
                     "الترمذي",
                     "محمد بن إسماعيل البخاري",
                     "عبد الله بن محمد بن أبي الدنيا أبو بكر",
                     "يحيى بن محمد بن صاعد"]},
 2349: {"shuyukh": ["محمد بن الوليد الزبيدي",
                     "شعبة بن الحجاج",
                     "الحجاج بن أرطاة",
                     "إبراهيم بن طهمان",
                     "أرطاة بن المنذر",
                     "الأحوص بن حكيم"],
         "talamid": ["هشام بن عمار",
                     "سليمان بن عبد الرحمن",
                     "الهيثم بن خارجة",
                     "موسى بن أيوب النصيبي",
                     "خالد بن خلي الكلاعي",
                     "محمد بن عبيدة الملائي"]},
}
dropped_report = {}
for r in merged:
    n = r["n"]
    if n not in KEEPS:
        continue
    # dedup: part writers may already have written trim alerts; the merge
    # appends the canonical pair once (batch 142 shipped them duplicated).
    # Also drop the part-written "no-cut" claim on trimmed narrators: the
    # part file says the lists are complete, but the coordinator trim below
    # cuts them, so that alert would be false on the rendered page (found
    # and fixed post-merge in batch 144 for 2305/2308/2309/2310/2312).
    r["alerts"] = [a for a in r["alerts"] if a["name"] not in ("القائمتان والقطع", "الأسماء المسقطة بالقطع", "القائمتان كاملتان بلا قطع")]
    for lst, keeps in KEEPS[n].items():
        names = [e["name"] for e in r[lst]]
        assert len(names) == len(set(names)), (n, lst, "duplicate in list")
        for k in keeps:
            assert k in names, (n, lst, "keep not found:", k)
        drops = [e for e in r[lst] if e["name"] not in keeps]
        for e in drops:
            assert e["status"] == "thabit", (n, lst, "dropping non-thabit:", e)
        before = len(r[lst])
        r[lst] = [e for e in r[lst] if e["name"] in keeps]
        assert len(r[lst]) == 6, (n, lst, len(r[lst]))
        assert before - len(r[lst]) == len(drops), (n, lst)
        dropped_report.setdefault(str(n), {})[lst] = [e["name"] for e in drops]
        print(f"TRIMMED {n} {lst}: {before} -> 6, dropped {len(drops)}")
        chain_txt = " ".join(r.get("chain", []))
        for d in dropped_report[str(n)][lst]:
            if norm(d) in norm(chain_txt):
                print(f"  WARNING: dropped {d!r} appears in chain of {n}")
    sh_n = len(next(f for f in full if f["n"] == n)["shuyukh"])
    ta_n = len(next(f for f in full if f["n"] == n)["talamid"])
    r["alerts"].append({"name": "القائمتان والقطع",
        "note": f"{sh_n} شيخا في قائمة روى عن و{ta_n} تلميذا في قائمة روى عنه في تهذيب الكمال فأدرج الأشهر ستة وستة على قاعدة ستة زائد ستة والقائمة الكاملة محفوظة في أرشيف القوائم الكاملة"})
    bits = []
    for lst, label in (("shuyukh", "من الشيوخ"), ("talamid", "ومن التلاميذ")):
        if lst in KEEPS[n]:
            bits.append(f"{label} " + "، ".join(dropped_report[str(n)][lst]))
    r["alerts"].append({"name": "الأسماء المسقطة بالقطع",
        "note": "، ".join(bits) + " — والقائمة الكاملة في أرشيف القوائم الكاملة"})

def strip(records):
    return [{k: v for k, v in r.items() if not k.startswith("_")} for r in records]

trimmed = strip(merged)
full_out = strip(full)
json.dump(trimmed, open(f"{ROOT}/data/batch146.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch146_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch146_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 146, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch146_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch146_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch146.json + archive + dropped report")
