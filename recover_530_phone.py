import os, subprocess, sys, hashlib, re, json
GF=os.path.expanduser('~/workspace/goals/goal/files')
# quota test 6,442,450,944 random, no pipe
tf=os.path.join(GF,'.quota_test_530_phone_recover')
r=subprocess.run(['dd','if=/dev/urandom',f'of={tf}','bs=1048576','count=6144','status=none'])
size=os.path.getsize(tf) if os.path.exists(tf) else 0
if os.path.exists(tf): os.remove(tf)
print(f'quota test phone recover: rc={r.returncode} size={size}',flush=True)
assert r.returncode==0 and size==6442450944,'quota failed'
r=subprocess.run([sys.executable,'merge_530_pdfunite.py','phone'],cwd=os.getcwd())
print('merge phone rc=',r.returncode,flush=True); assert r.returncode==0
for which in ('cumulative','phone'):
    p=os.path.join(GF,f'rijal_isnad_{which}_8565.pdf')
    info=subprocess.run(['pdfinfo',p],capture_output=True,text=True)
    pg=int(re.search(r'^Pages:\s+(\d+)',info.stdout,re.M).group(1))
    h=hashlib.md5()
    with open(p,'rb') as fh:
        for c in iter(lambda:fh.read(1<<20),b''): h.update(c)
    print(which,os.path.getsize(p),h.hexdigest(),pg,flush=True)
    assert pg==16948
# samples: first map 16917, 8th narrator (8557) map 16933, last details 16948
os.makedirs('/tmp/samples530',exist_ok=True)
for tag,pg in (('p',16917),('m',16933),('l',16948)):
    subprocess.run(['pdftoppm','-png','-r','80','-f',str(pg),'-l',str(pg),
      os.path.join(GF,'rijal_isnad_cumulative_8565.pdf'),f'/tmp/samples530/{tag}'],check=True)
print('RECOVER_530_PHONE OK',flush=True)
