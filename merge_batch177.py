#!/usr/bin/env python3
"""Merge batch177: reserve partD of batch176 (entries 1530-1535, temp numbers
2890-2895) renumbered 2888-2893 + new parts A (2894-2898) + B (2899-2903)
into batch177.json + full archive + trim dropped.
Precedent: batch 171 part F -> batch 172 (reserve renumbering).
Coordinator corrections applied here (not in part files): none yet.
"""
import json, hashlib

BASE = "/home/hatch/workspace/rijal_isnad"

def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)

def dump(obj, p):
    with open(p, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")

# --- reserve: batch176 partD, temp 2890-2895 -> 2888-2893 ---
D = load(f"{BASE}/data/batch176_partD.json")
FD = load(f"{BASE}/data/full_lists_archive/batch176_partD_full.json")
TD = load(f"{BASE}/data/batch176_partD_trim_dropped.json")
assert [r["n"] for r in D] == list(range(2890, 2896)), [r["n"] for r in D]
assert [r["n"] for r in FD] == list(range(2890, 2896))
RENUM = {2890: 2888, 2891: 2889, 2892: 2890, 2893: 2891, 2894: 2892, 2895: 2893}
for r in D:
    r["n"] = RENUM[r["n"]]
for r in FD:
    r["n"] = RENUM[r["n"]]
assert [r["n"] for r in D] == list(range(2888, 2894))
assert [r["n"] for r in FD] == list(range(2888, 2894))
# trim dropped: renumber string keys, batch 176 -> 177
dropped_D = {}
for k, v in TD.get("dropped", {}).items():
    dropped_D[str(RENUM[int(k)])] = v
wasta_D = TD.get("wasta_excluded", {})

A = load(f"{BASE}/data/batch177_partA.json")
B = load(f"{BASE}/data/batch177_partB.json")
FA = load(f"{BASE}/data/full_lists_archive/batch177_partA_full.json")
FB = load(f"{BASE}/data/full_lists_archive/batch177_partB_full.json")
TA = load(f"{BASE}/data/batch177_partA_trim_dropped.json")
TB = load(f"{BASE}/data/batch177_partB_trim_dropped.json")

assert len(A) == 5 and len(B) == 5
assert [r["n"] for r in A] == list(range(2894, 2899))
assert [r["n"] for r in B] == list(range(2899, 2904))
assert [r["n"] for r in FA] == list(range(2894, 2899))
assert [r["n"] for r in FB] == list(range(2899, 2904))

merged = D + A + B
assert [r["n"] for r in merged] == list(range(2888, 2904))
dump(merged, f"{BASE}/data/batch177.json")

full = FD + FA + FB
assert [r["n"] for r in full] == list(range(2888, 2904))
dump(full, f"{BASE}/data/full_lists_archive/batch177_full.json")
md5 = hashlib.md5(open(f"{BASE}/data/full_lists_archive/batch177_full.json", "rb").read()).hexdigest()

dropped = {}
dropped.update(dropped_D)
for T in (TA, TB):
    dropped.update(T.get("dropped", {}))
wasta = {}
wasta.update(wasta_D)
for T in (TA, TB):
    wasta.update(T.get("wasta_excluded", {}))
trim = {"batch": 177, "dropped": dropped, "wasta_excluded": wasta,
        "note": "القوائم الكاملة في data/full_lists_archive/batch177_full.json (md5: %s)." % md5}
dump(trim, f"{BASE}/data/batch177_trim_dropped.json")

# --- counts ---
def rel_count(recs):
    th = mu = mu_r = 0
    for r in recs:
        for lst in (r.get("shuyukh", []), r.get("talamid", [])):
            for e in lst:
                s = e.get("status")
                if s == "thabit": th += 1
                elif s == "mukhtalaf": mu += 1
                elif s == "mursal": mu_r += 1
    return th, mu, mu_r

fth, fmu, fmr = rel_count(full)
tth, tmu, tmr = rel_count(merged)
alerts = sum(len(r.get("alerts", [])) for r in merged)
print("merged batch177.json: 16 narrators 2888-2903")
print("full relations:", fth + fmu + fmr, f"({fth} thabit, {fmu} mukhtalaf, {fmr} mursal)")
print("trimmed relations:", tth + tmu + tmr, f"({tth} thabit, {tmu} mukhtalaf, {tmr} mursal)")
print("dropped by trim:", (fth + fmu + fmr) - (tth + tmu + tmr))
print("alerts:", alerts)
print("full archive md5:", md5)
print("DONE merge")
