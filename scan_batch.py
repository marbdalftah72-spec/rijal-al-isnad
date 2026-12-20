import json, re, sys
bn = sys.argv[1] if len(sys.argv)>1 else '258'
d = json.load(open(f'data/batch{bn}.json'))
if isinstance(d, dict):
    d = list(d.values())
vis = ['name','full','kunya','tabaqa','birth','death','age','city','rank','hadith','jarh','chain_title']
bad = {'latin':0,'plus':0,'emdash':0,'fffd':0,'colon':0,'paren':0,'dot':0,'equals':0}
def norm(s):
    s = (s or '').replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ى','ي').replace('ة','ه')
    s = re.sub(r'\s+',' ',s).strip()
    return s
for e in d:
    for f in vis:
        v = e.get(f,'') or ''
        if re.search(r'[A-Za-z]',v): bad['latin']+=1; print('LATIN',e['n'],f,repr(v[:80]))
        if '+' in v: bad['plus']+=1; print('PLUS',e['n'],f,repr(v[:80]))
        if '\u2014' in v: bad['emdash']+=1; print('EMDASH',e['n'],f,repr(v[:80]))
        if '\ufffd' in v: bad['fffd']+=1; print('FFFD',e['n'],f,repr(v[:80]))
        if ':' in v: bad['colon']+=1; print('COLON',e['n'],f,repr(v[:80]))
        if '(' in v or ')' in v: bad['paren']+=1; print('PAREN',e['n'],f,repr(v[:80]))
        if re.search(r'[A-Za-z0-9]\.[A-Za-z0-9]',v): bad['dot']+=1; print('DOT',e['n'],f,repr(v[:80]))
        if '=' in v: bad['equals']+=1; print('EQUALS',e['n'],f,repr(v[:80]))
print(f'--- batch {bn} visible-field scan:', bad)
# brackets (tofu lesson): report only, allowed in full
for e in d:
    for f in vis:
        v = e.get(f,'') or ''
        if '[' in v or ']' in v:
            print('BRACKET',e['n'],f,repr(v[:100]))
# hi/gauge
badhi=[]
for e in d:
    if e.get('gauge',0)!=0: badhi.append((e['n'],'gauge',e.get('gauge')))
    ch=e.get('chain') or []
    hi=e.get('hi')
    if not isinstance(hi,int) or hi<0 or hi>=len(ch): badhi.append((e['n'],'hi',hi))
    elif norm(ch[hi])!=norm(e.get('name','')): badhi.append((e['n'],'hi-name',ch[hi]))
print(f'--- batch {bn} hi/gauge bad:',badhi,' sequential:', [e['n'] for e in d]==list(range(d[0]['n'],d[0]['n']+16)))
# prophet in box
for e in d:
    for kind in ('shuyukh','talamid'):
        for x in e.get(kind,[]) or []:
            nm=norm(x.get('name','') or '')
            if nm in ('النبي محمد','رسول الله','النبي') or nm.startswith('النبي ') or 'محمد رسول' in nm:
                print('PROPHET-IN-BOX',e['n'],kind,x.get('name'))
# non-thabit in box (must be kept)
for e in d:
    for kind in ('shuyukh','talamid'):
        for x in e.get(kind,[]) or []:
            if (x.get('status') or 'thabit')!='thabit':
                print('NONTHABIT-BOX',e['n'],kind,x.get('name'),x.get('status'))
# trim vs archive
full=json.load(open(f'data/full_lists_archive/batch{bn}_full.json'))
if isinstance(full,dict): full=list(full.values())
fulln={e['n']:e for e in full}
tot_full=tot_box=tot_drop=0; ntd=[]
for e in d:
    fe=fulln[e['n']]
    for kind in ('shuyukh','talamid'):
        fl=fe.get(kind,[]) or []
        bl=e.get(kind,[]) or []
        tot_full+=len(fl); tot_box+=len(bl)
        bnames={norm(x.get('name','') or '') for x in bl}
        for x in fl:
            if norm(x.get('name','') or '') not in bnames:
                tot_drop+=1
                if (x.get('status') or 'thabit')!='thabit': ntd.append((e['n'],kind,x.get('name'),x.get('status')))
print(f'--- batch {bn} trim: full={tot_full} box={tot_box} dropped={tot_drop} nonthabit_dropped={ntd}')
# chain outside box
for e in d:
    boxn={norm(x.get('name','') or '') for kind in ('shuyukh','talamid') for x in (e.get(kind,[]) or [])}
    for c in (e.get('chain') or []):
        cn=norm(c)
        if cn==norm(e.get('name','')): continue
        hit=any(cn==b or cn.startswith(b) or b.startswith(cn) for b in boxn)
        if not hit: print('CHAIN-OUTSIDE-BOX',e['n'],repr(c))
# jarh/hadith full reads
print(f'=== batch {bn} JARH/HADITH ===')
for e in d:
    print(f"--- {e['n']} {e.get('name')} | death={e.get('death')} | rank={e.get('rank')}")
    print('  JARH:', (e.get('jarh') or '')[:380])
    print('  HADITH:', (e.get('hadith') or '')[:380])
