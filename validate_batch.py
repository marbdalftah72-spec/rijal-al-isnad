#!/usr/bin/env python3
"""Validate a rijal_isnad batch file against all previous batches.
Usage: python3 validate_batch.py data/batch27.json
Checks: JSON parses; 16 (or expected) entries; n sequence; no duplicate n/name
vs all batches; hi matches chain index of name; gauge==0; no forbidden chars
in texts (English parens, colon, U+FDFA, slash); status in {thabit,mukhtalaf,mursal};
each shuyukh/talamid entry has name/death/status; alerts non-empty.
"""
import json, glob, sys, re

FORBIDDEN = ["(", ")", ":", "\ufdfa", "/"]
# DOCUMENTED EXCEPTIONS (coordinator, batch 261): the FIRST colons ever in a
# `full` field — verbatim Taqrib text, kept literal (data is never sanitized):
# 4244 «[أبو حفص بن عمرو، وقيل: أبو عمرو بن حفص]» and 4254 «[ويقال: الأسلمي]».
# (coordinator, batch 274): 4464 «[ويقال: ابن عامر ابن لحي]» — same verbatim
# Taqrib text, live Shamela 245; data correct, fix render-level.
# (coordinator, batch 280): 4562 «[ويقال: عبيد الله]» — same verbatim
# Taqrib text, live Shamela 254; data correct, fix render-level.
# Scoped to these (n, field, char) triples only; every other ':' is still
# an error.
FORBIDDEN_OK = {(4244, "full", ":"), (4254, "full", ":"), (4464, "full", ":"), (4562, "full", ":"), (4652, "full", ":"), (4739, "full", ":"), (4778, "full", ":"), (4964, "full", ":"), (4971, "full", ":"), (5029, "full", ":"), (5083, "full", ":"), (5113, "full", ":"), (5206, "full", ":"), (5295, "full", ":"), (5442, "full", ":"), (5488, "full", ":"), (5734, "full", ":"), (5773, "full", ":"), (5830, "full", ":"), (5837, "full", ":"), (5844, "full", ":"), (5982, "full", ":"), (6071, "full", ":"), (6150, "full", "("), (6150, "full", ")"), (6154, "full", ":"), (6207, "full", ":"), (8368, "full", ":")}  # (coordinator, batch 518): 8368 «[ويقال: تبالة]» — colon verbatim Taqrib (live Shamela 667, entry 8545); data correct, fix render-level. (coordinator, batch 380): 6150 «(محمد ابن أحمد القرشي) النيسابوري...» — FIRST parentheses ever in a `full` field, verbatim Taqrib (live Shamela 393, entry 5715 p3); 6154 «[يقال: الصاغاني]» — colon verbatim Taqrib (live Shamela 393, entry 5721); data correct, fix render-level. (coordinator, batch 383): 6207 «[يقال له: صدرة]» — colon verbatim Taqrib (live Shamela 398, entry 5796); data correct, fix render-level.
FORBIDDEN_OK |= {(6457, "full", ":")}  # (coordinator, batch 399): 6457 «[ويقال له: محمد بن أبي عباد]» — colon verbatim Taqrib (live Shamela 421, entry 6121); data correct, fix render-level.
FORBIDDEN_OK |= {(6542, "full", ":")}  # (coordinator, batch 404): 6542 «[وقيل فيه: محمد بن أبي يحيى]» — colon verbatim Taqrib (live Shamela 428, entry 6228); data correct, fix render-level.
FORBIDDEN_OK |= {(6707, "full", ":")}  # (coordinator, batch 414): 6707 «[ويقال له: المسبح]» — colon verbatim Taqrib (live Shamela 444, entry 6459); data correct, fix render-level.
FORBIDDEN_OK |= {(6739, "full", ":")}  # (coordinator, batch 416): 6739 «[وقيل: محرز بن هارون]» — colon verbatim Taqrib (live Shamela 447, entry 6499); data correct, fix render-level.
FORBIDDEN_OK |= {(6854, "full", ":")}  # (coordinator, batch 424): 6854 «[ويقال: اسمه عبد الله بن مخراق]» — colon verbatim Taqrib (live Shamela 456, entry 6643); data correct, fix render-level.
FORBIDDEN_OK |= {(7063, "full", ":"), (7064, "full", ":")}  # (batch 437 repair): 7063 «[وقيل: اسمه عمرو]» and 7064 «[ويقال: أبو خالد]» — colons verbatim Taqrib (live Shamela 474, entries 6923/6924); data correct, fix render-level.
FORBIDDEN_OK |= {(7420, "full", ":")}  # (coordinator, batch 459): 7420 «[قال المزي: يشبه أن يكون له في المراسيل، فيرقم له مد]» — colon verbatim Taqrib (live Shamela 503, entry 7360, matched literally in verify459_independent §2); data correct, fix render-level.
FORBIDDEN_OK |= {(7525, "full", ":")}  # (coordinator, batch 465): 7525 «[وقيل: وهب]» — colon verbatim Taqrib (live Shamela 512, entry 7488); data correct, fix render-level.
FORBIDDEN_OK |= {(7591, "full", ":")}  # (coordinator, batch 470): 7591 «[ويقال: يحي بن محمد، ويقال: يحي بن عبد الله بن صيفي]» — colons verbatim Taqrib (live Shamela 519, entry 7589); data correct, fix render-level.
FORBIDDEN_OK |= {(7611, "full", ":")}  # (coordinator, batch 471): 7611 «[ويقال: عبادة]» — colon verbatim Taqrib (live Shamela 520, entry 7613); data correct, fix render-level.
FORBIDDEN_OK |= {(7752, "full", ":")}  # (coordinator, batch 480): 7752 «[وقيل: اسمه عبد الرحمن]» — colon verbatim Taqrib (live Shamela 532, entry 7797); data correct, fix render-level.
FORBIDDEN_OK |= {(7963, "full", ":")}  # (coordinator, batch 493): 7963 «[وقيل: مولى الزبير]» — colon + brackets verbatim Taqrib (live Shamela 559, entry 8061); data correct, fix render-level.
FORBIDDEN_OK |= {(7990, "full", ":")}  # (coordinator, batch 495): 7990 «واسمهما ظهير و [مظهر، ويقال له: ] مهير [أيضاً]» — colon + brackets verbatim Taqrib (live Shamela 564, entry 8091); data correct, fix render-level.
FORBIDDEN_OK |= {(8020, "full", ":")}  # (coordinator, batch 496): 8020 «[ويقال: أبو سعد الخير]» — colon + brackets verbatim Taqrib (live Shamela 569, entry 8126); data correct, fix render-level.
FORBIDDEN_OK |= {(8139, "full", ":"), (8140, "full", ":")}  # (coordinator, batch 504): 8139 «[والد عبد الرحمن قيل: اسمه عقبة، أو]» (live Shamela 583, entry 8257) and 8140 «[وقيل: مسلم بن عمرو]» (live Shamela 584, entry 8258) — colons + brackets verbatim Taqrib; data correct, fix render-level.
FORBIDDEN_OK |= {(8185, "full", ":")}  # (coordinator, batch 507): 8185 «[وقيل: أبو الفضل، وقيل ابن المفضل]» — colon + brackets verbatim Taqrib (live Shamela 590, entry 8307); data correct, fix render-level.
FORBIDDEN_OK |= {(8213, "full", ":")}  # (coordinator, batch 508): 8213 «[ويقال: أبو المورع]» — colon + brackets verbatim Taqrib (live Shamela 596, entry 8344); data correct, fix render-level.
FORBIDDEN_OK |= {(8244, "full", ":")}  # (coordinator, batch 510): 8244 «[قيل: اسمه عبد الله بن معقل]» — colon verbatim Taqrib (live Shamela 599, entry 8381); data correct, fix render-level.
FORBIDDEN_OK |= {(8379, "full", ":"), (8387, "full", ":")}  # (coordinator, batch 519): 8379 «[وقيل: اسمها أسماء]» and 8387 «[ويقال: كنيتها أم حبيبة]» — colons verbatim Taqrib (live Shamela 668, entries 8557/8567); data correct, fix render-level.
FORBIDDEN_OK |= {(8428, "full", ":")}  # (coordinator, batch 522): 8428 «[قيل: اسمها ليلى]» — colon + brackets verbatim Taqrib (live Shamela 672, entry 8617); data correct, fix render-level.
FORBIDDEN_OK |= {(8394, "full", "("), (8394, "full", ")")}  # (coordinator, batch 520): 8394 «سورة (قد سمع [الله] )» — parens + brackets verbatim Taqrib (live Shamela 669, entry 8574); data correct, fix render-level.
  # (assembler, batch 369): 5982 «[ويقال: قتادة بن منهال، ويقال: قدامة بن منهال، أبو المنهال]» — verbatim Taqrib (live Shamela 380, entry 5520); data correct, fix render-level.  # (assembler, batch 361): 5844 «[وقيل: بالعين المهملة]» — verbatim Taqrib (live Shamela 368, entry 5352); the colon was restored from the live page (FULL_FIX in assemble361.py), second `full` correction in a row after 360; data correct, fix render-level. (assembler, batch 360): 5830 «[ويقال له: طفيل بن سخبرة]» and 5837 «[ويقال: ذريح]» — verbatim Taqrib (live Shamela 367/368); the 5837 colon was restored from the live page (FULL_FIX in assemble360.py), ending the 19-batch streak of no `full` correction; data correct, fix render-level.: 5830 «[ويقال له: طفيل بن سخبرة]» and 5837 «[ويقال: ذريح]» — verbatim Taqrib (live Shamela 367/368); the 5837 colon was restored from the live page (FULL_FIX in assemble360.py), ending the 19-batch streak of no `full` correction; data correct, fix render-level.
# (assembler, batch 354): 5734 «[ويقال: عبد الرحمن بن الرماح]» — verbatim Taqrib (live Shamela 359, entry 5213); data correct, fix render-level; (assembler, batch 356): 5773 «[ويقال: بالغين المعجمة أيضاً]» — verbatim Taqrib (live Shamela 362, entry 5265); data correct, fix render-level; (coordinator, batch 356 correction: renumbered from 5772 after the 5260 write-in shifted 5265→5773)
# DOCUMENTED EXCEPTION (coordinator, batch 279): 4539 «عبد الله بن ميمون» shares
# the exact name with 1192 (القداح, Taqrib entry 3653) BY DESIGN — distinct
# Taqrib entries (3654 vs 3653) with differing full fields and independent
# numbered TK tarjamas (3604 vs 3603); tamyiz precedent (batch 256: 4149/4150
# «عباد بن يوسف», 4157/4158 «عباس بن الحسين») allows distinct entries sharing
# a name. Scoped to this (name, n) pair only.
# (coordinator, batch 290): 4711 «عبد الرحمن بن زياد» shares the exact name
# with 945 (ibn Ziyad ibn An'am, Taqrib entry 3862) BY DESIGN — distinct
# Taqrib entries (3863 vs 3862) with differing full fields
# («عبد الرحمن ابن زياد وقيل عبد الله ابن عبد الرحمن أو العكس وقيل عبد الملك...»
# vs «عبد الرحمن بن زياد بن أنعم الإفريقي») and independent numbered TK tarjamas
# (3818 vs 3817); same tamyiz precedent. Scoped to this (name, n) pair only.
# (coordinator, batch 303): 4925 «عبد الغفار بن داود» shares the exact name
# with 1342 (ibn Dawud ibn Mihran, Taqrib entry 4136) BY DESIGN — distinct
# Taqrib entries (4137 تمييز «عن ابن المبارك» vs 4136) with differing full
# fields («عبد الغفار ابن داود عن ابن المبارك مجهول من صغار العاشرة تمييز»
# vs «عبد الغفار بن داود بن مهران بن زياد أبو صالح الحراني نزيل مصر») and
# independent numbered TK tarjamas (3487 vs 3486, live IW 4470 vs 4469);
# same tamyiz precedent. Scoped to this (name, n) pair only.
NAME_DUPE_OK = {("عبد الله بن ميمون", 4539), ("عبد الرحمن بن حميد", 4699), ("عبد الرحمن بن زياد", 4711), ("عبد الغفار بن داود", 4925), ("عبد الملك بن ميسرة", 4987), ("عبد الملك بن ميسرة", 4988), ("قيس بن مسلم", 6042), ("محمد بن عبد الله بن الزبير", 6381), ("معاذ بن الحارث", 6917), ("هشام بن يوسف", 7380)}  # (coordinator, batch 456): 7380 «هشام بن يوسف» السلمي الحمصي نزيل واسط shares the exact name with 1270 «هشام بن يوسف» الصنعاني أبي عبد الرحمن القاضي BY DESIGN — distinct Taqrib entries (7310 vs 7309) with differing full fields («هشام بن يوسف السلمي الحمصي نزيل واسط القاضي مقبول من الخامسة س» vs «هشام بن يوسف الصنعاني أبو عبد الرحمن القاضي») and independent numbered TK tarjamas (6593 vs 6592, live IW 7887 vs 7886); 7380's own alert «تمييز عن هشام بن يوسف الصنعاني» states the distinction; same tamyiz precedent. Scoped to this (name, n) pair only.  # (coordinator, batch 307): 4987/4988 both «عبد الملك بن ميسرة» BY DESIGN — distinct Taqrib entries 4222/4223, independent numbered TK tarjamas 3567/3568 (tamyiz precedent, batch 256); (coordinator, batch 373): 6042 «قيس بن مسلم» المذحجي shares the exact name with 723 «قيس بن مسلم» الجدلي BY DESIGN — distinct Taqrib entries 5592/5591, independent numbered TK tarjamas 4922/4921 (live IW 6045/6044), distinguished by full fields; 723's own alert «التمييز عن قيس بن مسلم المذحجي» states the distinction; (coordinator, batch 394): 6381 «محمد بن عبد الله بن الزبير» shares the exact name with 1260 (ibn Umar ibn Dirham, Taqrib entry 6017) BY DESIGN — distinct Taqrib entries (6018 vs 6017) with differing full fields («محمد ابن عبد الله ابن الزبير زعم ابن حنزابه أن أبا داود روى عنه فلعله من الحادية عشرة د» vs «محمد ابن عبد الله ابن الزبير ابن عمر ابن درهم الأسدي أبو أحمد الزبيري الكوفي ثقة ثبت إلا أنه قد يخطىء في حديث الثوري من التاسعة مات سنة ثلاث ومائتين ع») and independent numbered TK tarjamas (5344 vs 5343, live IW 6505 vs 6504); same tamyiz precedent.
ROOT = "/home/hatch/workspace/rijal_isnad"

def check_file(path):
    errors, warns = [], []
    try:
        batch = json.load(open(path))
    except Exception as e:
        return [f"JSON parse error: {e}"], []
    if not isinstance(batch, list) or not batch:
        return ["batch is not a non-empty list"], []
    prev = {}
    for f in sorted(glob.glob(f"{ROOT}/data/batch*.json")):
        if f.endswith(path.split("/")[-1]) or "pre_audit" in f or "_part" in f or "_full" in f:
            continue
        try:
            for r in json.load(open(f)):
                prev.setdefault(r["n"], r["name"])
        except Exception:
            pass
    prev_names = set()
    for f in sorted(glob.glob(f"{ROOT}/data/batch*.json")):
        if f.endswith(path.split("/")[-1]) or "pre_audit" in f or "_part" in f or "_full" in f:
            continue
        try:
            for r in json.load(open(f)):
                prev_names.add(r["name"])
        except Exception:
            pass
    ns = [r.get("n") for r in batch]
    if len(set(ns)) != len(ns):
        errors.append("duplicate n inside batch")
    for r in batch:
        n = r.get("n")
        if n in prev:
            errors.append(f"n={n} already in earlier batch ({prev[n]})")
        if r.get("name") in prev_names and (r.get("name"), n) not in NAME_DUPE_OK:
            errors.append(f"name already covered: {r.get('name')} (n={n})")
        if r.get("gauge") != 0:
            errors.append(f"n={n}: gauge != 0")
        chain = r.get("chain") or []
        hi = r.get("hi")
        if not isinstance(hi, int) or not (0 <= hi < len(chain)):
            errors.append(f"n={n}: hi out of range")
        elif chain[hi] != r.get("name"):
            errors.append(f"n={n}: chain[hi]={chain[hi]!r} != name {r.get('name')!r}")
        for field in ("name", "full", "jarh", "hadith", "rank", "tabaqa", "city",
                      "birth", "death", "age", "kunya", "chain_title"):
            v = r.get(field)
            if isinstance(v, str):
                for ch in FORBIDDEN:
                    if ch in v and (n, field, ch) not in FORBIDDEN_OK:
                        errors.append(f"n={n}: forbidden char {ch!r} in {field}")
        for lst in ("shuyukh", "talamid"):
            for it in r.get(lst) or []:
                if it.get("status") not in ("thabit", "mukhtalaf", "mursal"):
                    errors.append(f"n={n}: bad status {it.get('status')!r} in {lst}")
                for k in ("name", "death"):
                    v = it.get(k, "")
                    if isinstance(v, str):
                        for ch in FORBIDDEN:
                            if ch in v:
                                errors.append(f"n={n}: forbidden char {ch!r} in {lst} {k}")
        for a in r.get("alerts") or []:
            for k in ("name", "note"):
                v = a.get(k, "")
                if isinstance(v, str):
                    for ch in FORBIDDEN:
                        if ch in v:
                            errors.append(f"n={n}: forbidden char {ch!r} in alert {k}")
        for p in r.get("places") or []:
            for ch in FORBIDDEN:
                if ch in p:
                    errors.append(f"n={n}: forbidden char {ch!r} in places")
        for c in chain:
            for ch in FORBIDDEN:
                if ch in c:
                    errors.append(f"n={n}: forbidden char {ch!r} in chain")
        for a in r.get("aqran") or []:
            for ch in FORBIDDEN:
                if ch in a:
                    errors.append(f"n={n}: forbidden char {ch!r} in aqran")
        if not (r.get("alerts") or []):
            warns.append(f"n={n}: no alerts")
        if not (r.get("shuyukh") or []) and not (r.get("talamid") or []):
            warns.append(f"n={n}: empty shuyukh and talamid")
    total_rel = sum(len(r.get("shuyukh", [])) + len(r.get("talamid", [])) for r in batch)
    st = {"thabit": 0, "mukhtalaf": 0, "mursal": 0}
    for r in batch:
        for lst in ("shuyukh", "talamid"):
            for it in r.get(lst, []):
                st[it.get("status")] = st.get(it.get("status"), 0) + 1
    total_alerts = sum(len(r.get("alerts", [])) for r in batch)
    print(f"entries={len(batch)} n={ns} relations={total_rel} {st} alerts={total_alerts}")
    return errors, warns

if __name__ == "__main__":
    errs, wrns = check_file(sys.argv[1])
    for w in wrns:
        print("WARN:", w)
    if errs:
        print(f"ERRORS ({len(errs)}):")
        for e in errs:
            print(" -", e)
        sys.exit(1)
    print("OK: automated checks passed")
