#!/usr/bin/env python3
"""Merge batch175 parts A+B into batch175.json + full archive + trim dropped.
Coordinator corrections applied here (not in part files):
- Part B temp numbers 2865-2872 renumbered to 2864-2871 (Part A took 2856-2863).
- Part A numbering alerts for 2862/2863 wrongly said offset +92; verified by
  direct open of islamweb 1571 (unnumbered tarjama: Hammad ibn Abi Humayd
  al-Madani) that the offset is +93 from TK 1479 onward. Corrected to +93.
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

A = load(f"{BASE}/data/batch175_partA.json")
B = load(f"{BASE}/data/batch175_partB.json")
FA = load(f"{BASE}/data/full_lists_archive/batch175_partA_full.json")
FB = load(f"{BASE}/data/full_lists_archive/batch175_partB_full.json")
TA = load(f"{BASE}/data/batch175_partA_trim_dropped.json")
TB = load(f"{BASE}/data/batch175_partB_trim_dropped.json")

assert len(A) == 8 and len(B) == 8
assert [r["n"] for r in A] == list(range(2856, 2864))
assert [r["n"] for r in B] == list(range(2865, 2873))

# Renumber part B: 2865-2872 -> 2864-2871
for r in B + FB:
    r["n"] -= 1

# Fix offset notes for 2862 (TK 1479 -> 1572) and 2863 (TK 1480 -> 1573)
FIX_OLD = "والإزاحة في هذا الموضع إسلام ويب تساوي الترجمة زائد 92"
FIX_NEW = ("والإزاحة في هذا الموضع إسلام ويب تساوي الترجمة زائد 93 لأن صفحة 1571 "
           "ترجمة غير مرقمة لحماد بن أبي حميد المدني")
fixed = []
for r in A:
    if r["n"] in (2862, 2863):
        for a in r["alerts"]:
            if "ترقيم" in a["name"]:
                assert FIX_OLD in a["note"], (r["n"], a["note"])
                a["note"] = a["note"].replace(FIX_OLD, FIX_NEW)
                fixed.append(r["n"])
assert fixed == [2862, 2863], fixed
# Same fix inside the full-archive copies
for r in FA:
    if r["n"] in (2862, 2863):
        for a in r["alerts"]:
            if "ترقيم" in a["name"] and FIX_OLD in a["note"]:
                a["note"] = a["note"].replace(FIX_OLD, FIX_NEW)

merged = A + B
assert [r["n"] for r in merged] == list(range(2856, 2872))
dump(merged, f"{BASE}/data/batch175.json")

full = FA + FB
assert [r["n"] for r in full] == list(range(2856, 2872))
dump(full, f"{BASE}/data/full_lists_archive/batch175_full.json")
md5 = hashlib.md5(open(f"{BASE}/data/full_lists_archive/batch175_full.json", "rb").read()).hexdigest()

assert isinstance(TA, dict) and isinstance(TB, dict)
assert isinstance(TA["dropped"], dict) and isinstance(TB["dropped"], dict)
dropped = dict(TA["dropped"])
for k, v in TB["dropped"].items():
    nk = str(int(k) - 1)
    assert nk not in dropped, nk
    dropped[nk] = v
wasta = dict(TA.get("wasta_excluded") or {})
wasta.update(TB.get("wasta_excluded") or {})
trim = {
    "batch": 175,
    "dropped": dropped,
    "wasta_excluded": wasta,
    "note": f"القوائم الكاملة في data/full_lists_archive/batch175_full.json (md5: {md5}).",
}
dump(trim, f"{BASE}/data/batch175_trim_dropped.json")

n_drop = sum(len(v.get("shuyukh", [])) + len(v.get("talamid", [])) for v in dropped.values())
print("merged:", len(merged), "numbers:", merged[0]["n"], "-", merged[-1]["n"])
print("full md5:", md5)
print("dropped total:", n_drop, "keys:", sorted(dropped.keys(), key=int))
print("wasta_excluded:", wasta)
