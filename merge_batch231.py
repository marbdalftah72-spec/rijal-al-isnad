#!/usr/bin/env python3
"""Merge batch 231 parts A-D into data/batch231.json / batch231_full.json /
batch231_trim_dropped.json, applying the coordinator's corrections
(verified from direct headers / direct page reads) to both the
trimmed and full copies. Also archives the merged full lists.
"""
import json, shutil

ROOT = "/home/hatch/workspace/rijal_isnad"

def load(fn):
    return json.load(open(f"{ROOT}/data/{fn}", encoding="utf-8"))

# ---- coordinator corrections (verified from direct pages) ----
def fix_alerts(e):
    n = e["n"]
    for a in e["alerts"]:
        if n == 3770 and a["name"] == "تمييزه عن سهل بن عثمان":
            # سهل بن عثمان بن فارس هو الرقم 1470 (مدخل 2664) لا 1565؛
            # 1565 هو سهل بن محمد بن عثمان السجستاني (مدخل 2666).
            old = "وليس سهل بن عثمان بن فارس الكندي رقم 1565"
            new = "وليس سهل بن عثمان بن فارس الكندي رقم 1470"
            assert old in a["note"], f"3770 alert text changed: {a['note'][:120]}"
            a["note"] = a["note"].replace(old, new)
        if n == 3772 and a["name"] == "الجرح وحكم التقريب":
            # صفحة إسلام ويب 2839 تطبع «وقد سمع عشيم من أبيه» وهو تحريف
            # طباعي؛ والصواب «وقد سمع سهل من أبيه» كما في المطبوع.
            add = (" تنبيه المنسق ـ صفحة إسلام ويب تطبع في هذا الموضع «وقد سمع "
                   "عشيم من أبيه» وهو تحريف طباعي، والصواب «وقد سمع سهل من "
                   "أبيه» كما في المطبوع، فأثبتنا الجرح كذلك.")
            assert "عشيم" not in a["note"], a["note"][:120]
            assert add not in a["note"]
            a["note"] = a["note"] + add

# ---- coordinator chain-name fix (box name must match chain exactly) ----
def fix_chain(e):
    if e["n"] == 3768:
        # السلسلة تستعمل الصيغة المختصرة «سهل بن أبي الصغدي» بينما صندوق
        # التلميذ (وقائمة المزي) بالصيغة الكاملة؛ وحّدنا السلسلة وعنوانها
        # على اسم الصندوق حتى يطابق مؤشر التظليل (سابقة الدفعة 230).
        assert e["chain"] == ["مالك بن أنس", "سهل بن صقير الخلاطي",
                              "سهل بن أبي الصغدي"], e["chain"]
        assert e["chain_title"] == "روايته عن مالك بن أنس إلى سهل بن أبي الصغدي"
        e["chain"][2] = "سهل بن أبي الصغدي وهو ابن زنجلة الرازي"
        e["chain_title"] = ("روايته عن مالك بن أنس إلى سهل بن أبي الصغدي "
                            "وهو ابن زنجلة الرازي")

trimmed, full, trimrec = [], [], {}
for p in ("A", "B", "C", "D"):
    tp = load(f"batch231_part{p}.json")
    fp = load(f"batch231_part{p}_full.json")
    tr = load(f"batch231_part{p}_trim.json")
    assert len(tp) == 4 and len(fp) == 4 and len(tr) == 4, p
    for e in tp + fp:
        fix_alerts(e)
        fix_chain(e)
    trimmed += tp
    full += fp
    for r in tr:
        trimrec[str(r["n"])] = {
            "shuyukh": [x["name"] for x in r.get("dropped_shuyukh", [])],
            "talamid": [x["name"] for x in r.get("dropped_talamid", [])],
        }

trimmed.sort(key=lambda e: e["n"])
full.sort(key=lambda e: e["n"])
assert [e["n"] for e in trimmed] == list(range(3762, 3778)), [e["n"] for e in trimmed]
assert [e["n"] for e in full] == list(range(3762, 3778))
assert set(trimrec) == {str(n) for n in range(3762, 3778)}, sorted(trimrec)

# template keys must match batch230 exactly
b230 = load("batch230.json")
assert set(trimmed[0].keys()) == set(b230[0].keys()), (
    set(trimmed[0].keys()) ^ set(b230[0].keys()))
for e in trimmed + full:
    assert e["gauge"] == 0, e["n"]

# trim consistency: trimmed + dropped == full, by name, per narrator
for e in trimmed:
    fe = next(x for x in full if x["n"] == e["n"])
    dr = trimrec[str(e["n"])]
    for kind in ("shuyukh", "talamid"):
        got = sorted([x["name"] for x in e[kind]] + dr[kind])
        want = sorted([x["name"] for x in fe[kind]])
        assert got == want, (e["n"], kind, set(got) ^ set(want))
        # dropped must all be thabit in the full lists
        for name in dr[kind]:
            st = [x["status"] for x in fe[kind] if x["name"] == name]
            assert st == ["thabit"], (e["n"], kind, name, st)
    chain_names = set(e["chain"])
    box = {x["name"] for x in e["shuyukh"]} | {x["name"] for x in e["talamid"]}
    # 'رسول الله' may head a Sahabi chain (precedent 1164/3744) without
    # being a box member; the narrator's own name is the chain's middle.
    assert chain_names <= box | {e["name"], "رسول الله"}, (
        e["n"], chain_names - box - {e["name"], "رسول الله"})

# no duplicate names inside the batch
names = [e["name"] for e in trimmed]
assert len(names) == len(set(names)), names

json.dump(trimmed, open(f"{ROOT}/data/batch231.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
json.dump(full, open(f"{ROOT}/data/batch231_full.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
json.dump({"batch": 231, "dropped": trimrec},
          open(f"{ROOT}/data/batch231_trim_dropped.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
shutil.copyfile(f"{ROOT}/data/batch231_full.json",
                f"{ROOT}/data/full_lists_archive/batch231_full.json")

# totals
fs = sum(len(e["shuyukh"]) + len(e["talamid"]) for e in full)
ts = sum(len(e["shuyukh"]) + len(e["talamid"]) for e in trimmed)
al = sum(len(e["alerts"]) for e in trimmed)
mursal = sum(1 for e in trimmed for k in ("shuyukh", "talamid")
             for x in e[k] if x["status"] == "mursal")
mukht = sum(1 for e in trimmed for k in ("shuyukh", "talamid")
            for x in e[k] if x["status"] == "mukhtalaf")
sahabi = sum(1 for e in trimmed if e["rank"] == "صحابي")
print(f"merged: entries={len(trimmed)} n={trimmed[0]['n']}-{trimmed[-1]['n']}")
print(f"full relations={fs} trimmed relations={ts} dropped={fs-ts}")
print(f"alerts={al} mursal={mursal} mukhtalaf={mukht} sahabi-rank={sahabi}")
print("WROTE data/batch231.json data/batch231_full.json "
      "data/batch231_trim_dropped.json data/full_lists_archive/batch231_full.json")
