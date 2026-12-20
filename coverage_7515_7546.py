#!/usr/bin/env python3
"""Coverage check for scout range 7515-7546 (wave 8).
For each target name, checks whether a record with that name already exists
in the merged batch files (data/batchNNN.json), comparing normalized
`name` and `full` fields. List membership (shaykh/talmid) does NOT count.
"""
import json, glob, re, os

def norm(s):
    if not s:
        return ""
    s = re.sub(r'[\u064b-\u0652\u0670\u0640]', '', s)
    s = s.replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا')
    s = s.replace('ة', 'ه').replace('ى', 'ي')
    s = re.sub(r'\s+', ' ', s).strip()
    s = s.replace(' بن ', ' ابن ')
    if s.startswith('بن '):
        s = 'ابن ' + s[3:]
    return s

TARGETS = {
 7526: ["يحيى بن حبيب بن عربي الحارثي", "يحيى بن حبيب بن عربي"],
 7527: ["يحيى بن أبي الحجاج الأهتمي", "يحيى بن عبد الله بن الأهتم", "يحيى بن أبي الحجاج"],
 7528: ["يحيى بن حرب"],
 7529: ["يحيى بن حسان بن حيان التنيسي", "يحيى بن حسان بن حيان"],
 7530: ["يحيى بن حسان البكري", "يحيى بن حسان"],
 7531: ["يحيى بن الحسن بن عثمان بن عبد الرحمن بن عوف"],
 7532: ["يحيى بن الحصين الأحمسي", "يحيى بن الحصين"],
 7533: ["يحيى بن حكيم بن صفوان"],
 7534: ["يحيى بن حكيم المقوم", "يحيى بن حكيم المقومي"],
 7535: ["يحيى بن حماد بن أبي زياد الشيباني", "يحيى بن حماد بن أبي زياد"],
 7536: ["يحيى بن حمزة بن واقد الحضرمي", "يحيى بن حمزة بن واقد"],
 7537: ["يحيى بن أبي حية", "يحيى بن أبي حية الكلبي"],
 7538: ["يحيى بن خذام"],
 7539: ["يحيى بن خلف الباهلي", "يحيى بن خلف الجوباري", "يحيى بن خلف"],
 7540: ["يحيى بن خلاد بن رافع", "يحيى بن خلاد"],
 7541: ["يحيى بن درست بن زياد", "يحيى بن درست"],
 7542: ["يحيى بن دينار", "يحيى بن دينار الرماني"],
 7543: ["يحيى بن راشد بن مسلم", "يحيى بن راشد الليثي"],
 7544: ["يحيى بن راشد المازني", "يحيى بن راشد البراء"],
 7545: ["يحيى بن زرارة بن عبد الكريم", "يحيى بن زرارة"],
 7546: ["يحيى بن راشد البصري", "يحيى بن راشد مستملي أبي عاصم"],
}

os.chdir(os.path.expanduser('~/workspace/rijal_isnad'))
files = sorted(glob.glob('data/batch[0-9]*.json'))
records = []
for f in files:
    try:
        d = json.load(open(f))
    except Exception:
        continue
    if not isinstance(d, list):
        continue
    for r in d:
        if isinstance(r, dict) and r.get('name'):
            records.append((f, r))
print(f"loaded {len(records)} records from {len(files)} merged batch files")

for entry, variants in TARGETS.items():
    nv = [norm(v) for v in variants]
    hits = []
    for f, r in records:
        rn = norm(r.get('name', ''))
        rf = norm(r.get('full', ''))
        for v in nv:
            if rn == v or rf.startswith(v + ' ') or rf == v:
                hits.append((f, r.get('n'), r.get('name'), r.get('entry'), v))
                break
    if hits:
        print(f"entry {entry}: COVERED? {len(hits)} hit(s)")
        for h in hits:
            print("   ", h)
    else:
        print(f"entry {entry}: no record-name match (NEW)")
