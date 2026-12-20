import json, glob, re

def norm(s):
    s = s.replace('إ','ا').replace('أ','ا').replace('آ','ا').replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي')
    s = re.sub(r'[\u064B-\u0652]','',s)
    return re.sub(r'\s+',' ',s).strip()

recs={}
for f in sorted(glob.glob('data/batch*.json')):
    try: d=json.load(open(f))
    except Exception: continue
    if not isinstance(d,list): continue
    for r in d:
        if isinstance(r,dict) and r.get('n') and r['n'] not in recs:
            recs[r['n']] = r

for n in (1033, 714, 1420):
    r = recs[n]
    print(n, '|', r.get('name'), '|', r.get('full'), '| rank:', r.get('rank'), '| death:', r.get('death'), '| kunya:', r.get('kunya'))
print('=== full-field checks ===')
checks = {
6010:['محمد ابن عبد الله ابن حسن','محمد بن عبد الله بن حسن'],
6006:['محمد ابن عبد الله ابن جحش','محمد بن عبد الله بن جحش'],
5998:['محمد ابن العباس ابن عثمان','محمد بن العباس بن عثمان'],
5983:['محمد ابن طلحة ابن يزيد ابن ركانة','محمد بن طلحة بن يزيد'],
5994:['محمد ابن عباد ابن عبد الله ابن الزبير','محمد بن عباد بن عبد الله'],
5990:['محمد ابن ابي عائشة','محمد بن ابي عائشة'],
6000:['محمد ابن عبد الله ابن اسيد','محمد بن عبد الله بن اسيد'],
6008:['محمد ابن عبد الله ابن الحارث ابن نوفل','محمد بن عبد الله بن الحارث'],
}
for entry, phs in checks.items():
    found=[]
    for n,r in recs.items():
        hay = norm(r.get('name','')) + ' || ' + norm(r.get('full',''))
        if any(norm(p) in hay for p in phs):
            found.append((n, r.get('name')))
    print(entry, '=>', found)
