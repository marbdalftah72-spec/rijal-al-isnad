#!/usr/bin/env python3
"""Merge batch 226 parts A-D into data/batch226.json + full + trim_dropped.
Rebuilds trim_dropped from full-vs-trimmed exact-name comparison (batch 222 lesson:
never trust a shared trim file written by several parts).
Also runs coordinator checks: dropped==part files, all dropped thabit, no chain
member dropped, no non-thabit missing from trimmed, forbidden-char scan, rank/
tabaqa/full vs the Taqrib texts fetched from Shamela 176/177, chain-title widths.
Usage: python3 merge_batch226.py
"""
import json, re, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = "/home/hatch/workspace/rijal_isnad"
parts = "ABCD"
trimmed, full = [], []
for X in parts:
    trimmed += json.load(open(f"{ROOT}/data/batch226_part{X}.json"))
    full += json.load(open(f"{ROOT}/data/batch226_part{X}_full.json"))
trimmed.sort(key=lambda r: r["n"])
full.sort(key=lambda r: r["n"])
assert [r["n"] for r in trimmed] == list(range(3682, 3698)), [r["n"] for r in trimmed]
assert [r["n"] for r in full] == list(range(3682, 3698))
# COORDINATOR FIXES (batch 226): safety net only — the Prophet must NOT sit
# in a shuyukh box (precedent 1164); chain heads normalised to «رسول الله».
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
for fx in sorted(set(fixes)):
    print("FIX", fx)
json.dump(trimmed, open(f"{ROOT}/data/batch226.json", "w"), ensure_ascii=False, indent=1)
json.dump(full, open(f"{ROOT}/data/batch226_full.json", "w"), ensure_ascii=False, indent=1)
json.dump(full, open(f"{ROOT}/data/full_lists_archive/batch226_full.json", "w"), ensure_ascii=False, indent=1)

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
json.dump(dropped, open(f"{ROOT}/data/batch226_trim_dropped.json", "w"), ensure_ascii=False, indent=1)

errors, warns = [], []
# cross-check vs part trim files
for X in parts:
    pt = json.load(open(f"{ROOT}/data/batch226_part{X}_trim.json"))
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
# rank/tabaqa/full vs Taqrib texts (Shamela 176/177, from taqrib_norm.txt)
TAQRIB = {
 3682: ("مجهول", "الخامسة", "سليمان ابن جابر الهجري مجهول من الخامسة ت س"),
 3683: ("ثقة", "الثالثة", "سليمان ابن الجهم ابن أبي الجهم الأنصاري الحارثي أبو الجهم الجوزجاني مولى البراء ثقة من الثالثة د س ق"),
 3684: ("مجهول", "السادسة", "سليمان ابن خربوذ بفتح المعجمة وتشديد الراء بعدها موحدة مضمومة مجهول من السادسة د"),
 3685: ("ثقة", "الحادية عشرة", "سليمان ابن داود ابن حماد المهري أبو الربيع المصري ابن أخي رشدين ثقة من الحادية عشرة مات سنة ثلاث وخمسين د س"),
 3686: ("غير مذكورة", "الحادية عشرة", "سليمان ابن داود ابن رشيد البغدادي الأحول أبو الربيع الختلي بضم المعجمة وتشديد المثناة من الحادية عشرة مات سنة إحدى وثلاثين م"),
 3687: ("مجهول", "السادسة", "سليمان ابن داود ابن مسلم الهنائي البصري الصائغ المؤذن وربما نسب إلى جده مجهول من السادسة ق"),
 3688: ("صدوق", "السابعة", "سليمان ابن داود الخولاني أبو داود الدمشقي سكن داريا صدوق من السابعة مد س"),
 3689: ("صدوق", "العاشرة", "سليمان ابن داود المباركي ويقال سليمان ابن محمد وهو أقوى أبو داود الواسطي صدوق من العاشرة م س"),
 3690: ("مقبول", "السادسة", "سليمان ابن راشد المصري مقبول من السادسة بخ"),
 3691: ("ثقة", "الخامسة", "سليمان ابن زياد الحضرمي المصري ثقة من الخامسة تم ق"),
 3692: ("مقبول", "الثالثة", "سليمان ابن زيد ابن ثابت الأنصاري مقبول من الثالثة بخ"),
 3693: ("ضعيف", "الخامسة", "سليمان ابن زيد المحاربي أو الأزدي أبو إدام [آدم] الكوفي ضعيف رماه يحيى ابن معين من الخامسة بخ"),
 3694: ("صدوق", "الثالثة", "سليمان ابن سحيم أبو أيوب المدني صدوق من الثالثة م د س ق"),
 3695: ("ضعيف", "الثامنة", "سليمان ابن سفيان التيمي مولاهم أبو سفيان المدني ضعيف من الثامنة ت"),
 3696: ("ضعيف", "الثامنة", "سليمان ابن سفيان عراقي ضعيف من الثامنة أيضا تمييز"),
 3697: ("ثقة", "الحادية عشرة", "سليمان ابن سلم ابن سابق الهدادي بفتح الهاء وتخفيف الدال أبو داود المصاحفي البلخي ثقة من الحادية عشرة مات سنة ثمان وثلاثين د ت س"),
}
for r in trimmed:
    rk, tb, fu = TAQRIB[r["n"]]
    if r["rank"] != rk:
        errors.append(f"n={r['n']}: rank {r['rank']!r} != Taqrib {rk!r}")
    if r["tabaqa"] != tb:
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
