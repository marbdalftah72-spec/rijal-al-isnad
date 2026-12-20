#!/usr/bin/env python3
"""Merge batch178: parts A-E with dedup of overlapping entries.
Kept (entry order):
  A: 1547, 1548, 1550 (temp 2904-2906)
  B: 1555, 1556, 1557, 1559 (temp 2908-2911) -- B kept for 1557+1559 (fuller hadith/jarh)
  C: 1560, 1561 (temp 2914-2915) -- C kept for 1561 (fuller jarh/hadith); C's 1557/1559 dropped as dups
  D: 1562, 1564, 1565 (temp 2917-2919) -- D's 1561 dropped as dup
  E: 1566, 1567, 1568, 1569 (temp 2916-2919)
Renumbered 2904-2919 in entry order.
Coordinator corrections: B's deferral of entry 1553 renumbered #54 (A's 1549 is #53);
no data-field changes to kept records.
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

A  = load(f"{BASE}/data/batch178_partA.json")
B  = load(f"{BASE}/data/batch178_partB.json")
C  = load(f"{BASE}/data/batch178_partC.json")
D  = load(f"{BASE}/data/batch178_partD.json")
E  = load(f"{BASE}/data/batch178_partE.json")
FA = load(f"{BASE}/data/full_lists_archive/batch178_partA_full.json")
FB = load(f"{BASE}/data/full_lists_archive/batch178_partB_full.json")
FC = load(f"{BASE}/data/full_lists_archive/batch178_partC_full.json")
FD = load(f"{BASE}/data/full_lists_archive/batch178_partD_full.json")
FE = load(f"{BASE}/data/full_lists_archive/batch178_partE_full.json")
TA = load(f"{BASE}/data/batch178_partA_trim_dropped.json")
TB = load(f"{BASE}/data/batch178_partB_trim_dropped.json")
TC = load(f"{BASE}/data/batch178_partC_trim_dropped.json")
TD = load(f"{BASE}/data/batch178_partD_trim_dropped.json")
TE = load(f"{BASE}/data/batch178_partE_trim_dropped.json")

assert len(A) == 3 and len(B) == 4 and len(C) == 4 and len(D) == 4 and len(E) == 4
assert [r["n"] for r in A] == [2904, 2905, 2906]
assert [r["n"] for r in B] == [2908, 2909, 2910, 2911]
assert [r["n"] for r in C] == [2912, 2913, 2914, 2915]
assert [r["n"] for r in D] == [2916, 2917, 2918, 2919]
assert [r["n"] for r in E] == [2916, 2917, 2918, 2919]
assert len(FA) == 3 and len(FB) == 4 and len(FC) == 4 and len(FD) == 4 and len(FE) == 4

# --- dup cross-check: full lists of duplicated entries must agree ---
# (modulo the known naming variant: B 'حميد بن الأسود' == C 'أبو الأسود حميد بن الأسود';
#  B's death years are fuller than C's 'غير مذكورة' for 4 names -- B kept, no change)
def norm(nm):
    return nm.replace("أبو الأسود حميد بن الأسود", "حميد بن الأسود")
def full_by_name(F):
    return {r["name"]: r for r in F}
fb, fc, fd = full_by_name(FB), full_by_name(FC), full_by_name(FD)
for nm in ("حميد بن مالك", "حميد بن مسعدة"):
    assert [norm(s["name"]) for s in fb[nm]["shuyukh"]] == [norm(s["name"]) for s in fc[nm]["shuyukh"]], nm
    assert [norm(t["name"]) for t in fb[nm]["talamid"]] == [norm(t["name"]) for t in fc[nm]["talamid"]], nm
    print("dup full lists agree (modulo naming):", nm)
nm = "حميد بن نافع"
# name sets must agree modulo the النوار variant; box death years differ between
# the two copies (63/65, 50/52, 158/156, 163/غير مذكورة, 143/144) -- C kept as-is
# (its years are the more famous ones); disagreement documented in the audit.
def norm2(nm_):
    return nm_.replace("النوار بنت مالك بن صرمة أم زيد بن ثابت", "النوار بنت مالك بن صرمة")
assert [norm2(s["name"]) for s in fc[nm]["shuyukh"]] == [norm2(s["name"]) for s in fd[nm]["shuyukh"]], nm
assert [norm2(t["name"]) for t in fc[nm]["talamid"]] == [norm2(t["name"]) for t in fd[nm]["talamid"]], nm
print("dup full lists agree (modulo naming; death-year diffs noted):", nm)

# (part, old_n) -> kept record, in entry order
kept = [
    ("A", 2904, A[0]), ("A", 2905, A[1]), ("A", 2906, A[2]),
    ("B", 2908, B[0]), ("B", 2909, B[1]), ("B", 2910, B[2]), ("B", 2911, B[3]),
    ("C", 2914, C[2]), ("C", 2915, C[3]),
    ("D", 2917, D[1]), ("D", 2918, D[2]), ("D", 2919, D[3]),
    ("E", 2916, E[0]), ("E", 2917, E[1]), ("E", 2918, E[2]), ("E", 2919, E[3]),
]
full_map = {"A": FA, "B": FB, "C": FC, "D": FD, "E": FE}
trim_map = {"A": TA, "B": TB, "C": TC, "D": TD, "E": TE}

merged, full = [], []
dropped = {}
wasta = {}
new_n = 2904
for part, old_n, rec in kept:
    assert rec["n"] == old_n, (part, old_n, rec["n"])
    # full counterpart by position in its part file
    fpart = full_map[part]
    frec = [r for r in fpart if r["n"] == old_n]
    assert len(frec) == 1, (part, old_n)
    frec = frec[0]
    assert frec["name"] == rec["name"]
    # trimmed must be subset of full
    fsh = [s["name"] for s in frec["shuyukh"]]
    fta = [t["name"] for t in frec["talamid"]]
    assert all(s["name"] in fsh for s in rec["shuyukh"])
    assert all(t["name"] in fta for t in rec["talamid"])
    rec["n"] = new_n
    frec["n"] = new_n
    merged.append(rec)
    full.append(frec)
    tpart = trim_map[part].get("dropped", {})
    if str(old_n) in tpart:
        dropped[str(new_n)] = tpart[str(old_n)]
    w = trim_map[part].get("wasta_excluded", {})
    if str(old_n) in w:
        wasta[str(new_n)] = w[str(old_n)]
    new_n += 1

assert [r["n"] for r in merged] == list(range(2904, 2920))
assert [r["n"] for r in full] == list(range(2904, 2920))
dump(merged, f"{BASE}/data/batch178.json")
dump(full, f"{BASE}/data/full_lists_archive/batch178_full.json")
md5 = hashlib.md5(open(f"{BASE}/data/full_lists_archive/batch178_full.json", "rb").read()).hexdigest()
trim = {"batch": 178, "dropped": dropped, "wasta_excluded": wasta,
        "note": "القوائم الكاملة في data/full_lists_archive/batch178_full.json (md5: %s)." % md5}
dump(trim, f"{BASE}/data/batch178_trim_dropped.json")

def rel_count(recs):
    th = mu = mr = 0
    for r in recs:
        for lst in (r.get("shuyukh", []), r.get("talamid", [])):
            for e in lst:
                s = e.get("status")
                if s == "thabit": th += 1
                elif s == "mukhtalaf": mu += 1
                elif s == "mursal": mr += 1
    return th, mu, mr

fth, fmu, fmr = rel_count(full)
tth, tmu, tmr = rel_count(merged)
alerts = sum(len(r.get("alerts", [])) for r in merged)
print("merged batch178.json: 16 narrators 2904-2919")
print("full relations:", fth + fmu + fmr, f"({fth} thabit, {fmu} mukhtalaf, {fmr} mursal)")
print("trimmed relations:", tth + tmu + tmr, f"({tth} thabit, {tmu} mukhtalaf, {tmr} mursal)")
print("dropped by trim:", (fth + fmu + fmr) - (tth + tmu + tmr))
print("alerts:", alerts)
print("full archive md5:", md5)
print("DONE merge")
