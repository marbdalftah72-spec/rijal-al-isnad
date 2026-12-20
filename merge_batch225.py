#!/usr/bin/env python3
"""Merge batch 224 parts A-D into data/batch225.json + full + trim_dropped.
Rebuilds trim_dropped from full-vs-trimmed exact-name comparison (batch 222 lesson:
never trust a shared trim file written by several parts).
Also runs coordinator checks: dropped==part files, all dropped thabit, no chain
member dropped, no non-thabit missing from trimmed, forbidden-char scan, rank/
tabaqa/full vs the Taqrib texts fetched from Shamela 172/173, chain-title widths.
Usage: python3 merge_batch225.py
"""
import json, re, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = "/home/hatch/workspace/rijal_isnad"
parts = "ABCD"
trimmed, full = [], []
for X in parts:
    trimmed += json.load(open(f"{ROOT}/data/batch225_part{X}.json"))
    full += json.load(open(f"{ROOT}/data/batch225_part{X}_full.json"))
trimmed.sort(key=lambda r: r["n"])
full.sort(key=lambda r: r["n"])
assert [r["n"] for r in trimmed] == list(range(3666, 3682)), [r["n"] for r in trimmed]
assert [r["n"] for r in full] == list(range(3666, 3682))
# COORDINATOR FIXES (batch 225, documented in audit_batch225.md):
# (1) The Prophet must NOT sit in a shuyukh box (precedent 1164): 3666/3678
# already have empty shuyukh and «رسول الله» chain heads; the checks below are
# a safety net only.
# (2) Two researchers dropped a Taqrib qualifier from `full`: 3666 lost
# «بكسر اللام» and 3670 lost «بالتصغير» (both present in the Shamela text).
# Restore them in trimmed + full so `full` matches the Taqrib text exactly.
# (3) 3674 keeps «[وقيل سليمان]» without the colon: the Shamela text has
# «[وقيل: سليمان]» but «:» is forbidden in visible fields, so the colon-less
# form is the correct adaptation (warn expected, not an error).
fixes = []
for lst in (trimmed, full):
    for r in lst:
        if any(s["name"] == "النبي محمد" for s in r["shuyukh"]):
            r["shuyukh"] = [s for s in r["shuyukh"] if s["name"] != "النبي محمد"]
            fixes.append(f"n={r['n']}: removed «النبي محمد» from shuyukh")
        if r["chain"] and r["chain"][0] == "النبي محمد":
            r["chain"][0] = "رسول الله"
            fixes.append(f"n={r['n']}: chain head «النبي محمد» -> «رسول الله»")
        if "النبي محمد" in r["chain_title"]:
            r["chain_title"] = r["chain_title"].replace("النبي محمد", "رسول الله")
            fixes.append(f"n={r['n']}: chain_title normalised to «رسول الله»")
        for a in r["alerts"]:
            if "وفاة النبي محمد 11 هـ" in a.get("note", ""):
                a["note"] = a["note"].replace("ووفاة النبي محمد 11 هـ، ", "").replace("، ووفاة النبي محمد 11 هـ", "")
                fixes.append(f"n={r['n']}: dropped stale «وفاة النبي محمد 11 هـ» from alert «{a['name']}»")
        if r["n"] == 3666 and "بكسر اللام" not in r["full"]:
            r["full"] = r["full"].replace("سلمة ابن قيس", "سلمة بكسر اللام ابن قيس")
            fixes.append("n=3666: restored «بكسر اللام» in full")
        if r["n"] == 3670 and "بالتصغير" not in r["full"]:
            r["full"] = r["full"].replace("سليم ابن أخضر", "سليم بالتصغير ابن أخضر")
            fixes.append("n=3670: restored «بالتصغير» in full")
for fx in sorted(set(fixes)):
    print("FIX", fx)
json.dump(trimmed, open(f"{ROOT}/data/batch225.json", "w"), ensure_ascii=False, indent=1)
json.dump(full, open(f"{ROOT}/data/batch225_full.json", "w"), ensure_ascii=False, indent=1)
json.dump(full, open(f"{ROOT}/data/full_lists_archive/batch225_full.json", "w"), ensure_ascii=False, indent=1)

# rebuild trim_dropped from comparison
dropped = []
for t, f in zip(trimmed, full):
    assert t["n"] == f["n"]
    ts = {s["name"] for s in t["shuyukh"]}; tt = {s["name"] for s in t["talamid"]}
    ds = [s for s in f["shuyukh"] if s["name"] not in ts]
    dt = [s for s in f["talamid"] if s["name"] not in tt]
    dropped.append({"n": t["n"],
                    "dropped_shuyukh": [{"name": s["name"], "status": s["status"]} for s in ds],
                    "dropped_talamid": [{"name": s["name"], "status": s["status"]} for s in dt]})
json.dump(dropped, open(f"{ROOT}/data/batch225_trim_dropped.json", "w"), ensure_ascii=False, indent=1)

errors, warns = [], []
# cross-check vs part trim files
for X in parts:
    pt = json.load(open(f"{ROOT}/data/batch225_part{X}_trim.json"))
    if not isinstance(pt, list):
        errors.append(f"part {X} trim is not a list"); continue
    for e in pt:
        m = [d for d in dropped if d["n"] == e["n"]]
        if not m:
            errors.append(f"part {X} trim n={e['n']} not in merged"); continue
        m = m[0]
        def _names(lst):
            return [(d["name"] if isinstance(d, dict) else d) for d in lst]
        if _names(e.get("dropped_shuyukh", [])) != [d["name"] for d in m["dropped_shuyukh"]]:
            errors.append(f"n={e['n']}: part trim shuyukh != rebuilt")
        if _names(e.get("dropped_talamid", [])) != [d["name"] for d in m["dropped_talamid"]]:
            errors.append(f"n={e['n']}: part trim talamid != rebuilt")
# all dropped thabit; no chain member dropped; no non-thabit missing
n_full_rel = n_trim_rel = n_drop = n_alerts = 0
n_mukhtalaf = n_mursal = 0
for t, f in zip(trimmed, full):
    n_full_rel += len(f["shuyukh"]) + len(f["talamid"])
    n_trim_rel += len(t["shuyukh"]) + len(t["talamid"])
    n_alerts += len(t["alerts"])
    chain_set = set(t["chain"])
    tnames = {s["name"] for s in t["shuyukh"]} | {s["name"] for s in t["talamid"]}
    fnames = {s["name"] for s in f["shuyukh"]} | {s["name"] for s in f["talamid"]}
    for s in f["shuyukh"] + f["talamid"]:
        if s["status"] == "mukhtalaf":
            n_mukhtalaf += 1
            if s["name"] not in tnames:
                errors.append(f"n={t['n']}: mukhtalaf {s['name']} dropped!")
        elif s["status"] == "mursal":
            n_mursal += 1
            if s["name"] not in tnames:
                errors.append(f"n={t['n']}: mursal {s['name']} dropped!")
    for c in chain_set:
        # chain links from a hadith isnad beyond the direct lists (e.g. رسول الله)
        # are allowed; only a chain member present in the FULL lists must survive trim
        if c != t["name"] and c in fnames and c not in tnames:
            errors.append(f"n={t['n']}: chain member {c} not in trimmed boxes")
    for d in dropped:
        if d["n"] == t["n"]:
            n_drop += len(d["dropped_shuyukh"]) + len(d["dropped_talamid"])
            for s in d["dropped_shuyukh"] + d["dropped_talamid"]:
                if s["status"] != "thabit":
                    errors.append(f"n={t['n']}: non-thabit dropped {s['name']}")
                if s["name"] in chain_set:
                    errors.append(f"n={t['n']}: chain member dropped {s['name']}")
# forbidden-char scan (visible fields only; status values excluded by design)
FORBIDDEN = ["(", ")", ":", "\ufdfa", "/", "+", "\u2014", "\ufffd"]
LAT = re.compile(r"[A-Za-z]")
def walk(o, path, n):
    if isinstance(o, str):
        for ch in FORBIDDEN:
            if ch in o:
                errors.append(f"n={n}: forbidden {ch!r} in {path}: {o[:60]}")
        if LAT.search(o):
            errors.append(f"n={n}: latin in {path}: {o[:60]}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, f"{path}[{i}]", n)
    elif isinstance(o, dict):
        for k, v in o.items():
            if k == "status":
                continue
            walk(v, f"{path}.{k}", n)
for r in trimmed:
    walk(r, "r", r["n"])
# rank/tabaqa/full vs Taqrib texts (Shamela 174/175, fetched by coordinator)
TAQRIB = {
 3666: ("صحابي", "الأولى", "سلمة بكسر اللام ابن قيس ويقال نفيع ويقال غير ذلك الجرمي البصري صحابي له وفادة وهو والد عمرو خ د س"),
 3667: ("مقبول", "السادسة", "سليط بفتح أوله وكسر اللام ابن أيوب ابن الحكم الأنصاري المدني مقبول من السادسة د س"),
 3668: ("مجهول", "السادسة", "سليط ابن عبد الله الطهوي بفتحتين مجهول من السادسة ق"),
 3669: ("مجهول", "الثالثة", "سليط ابن عبد الله ابن يسار أخو أيوب مجهول من الثالثة تمييز"),
 3670: ("ثقة", "الثامنة", "سليم بالتصغير ابن أخضر البصري ثقة ضابط من الثامنة مات سنة ثمانين م ت س"),
 3671: ("مقبول", "الثالثة", "سليم ابن بلج بفتح الموحدة وسكون اللام بعدها جيم الفزاري مقبول من الثالثة ص"),
 3672: ("منكر الحديث", "السادسة", "سليمان ابن جنادة ابن أبي أمية الأزدي منكر الحديث من السادسة د ت ق"),
 3673: ("لين الحديث", "الثامنة", "سليم ابن مطير من أهل وادي القرى لين الحديث من الثامنة د"),
 3674: ("صدوق", "السادسة", "سليم المكي [وقيل: سليمان] أبو عبيد الله [مولى أم علي] صدوق من السادسة بخ خد س"),
 3675: ("ثقة", "السابعة", "سليم بفتح أوله ابن حيان بمهملة وتحتانية الهذلي البصري ثقة من السابعة ع"),
 3676: ("ضعيف", "السابعة", "سليمان ابن أرقم البصري أبو معاذ ضعيف من السابعة د ت س"),
 3677: ("صدوق", "الثانية عشرة", "سليمان ابن أيوب ابن سليمان ابن داود ابن حذلم الأسدي أبو أيوب الدمشقي صدوق من الثانية عشرة مات سنة تسع وثمانين ومائتين س"),
 3678: ("مجهول", "الرابعة", "سليمان ابن حفص القرشي مجهول أرسل حديثا من الرابعة قد"),
 3679: ("مقبول", "السادسة", "سليمان ابن خارجة ابن زيد ابن ثابت الأنصاري المدني مقبول من السادسة تم"),
 3680: ("مقبول", "الرابعة", "سليمان ابن بَابَيْه المكي مولى بني نوفل مقبول من الرابعة س"),
 3681: ("صدوق", "الحادية عشرة", "سليمان ابن توبة النهرواني ويقال سلمان صدوق من الحادية عشرة مات سنة اثنتين وستين ق"),
}
for r in trimmed:
    rk, tb, fu = TAQRIB[r["n"]]
    if r["rank"] != rk:
        errors.append(f"n={r['n']}: rank {r['rank']!r} != Taqrib {rk!r}")
    if r["tabaqa"] != tb and not (tb == "الأولى" and r["tabaqa"] in ("الأولى", "الطبقة الأولى ـ الصحابة")):
        errors.append(f"n={r['n']}: tabaqa {r['tabaqa']!r} != Taqrib {tb!r}")
    if r["full"] != fu:
        warns.append(f"n={r['n']}: full differs from survey text:\n  got: {r['full']}\n  exp: {fu}")
# chain-title widths (render.py line 299: KUFI_B(24), right-anchored at 1460)
img = Image.new("RGB", (1500, 2121))
d = ImageDraw.Draw(img)
F = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoKufiArabic-Bold.ttf", s)
maxw, maxn = 0, None
for r in trimmed:
    w = d.textlength("أشهر سلسلة يمر بها ـ " + r["chain_title"], font=F(24), direction="rtl", language="ar")
    if w > maxw:
        maxw, maxn = w, r["n"]
    if w > 1420:
        errors.append(f"n={r['n']}: chain_title too wide {w:.1f}px")
print(f"full_relations={n_full_rel} trimmed_relations={n_trim_rel} dropped={n_drop} alerts={n_alerts} mukhtalaf={n_mukhtalaf} mursal={n_mursal}")
print(f"max chain_title width: {maxw:.1f}px (n={maxn})")
print("ERRORS:", len(errors))
for e in errors:
    print("  ERR", e)
print("WARNS:", len(warns))
for w in warns:
    print("  WARN", w)
sys.exit(1 if errors else 0)
