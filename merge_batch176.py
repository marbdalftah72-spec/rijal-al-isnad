#!/usr/bin/env python3
"""Merge batch176 parts A+B+C into batch176.json + full archive + trim dropped.
Part D (entries 1530-1535, temp numbers 2890-2895) is RESERVE for batch 177
and is NOT merged here; it stays as data/batch176_partD.json + its full
archive + trim file, to be renumbered 2888-2893 at the batch-177 merge
(precedent: batch 171 part F -> batch 172).
Coordinator corrections applied here (not in part files): none needed.
Numbering-map note: part C's notes narrative says the offset broke to +97
at TK 1503, but the per-narrator alerts are correct (+97 from TK 1498,
page 1594 unnumbered tarjama of Humran ibn Khalid); no data fix required.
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

A = load(f"{BASE}/data/batch176_partA.json")
B = load(f"{BASE}/data/batch176_partB.json")
C = load(f"{BASE}/data/batch176_partC.json")
FA = load(f"{BASE}/data/full_lists_archive/batch176_partA_full.json")
FB = load(f"{BASE}/data/full_lists_archive/batch176_partB_full.json")
FC = load(f"{BASE}/data/full_lists_archive/batch176_partC_full.json")
TA = load(f"{BASE}/data/batch176_partA_trim_dropped.json")
TB = load(f"{BASE}/data/batch176_partB_trim_dropped.json")
TC = load(f"{BASE}/data/batch176_partC_trim_dropped.json")

assert len(A) == 6 and len(B) == 6 and len(C) == 4
assert [r["n"] for r in A] == list(range(2872, 2878))
assert [r["n"] for r in B] == list(range(2878, 2884))
assert [r["n"] for r in C] == list(range(2884, 2888))
assert [r["n"] for r in FA] == list(range(2872, 2878))
assert [r["n"] for r in FB] == list(range(2878, 2884))
assert [r["n"] for r in FC] == list(range(2884, 2888))

merged = A + B + C
assert [r["n"] for r in merged] == list(range(2872, 2888))
dump(merged, f"{BASE}/data/batch176.json")

full = FA + FB + FC
assert [r["n"] for r in full] == list(range(2872, 2888))
dump(full, f"{BASE}/data/full_lists_archive/batch176_full.json")
md5 = hashlib.md5(open(f"{BASE}/data/full_lists_archive/batch176_full.json", "rb").read()).hexdigest()

dropped = {}
for T in (TA, TB, TC):
    assert isinstance(T, dict) and isinstance(T["dropped"], dict)
    for k, v in T["dropped"].items():
        assert k not in dropped, k
        dropped[k] = v
wasta = {}
for T in (TA, TB, TC):
    wasta.update(T.get("wasta_excluded") or {})
trim = {
    "batch": 176,
    "dropped": dropped,
    "wasta_excluded": wasta,
    "note": f"القوائم الكاملة في data/full_lists_archive/batch176_full.json (md5: {md5}).",
}
dump(trim, f"{BASE}/data/batch176_trim_dropped.json")

# Stats for the audit / PROGRESS
tot_full = sum(len(r["shuyukh"]) + len(r["talamid"]) for r in full)
tot_trim = sum(len(r["shuyukh"]) + len(r["talamid"]) for r in merged)
def count_status(lst, st):
    return sum(1 for r in lst for k in ("shuyukh", "talamid") for x in r[k] if x["status"] == st)
print("merged:", len(merged), "narrators", [r["n"] for r in merged])
print("full relations:", tot_full, "thabit:", count_status(full, "thabit"),
      "mukhtalaf:", count_status(full, "mukhtalaf"), "mursal:", count_status(full, "mursal"))
print("trimmed relations:", tot_trim, "thabit:", count_status(merged, "thabit"),
      "mukhtalaf:", count_status(merged, "mukhtalaf"), "mursal:", count_status(merged, "mursal"))
print("alerts:", sum(len(r["alerts"]) for r in merged))
print("dropped:", sum(len(v.get("shuyukh", [])) + len(v.get("talamid", [])) for v in dropped.values()))
print("full archive md5:", md5)
print("DONE merge_batch176")
