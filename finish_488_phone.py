import os, subprocess, hashlib, re, json, sys
GF=os.path.expanduser('~/workspace/goals/goal/files')
for f in os.listdir(GF):
    if f.startswith('.quota_test'):
        os.remove(os.path.join(GF,f)); print('removed stale',f,flush=True)
deleted=[]
def quota():
    while True:
        tf=os.path.join(GF,'.quota_test_488_phone2')
        r=subprocess.run(['dd','if=/dev/urandom',f'of={tf}','bs=1048576','count=6144','status=none'])
        size=os.path.getsize(tf) if os.path.exists(tf) else 0
        print('quota rc',r.returncode,'size',size,flush=True)
        if os.path.exists(tf): os.remove(tf)
        if r.returncode==0 and size==6442450944: return
        pairs={}
        for f in os.listdir(GF):
            m=re.match(r'rijal_isnad_(cumulative|phone)_(\d+)\.pdf$',f)
            if m: pairs.setdefault(int(m.group(2)),[]).append(f)
        cands=sorted(k for k in pairs if k<7877 and k!=7669)
        assert cands,'no deletable pair'
        v=cands[0]
        for f in sorted(pairs[v]):
            p=os.path.join(GF,f); sz=os.path.getsize(p); assert sz>0
            os.remove(p); deleted.append({'file':f,'bytes':sz}); print('DELETED',f,sz,flush=True)
quota()
assert os.path.exists('/var/tmp/new32_phone_7893.pdf')
r=subprocess.run([sys.executable,'merge_488_pdfunite.py','phone'],cwd=os.path.expanduser('~/workspace/rijal_isnad'))
print('merge rc',r.returncode,flush=True); assert r.returncode==0
def md5(p):
    h=hashlib.md5()
    with open(p,'rb') as fh:
        for c in iter(lambda:fh.read(1<<20),b''): h.update(c)
    return h.hexdigest()
def pages(p):
    i=subprocess.run(['pdfinfo',p],capture_output=True,text=True)
    return int(re.search(r'^Pages:\s+(\d+)',i.stdout,re.M).group(1))
cum=os.path.join(GF,'rijal_isnad_cumulative_7893.pdf'); ph=os.path.join(GF,'rijal_isnad_phone_7893.pdf')
summary={'batch':488,'first':7878,'last':7893,'base_last':7877,'base_pages':15572,'total_pages':15604,'deleted':deleted,
 'cum':{'bytes':os.path.getsize(cum),'md5':md5(cum),'pages':pages(cum)},
 'phone':{'bytes':os.path.getsize(ph),'md5':md5(ph),'pages':pages(ph)}}
assert summary['cum']['pages']==15604 and summary['phone']['pages']==15604
os.makedirs('/tmp/samples488',exist_ok=True)
for tag,pg in (('p',15573),('m',15589),('l',15604)):
    subprocess.run(['pdftoppm','-png','-r','80','-f',str(pg),'-l',str(pg),cum,f'/tmp/samples488/{tag}'],check=True)
summary['samples']={'dir':'/tmp/samples488','pages':[15573,15589,15604],'narrators':[7878,7886,7893]}
summary['goal_files']=sorted(f for f in os.listdir(GF) if f.endswith('.pdf'))
json.dump(summary,open('/tmp/merge_summary_488.json','w'),indent=1)
print('SUMMARY',json.dumps(summary),flush=True)
print('FINISH_488 OK',flush=True)
