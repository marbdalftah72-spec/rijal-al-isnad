#!/usr/bin/env python3
"""Merge batch 234 parts A-D into data/batch234.json / batch234_full.json /
batch234_trim_dropped.json, applying the coordinator's corrections (if any,
verified from direct headers / direct page reads) to both the trimmed and
full copies. Also archives the merged full lists.
"""
import json, shutil

ROOT = "/home/hatch/workspace/rijal_isnad"

def load(fn):
    return json.load(open(f"{ROOT}/data/{fn}", encoding="utf-8"))

# ---- coordinator corrections (verified from direct pages) ----
# (none yet — filled in only if verification finds an error)
def fix_alerts(e):
    pass

def fix_chain(e):
    pass

trimmed, full, trimrec = [], [], {}
for p in ("A", "B", "C", "D"):
    tp = load(f"batch234_part{p}.json")
    fp = load(f"batch234_part{p}_full.json")
    tr = load(f"batch234_part{p}_trim.json")
    assert len(tp) == 4 and len(fp) == 4 and len(tr) == 4, p
    if p == "D":
        # 3823 replacement: entry 2735 (Shabath ibn Rib'i) is covered <- 554,
        # so 3823 is reserve entry 2740 (Shabib ibn Shayba), written separately.
        fx = load("batch234_partD_fix3823.json")
        fxf = load("batch234_partD_fix3823_full.json")
        fxt = load("batch234_partD_fix3823_trim.json")
        assert [e["n"] for e in fx] == [3823] and [e["n"] for e in fxf] == [3823]
        assert [e["n"] for e in fxt] == [3823]
        tp = [e for e in tp if e["n"] != 3823] + fx
        fp = [e for e in fp if e["n"] != 3823] + fxf
        tr = [e for e in tr if e["n"] != 3823] + fxt
        tp.sort(key=lambda e: e["n"]); fp.sort(key=lambda e: e["n"])
        tr.sort(key=lambda e: e["n"])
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
assert [e["n"] for e in trimmed] == list(range(3810, 3826)), [e["n"] for e in trimmed]
assert [e["n"] for e in full] == list(range(3810, 3826))
assert set(trimrec) == {str(n) for n in range(3810, 3826)}, sorted(trimrec)

# template keys must match batch232 exactly
b231 = load("batch233.json")
assert set(trimmed[0].keys()) == set(b231[0].keys()), (
    set(trimmed[0].keys()) ^ set(b231[0].keys()))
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

json.dump(trimmed, open(f"{ROOT}/data/batch234.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
json.dump(full, open(f"{ROOT}/data/batch234_full.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
json.dump({"batch": 234, "dropped": trimrec},
          open(f"{ROOT}/data/batch234_trim_dropped.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
shutil.copyfile(f"{ROOT}/data/batch234_full.json",
                f"{ROOT}/data/full_lists_archive/batch234_full.json")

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
print("WROTE data/batch234.json data/batch234_full.json "
      "data/batch234_trim_dropped.json data/full_lists_archive/batch234_full.json")
