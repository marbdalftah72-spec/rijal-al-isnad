#!/usr/bin/env python3
"""Merge batch179 parts A-F into batch179.json + full archive + trim dropped.
Entry order: A(1570,1571,1573) B(1574,1575,1577) C(1578-1581) D(1583-1585)
E(1586,1587) F(1588). Covered: 1572<-409, 1576<-648, 1582<-920. No deferrals.
Temp n -> final n: A unchanged 2920-2922; B 2924-2926 -> 2923-2925;
C 2927-2930 -> 2926-2929; D 2931-2933 -> 2930-2932; E 2934-2935 -> 2933-2934;
F 2936 -> 2935.
"""
import json, hashlib, re

BASE = "/home/hatch/workspace/rijal_isnad"

def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)

def dump(obj, p):
    with open(p, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")

PARTS = ["A", "B", "C", "D", "E", "F"]
RENUM = {}
RENUM.update({2920: 2920, 2921: 2921, 2922: 2922})          # A
RENUM.update({2924: 2923, 2925: 2924, 2926: 2925})          # B
RENUM.update({2927: 2926, 2928: 2927, 2929: 2928, 2930: 2929})  # C
RENUM.update({2931: 2930, 2932: 2931, 2933: 2932})          # D
RENUM.update({2934: 2933, 2935: 2934})                      # E
RENUM.update({2936: 2935})                                  # F

merged, full_merged = [], []
dropped_all, wasta_all = {}, {}
for p in PARTS:
    part = load(f"{BASE}/data/batch179_part{p}.json")
    full = load(f"{BASE}/data/full_lists_archive/batch179_part{p}_full.json")
    td = load(f"{BASE}/data/batch179_part{p}_trim_dropped.json")
    assert len(part) == len(full), (p, len(part), len(full))
    assert [r["n"] for r in part] == [r["n"] for r in full], p
    for r in part:
        assert r["n"] in RENUM, (p, r["n"])
        r["n"] = RENUM[r["n"]]
    for r in full:
        r["n"] = RENUM[r["n"]]
    merged.extend(part)
    full_merged.extend(full)
    for k, v in td.get("dropped", {}).items():
        dropped_all[str(RENUM[int(k)])] = v
    for k, v in td.get("wasta_excluded", {}).items():
        wasta_all[str(RENUM[int(k)])] = v

merged.sort(key=lambda r: r["n"])
full_merged.sort(key=lambda r: r["n"])
assert [r["n"] for r in merged] == list(range(2920, 2936)), [r["n"] for r in merged]
assert [r["n"] for r in full_merged] == list(range(2920, 2936))

# --- consistency: dropped == full minus kept, all dropped thabit, no chain member dropped ---
VISIBLE = ("name", "full", "jarh", "hadith", "rank", "tabaqa", "city",
           "birth", "death", "age", "kunya", "chain_title")
BAD = re.compile(r"[A-Za-z\(\)\:\/\+\u2014\ufdfa]")
issues = []
tot_full = tot_trim = 0
n_mukht = n_murs = 0
for r, rf in zip(merged, full_merged):
    assert r["name"] == rf["name"]
    tot_full += len(rf["shuyukh"]) + len(rf["talamid"])
    tot_trim += len(r["shuyukh"]) + len(r["talamid"])
    assert len(r["shuyukh"]) <= 6 and len(r["talamid"]) <= 6, r["n"]
    assert r["chain"][r["hi"]] == r["name"], r["n"]
    assert r["gauge"] == 0
    for f in VISIBLE:
        v = r.get(f)
        if isinstance(v, str) and BAD.search(v):
            issues.append(f"n={r['n']} field {f}: bad char in {v[:60]!r}")
    for rel in r["shuyukh"] + r["talamid"]:
        if rel["status"] == "mukhtalaf":
            n_mukht += 1
        elif rel["status"] == "mursal":
            n_murs += 1
    # dropped consistency
    d = dropped_all.get(str(r["n"]), {"shuyukh": [], "talamid": []})
    kept_s = {x["name"] for x in r["shuyukh"]}
    kept_t = {x["name"] for x in r["talamid"]}
    full_s = {x["name"]: x for x in rf["shuyukh"]}
    full_t = {x["name"]: x for x in rf["talamid"]}
    assert set(d["shuyukh"]) == set(full_s) - kept_s, (r["n"], "shuyukh dropped mismatch")
    assert set(d["talamid"]) == set(full_t) - kept_t, (r["n"], "talamid dropped mismatch")
    for nm in d["shuyukh"]:
        assert full_s[nm]["status"] == "thabit", (r["n"], "dropped non-thabit shaykh", nm)
    for nm in d["talamid"]:
        assert full_t[nm]["status"] == "thabit", (r["n"], "dropped non-thabit talmid", nm)
    chain_members = set(r["chain"])
    for nm in list(d["shuyukh"]) + list(d["talamid"]):
        assert nm not in chain_members, (r["n"], "chain member dropped", nm)
    for a in r["alerts"]:
        for f in ("name", "note"):
            if BAD.search(a[f]):
                issues.append(f"n={r['n']} alert {f}: bad char in {a[f][:60]!r}")
    for rel in r["shuyukh"] + r["talamid"]:
        if BAD.search(rel["name"]) or BAD.search(rel["death"]):
            issues.append(f"n={r['n']} box: bad char in {rel}")

print("merged:", len(merged), "narrators", [r["n"] for r in merged])
print("names:", [r["name"] for r in merged])
print("full relations:", tot_full, "| trimmed:", tot_trim,
      "| dropped:", tot_full - tot_trim)
print("trimmed mukhtalaf:", n_mukht, "| mursal:", n_murs)
print("alerts:", sum(len(r["alerts"]) for r in merged))
print("deaths known:", sum(1 for r in merged if r["death"] != "غير مذكورة"),
      "| jarh غير مذكور:", sum(1 for r in merged if r["jarh"] == "غير مذكور"))
print("ISSUES:", issues if issues else "none")

dump(merged, f"{BASE}/data/batch179.json")
dump(full_merged, f"{BASE}/data/full_lists_archive/batch179_full.json")
full_md5 = hashlib.md5(open(f"{BASE}/data/full_lists_archive/batch179_full.json", "rb").read()).hexdigest()
td_out = {"batch": 179, "dropped": dropped_all,
          "note": f"القوائم الكاملة في data/full_lists_archive/batch179_full.json (md5: {full_md5}).",
          "wasta_excluded": wasta_all}
dump(td_out, f"{BASE}/data/batch179_trim_dropped.json")
print("full archive md5:", full_md5)
print("WROTE data/batch179.json, data/full_lists_archive/batch179_full.json, data/batch179_trim_dropped.json")
