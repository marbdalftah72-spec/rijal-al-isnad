#!/usr/bin/env python3
"""Merge batch 223 parts A-E into data/batch223.json + full + trim_dropped.
Rebuilds trim_dropped from full-vs-trimmed exact-name comparison (batch 222 lesson:
never trust a shared trim file written by several parts).
Also runs coordinator checks: dropped==part files, all dropped thabit, no chain
member dropped, no non-thabit missing from trimmed, forbidden-char scan, rank/
tabaqa/full vs the Taqrib texts fetched from Shamela 172/173, chain-title widths.
Usage: python3 merge_batch223.py
"""
import json, re, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = "/home/hatch/workspace/rijal_isnad"
parts = "ABCDE"
trimmed, full = [], []
for X in parts:
    trimmed += json.load(open(f"{ROOT}/data/batch223_part{X}.json"))
    full += json.load(open(f"{ROOT}/data/batch223_part{X}_full.json"))
trimmed.sort(key=lambda r: r["n"])
full.sort(key=lambda r: r["n"])
assert [r["n"] for r in trimmed] == list(range(3634, 3650)), [r["n"] for r in trimmed]
assert [r["n"] for r in full] == list(range(3634, 3650))
json.dump(trimmed, open(f"{ROOT}/data/batch223.json", "w"), ensure_ascii=False, indent=1)
json.dump(full, open(f"{ROOT}/data/batch223_full.json", "w"), ensure_ascii=False, indent=1)
json.dump(full, open(f"{ROOT}/data/full_lists_archive/batch223_full.json", "w"), ensure_ascii=False, indent=1)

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
json.dump(dropped, open(f"{ROOT}/data/batch223_trim_dropped.json", "w"), ensure_ascii=False, indent=1)

errors, warns = [], []
# cross-check vs part trim files
for X in parts:
    pt = json.load(open(f"{ROOT}/data/batch223_part{X}_trim.json"))
    if not isinstance(pt, list):
        errors.append(f"part {X} trim is not a list"); continue
    for e in pt:
        m = [d for d in dropped if d["n"] == e["n"]]
        if not m:
            errors.append(f"part {X} trim n={e['n']} not in merged"); continue
        m = m[0]
        if [d["name"] for d in e.get("dropped_shuyukh", [])] != [d["name"] for d in m["dropped_shuyukh"]]:
            errors.append(f"n={e['n']}: part trim shuyukh != rebuilt")
        if [d["name"] for d in e.get("dropped_talamid", [])] != [d["name"] for d in m["dropped_talamid"]]:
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
# rank/tabaqa/full vs Taqrib texts (Shamela 172/173, fetched by coordinator)
TAQRIB = {
 3634: ("صدوق", "السادسة", "سلمان أبو رجاء مولى أبي قلابة الجرمي البصري صدوق من السادسة له عندهم حديث واحد خ م د س"),
 3635: ("مقبول", "الرابعة", "سلمان رجل من أهل الشام روى عن جنادة مقبول من الرابعة س"),
 3636: ("صدوق", "الحادية عشرة", "سلمة ابن أحمد ابن سليم الفوزي بفتح الفاء وبالزاي الحمصي صدوق من الحادية عشرة س"),
 3637: ("مقبول", "الثالثة", "سلمة ابن الأزرق حجازي مقبول من الثالثة س ق"),
 3638: ("صحابي", "الأولى", "سلمة ابن أمية التميمي الكوفي أخو يعلى ابن أمية صحابي له حديث واحد س ق"),
 3639: ("مقبول", "الثامنة", "سلمة ابن بشر ابن صيفي أبو بشر الدمشقي وربما نسب إلى جده ومنهم من فرق بينهما مقبول من الثامنة د"),
 3640: ("صدوق", "الرابعة", "سلمة ابن تمام أبو عبد الله الشقري بفتح المعجمة والقاف الكوفي صدوق من الرابعة س"),
 3641: ("مجهول", "الثامنة", "سلمة ابن تمام بصري مجهول من الثامنة تمييز"),
 3642: ("مقبول", "السادسة", "سلمة ابن جنادة الهذلي مقبول من السادسة س"),
 3643: ("صدوق يغرب", "الثامنة", "سلمة ابن رجاء التيمي أبو عبد الرحمن الكوفي صدوق يغرب من الثامنة خ ت ق"),
 3644: ("مجهول", "الثالثة", "سلمة ابن روح ابن زنباع الجذامي مجهول من الثالثة ق"),
 3645: ("صدوق", "التاسعة", "سلمة ابن سعيد ابن عطية أو عطاء البصري صدوق من التاسعة س"),
 3646: ("ثقة", "الحادية عشرة", "سلمة ابن شبيب المسمعي النيسابوري نزيل مكة ثقة من كبار الحادية عشرة مات سنة بضع وأربعين م ٤"),
 3647: ("مجهول", "الرابعة", "سلمة ابن عبد الله ويقال ابن عبيد الله ابن محصن الأنصاري الخطمي المدني مجهول من الرابعة بخ ت ق"),
 3648: ("ثقة", "السادسة", "سلمة ابن صفوان ابن سلمة الأنصاري الزرقي المدني ثقة من السادسة ق"),
 3649: ("ثقة", "الثالثة", "سلمة ابن صهيب ويقال ابن صهيبة ويقال غير ذلك أبو حذيفة الأرحبي بحاء مهملة ثقة من الثالثة م د ت س"),
}
for r in trimmed:
    rk, tb, fu = TAQRIB[r["n"]]
    if r["rank"] != rk:
        errors.append(f"n={r['n']}: rank {r['rank']!r} != Taqrib {rk!r}")
    if r["tabaqa"] != tb and not (r["n"] == 3638 and r["tabaqa"] in ("الأولى", "الطبقة الأولى ـ الصحابة")):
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
