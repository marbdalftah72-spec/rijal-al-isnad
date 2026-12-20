import json, glob, re, sys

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

names = sys.argv[1:]
for nm in names:
    q = norm(nm)
    hits = [(n, r.get('name'), r.get('death')) for n,r in recs.items() if norm(r.get('name',''))==q]
    if not hits:
        hits = [(n, r.get('name'), r.get('death')) for n,r in recs.items() if q in norm(r.get('name','')) or norm(r.get('name','')) in q]
    print(nm, '=>', hits[:3])
