#!/usr/bin/env python3
"""Merge batch 230 parts A-D into data/batch230.json / batch230_full.json /
batch230_trim_dropped.json, applying the coordinator's alert corrections
(break-number reconciliation 49=2799, 50=2807, 51=2812) to both the
trimmed and full copies. Also archives the merged full lists.
"""
import json, shutil

ROOT = "/home/hatch/workspace/rijal_isnad"

def load(fn):
    return json.load(open(f"{ROOT}/data/{fn}", encoding="utf-8"))

# ---- coordinator alert corrections (verified from direct headers) ----
def fix_alerts(e):
    n = e["n"]
    for a in e["alerts"]:
        if n == 3746 and a["name"] == "ترقيم تراجم المزي والتقريب":
            old = ("وإسلام ويب تساوي الترجمة زائد 213 من الترجمة 2586، فالكسر "
                   "التاسع والأربعون عند الترجمة 2585 سمرة بن جندب، والإزاحة "
                   "السابقة زائد 212 ثابتة حتى الترجمة 2584")
            new = ("وإسلام ويب تساوي الترجمة زائد 213 من الترجمة 2587، فالكسر "
                   "التاسع والأربعون صفحة 2799 «سمرة بن معير أبو محذورة، يأتي "
                   "في الكنى» بعد الترجمة 2586، والإزاحة السابقة زائد 212 "
                   "ثابتة حتى الترجمة 2586")
            assert old in a["note"], f"3746 alert text changed: {a['note'][:120]}"
            a["note"] = a["note"].replace(old, new)
        if n == 3757 and a["name"] == "الكسر الخمسون وقع":
            a["name"] = "الكسر الحادي والخمسون وقع"
            assert "فوقع الكسر الخمسون" in a["note"], a["note"][:120]
            a["note"] = a["note"].replace("فوقع الكسر الخمسون",
                                          "فوقع الكسر الحادي والخمسون")
        if n == 3758 and a["name"] == "ترقيم تراجم المزي والتقريب":
            old = ("؛ وصفحة الإحالة المستقلة لسنان بن سعد في 2807 وصفحة "
                   "الإحالة المستقلة لسنان بن منظور في 2812 تفسر انزياح "
                   "الصفحات، أما انزياح ترقيم التراجم واحدا فقد وقع في مدى "
                   "المداخل 2632 إلى 2639 ويحدده باحثا الجزأين أ وب من رأسيهما")
            new = ("؛ وصفحة الإحالة المستقلة لسنان بن سعد في 2807 «الكسر "
                   "الخمسون» وصفحة الإحالة المستقلة لسنان بن منظور في 2812 "
                   "«الكسر الحادي والخمسون» تفسر انزياح الصفحات، أما انزياح "
                   "ترقيم التراجم واحدا فقد وقع عند المدخل 2637 سمير بن نهار "
                   "العبدي البصري، بلا ترجمة مرقمة عند المزي فرُحِّل بالاسم")
            assert old in a["note"], f"3758 alert text changed: {a['note'][:120]}"
            a["note"] = a["note"].replace(old, new)

trimmed, full, trimrec = [], [], {}
for p in ("A", "B", "C", "D"):
    tp = load(f"batch230_part{p}.json")
    fp = load(f"batch230_part{p}_full.json")
    tr = load(f"batch230_part{p}_trim.json")
    assert len(tp) == 4 and len(fp) == 4 and len(tr) == 4, p
    for e in tp + fp:
        fix_alerts(e)
    trimmed += tp
    full += fp
    for r in tr:
        trimrec[str(r["n"])] = {
            "shuyukh": [x["name"] for x in r.get("dropped_shuyukh", [])],
            "talamid": [x["name"] for x in r.get("dropped_talamid", [])],
        }

trimmed.sort(key=lambda e: e["n"])
full.sort(key=lambda e: e["n"])
assert [e["n"] for e in trimmed] == list(range(3746, 3762)), [e["n"] for e in trimmed]
assert [e["n"] for e in full] == list(range(3746, 3762))
assert set(trimrec) == {str(n) for n in range(3746, 3762)}, sorted(trimrec)

# template keys must match batch229 exactly
b229 = load("batch229.json")
assert set(trimmed[0].keys()) == set(b229[0].keys()), (
    set(trimmed[0].keys()) ^ set(b229[0].keys()))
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
        # every chain member must survive in the trimmed lists
    chain_names = set(e["chain"])
    box = {x["name"] for x in e["shuyukh"]} | {x["name"] for x in e["talamid"]}
    # 'رسول الله' may head a Sahabi chain (precedent 1164/3744) without
    # being a box member; the narrator's own name is the chain's middle.
    assert chain_names <= box | {e["name"], "رسول الله"}, (
        e["n"], chain_names - box - {e["name"], "رسول الله"})

# no duplicate names inside the batch
names = [e["name"] for e in trimmed]
assert len(names) == len(set(names)), names

json.dump(trimmed, open(f"{ROOT}/data/batch230.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
json.dump(full, open(f"{ROOT}/data/batch230_full.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
json.dump({"batch": 230, "dropped": trimrec},
          open(f"{ROOT}/data/batch230_trim_dropped.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
shutil.copyfile(f"{ROOT}/data/batch230_full.json",
                f"{ROOT}/data/full_lists_archive/batch230_full.json")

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
print("WROTE data/batch230.json data/batch230_full.json "
      "data/batch230_trim_dropped.json data/full_lists_archive/batch230_full.json")
