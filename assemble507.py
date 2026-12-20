#!/usr/bin/env python3
"""assemble507.py - batch 507: entries 8304-8324 = 16 new 8182-8197
+ 3 covered (8311 Abu Qatada al-Ansari <-274, 8317 Abu Kahil al-Ahmasi
<-505, 8319 Abu Kabsha al-Anmari <-367) + 2 deferred
(8314 no. 295, 8322 no. 296); deferrals 291 active/next 295 before,
293 active/next 297 after.
Breaks 456-2738 (2283, unchanged from 506; in-range 1145-1177).
Offsets from live heads (survey507, head by head): TK entry-737 at
8304-8313, -738 at 8315-8321, -739 at 8323-8324;
IW TK+1888 at 7567 to +1921 at 7585.
Parts built on final HISTORY_507/BREAKS_507. In-memory only normalisations:
history hashes/(TK 6947)/parens + survey-498..507 paragraph Latin tags/
en-dashes/internal+final periods, break 525 part wording, break
parens/colon/period/semicolon (tofu); part B repeats in-range breaks
1145-1177 after span; any part history/span wording differing from
canonical is restored and printed (HISTORY-FIX/SPAN).
Expected: jarh/hadith/deaths (6,1,9,12,1,3,1,0,15); relations full/box
(42,45,37,40); alerts 80. Visible exceptions only: literal Taqrib brackets
in full at 8182/8183/8185/8193 and its two colons at 8185.
No render/merge, no PROGRESS edit.
"""
import copy, json, os, re
ROOT=os.path.dirname(os.path.abspath(__file__))
PARTS=["A","B","C","D"]; BATCH=507; FIRST,LAST=8182,8197
for _p in PARTS:
 for _f in ("draft.json","full_lists.json","notes.md"):
  _path=os.path.join(ROOT,"tmp",str(BATCH),_p,_f); assert os.path.exists(_path),_path
print("GATE: four parts complete")
records=[]; full_lists={}; part_of={}
for p in PARTS:
 draft=json.load(open(os.path.join(ROOT,"tmp",str(BATCH),p,"draft.json"),encoding="utf-8"))
 assert len(draft)==4,p
 for r in draft: part_of[r["n"]]=p
 records.extend(draft)
 fl=json.load(open(os.path.join(ROOT,"tmp",str(BATCH),p,"full_lists.json"),encoding="utf-8"))
 for k,v in fl.items():
  assert k not in full_lists
  for kind in ("shuyukh","talamid"):
   assert all(isinstance(x,dict) for x in v[kind]),(p,k,kind)
  full_lists[k]=v
records.sort(key=lambda r:r["n"])
assert [r["n"] for r in records]==list(range(FIRST,LAST+1))
assert set(full_lists)=={str(n) for n in range(FIRST,LAST+1)}
for rec in records:
 note=rec["alerts"][0]["note"]
 for tok in ("291","293","295","296","297","8311","274","8317","505","8319","367","8314","8322"):
  assert tok in note,(rec["n"],tok)
print("covered/deferral/boundary tokens in all 16 notes")
HISTORY_PREV=open(os.path.join(ROOT,"tmp/507/HISTORY_506.txt"),encoding="utf-8").read().strip()
HISTORY_STORED=open(os.path.join(ROOT,"tmp/507/HISTORY_507.txt"),encoding="utf-8").read().strip()
assert HISTORY_STORED.startswith(HISTORY_PREV)
assert HISTORY_STORED.count("#")==2 and "(TK 6947)" in HISTORY_STORED
def _norm_history(h):
 h=(h.replace("المؤجل #270","المؤجل 270").replace("المؤجل #262","المؤجل 262")
    .replace("(TK 6947)","برقم الترجمة 6947")
    .replace("الأجسام IW","الأجسام إسلام ويب").replace("الجسم IW","الجسم إسلام ويب")
    .replace("بنود BREAKS_507","بنود كسور 507").replace("بنود BREAKS_506","بنود كسور 506").replace("بنود BREAKS_505","بنود كسور 505").replace("بنود BREAKS_504","بنود كسور 504").replace("بنود BREAKS_503","بنود كسور 503").replace("بنود BREAKS_502","بنود كسور 502").replace("بنود BREAKS_501","بنود كسور 501").replace("بنود BREAKS_500","بنود كسور 500").replace("بنود BREAKS_499","بنود كسور 499").replace("بنود BREAKS_498","بنود كسور 498").replace("بنود BREAKS_497","بنود كسور 497")
    .replace("على إسلام ويب IW 11501","على إسلام ويب 11501")
    .replace("مرقمة TK 8045","مرقمة برقم الترجمة 8045")
    .replace("عند TK","عند الترجمة").replace("الأجسام IW","الأجسام إسلام ويب").replace("على إسلام ويب IW","على إسلام ويب").replace("مرقمة TK","مرقمة برقم الترجمة")
    .replace("–"," إلى ").replace("(","").replace(")","").replace(".",""))
 h=h.rstrip()
 if h.endswith("."): h=h[:-1]
 return re.sub(r"  +"," ",h)
HISTORY=_norm_history(HISTORY_STORED)
assert "#" not in HISTORY and "TK" not in HISTORY and "IW" not in HISTORY and "BREAKS" not in HISTORY and "(" not in HISTORY and ")" not in HISTORY and "–" not in HISTORY and "." not in HISTORY
print("HISTORY canonical (normalised in memory)")
UNITS = {1: 'واحد', 2: 'اثنان', 3: 'ثلاثة', 4: 'أربعة', 5: 'خمسة',
         6: 'ستة', 7: 'سبعة', 8: 'ثمانية', 9: 'تسعة', 10: 'عشرة'}
TEENS = {11: 'أحد عشر', 12: 'اثنا عشر', 13: 'ثلاثة عشر', 14: 'أربعة عشر',
         15: 'خمسة عشر', 16: 'ستة عشر', 17: 'سبعة عشر', 18: 'ثمانية عشر',
         19: 'تسعة عشر'}
TENS = {20: 'عشرون', 30: 'ثلاثون', 40: 'أربعون', 50: 'خمسون', 60: 'ستون',
        70: 'سبعون', 80: 'ثمانون', 90: 'تسعون'}
TENS_GEN = {20: 'عشرين', 30: 'ثلاثين', 40: 'أربعين', 50: 'خمسين',
            60: 'ستين', 70: 'سبعين', 80: 'ثمانين', 90: 'تسعين'}
UNITS_C = {1: 'واحد', 2: 'اثنين', 3: 'ثلاثة', 4: 'أربعة', 5: 'خمسة',
           6: 'ستة', 7: 'سبعة', 8: 'ثمانية', 9: 'تسعة'}

def arwords(n):
    """Arabic words for 0..1999 (alf branch as in 462-465)."""
    assert 0 <= n <= 1999, n
    if n >= 1000:
        if n == 1000:
            return 'ألف'
        return 'ألف و' + arwords(n - 1000)
    if n == 0:
        return 'صفر'
    if n <= 10:
        return UNITS[n]
    if n <= 19:
        return TEENS[n]
    if n in TENS:
        return TENS[n]
    if n < 100:
        return '%s و%s' % (UNITS_C[n % 10], TENS_GEN[(n // 10) * 10])
    if n == 100:
        return 'مئة'
    if n < 200:
        return 'مئة و' + arwords(n - 100)
    if n == 200:
        return 'مئتين'
    if n < 300:
        return 'مئتين و' + arwords(n - 200)
    if n == 300:
        return 'ثلاثمئة'
    if n < 400:
        return 'ثلاثمئة و' + arwords(n - 300)
    if n == 400:
        return 'أربعمئة'
    if n < 500:
        return 'أربعمئة و' + arwords(n - 400)
    if n == 500:
        return 'خمسمئة'
    if n < 600:
        return 'خمسمئة و' + arwords(n - 500)
    if n == 600:
        return 'ستمئة'
    if n < 700:
        return 'ستمئة و' + arwords(n - 600)
    if n == 700:
        return 'سبعمئة'
    if n < 800:
        return 'سبعمئة و' + arwords(n - 700)
    if n == 800:
        return 'ثمانمئة'
    if n < 900:
        return 'ثمانمئة و' + arwords(n - 800)
    if n == 900:
        return 'تسعمئة'
    return 'تسعمئة و' + arwords(n - 900)

def dist_phrase(direction, dist):
    """direction: 'قبل' or 'بعد'; dist: non-negative int."""
    assert direction in ('قبل', 'بعد') and dist >= 0
    if dist == 0:
        return 'يقع %s هذا المدخل مباشرة' % direction
    if dist == 1:
        return 'يقع %s مدخل واحد' % direction
    if dist == 2:
        return 'يقع %s مدخلين' % direction
    if dist in TENS_GEN:
        return 'يقع %s %s مدخلا' % (direction, TENS_GEN[dist])
    return 'يقع %s %s مدخلا' % (direction, arwords(dist))

_BRX=re.compile(r"^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)(.*)$")
_BREAKS=json.load(open(os.path.join(ROOT,"tmp/507/BREAKS_507.json"),encoding="utf-8"))
_BREAKS_PREV=json.load(open(os.path.join(ROOT,"tmp/506/BREAKS_506.json"),encoding="utf-8"))
assert len(_BREAKS)==2283 and min(map(int,_BREAKS))==456 and max(map(int,_BREAKS))==2738
assert _BREAKS==_BREAKS_PREV  # no new breaks in 507
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"]
FRACTURES=[]
for key in sorted(_BREAKS,key=int):
 num=int(key); m=_BRX.match(_BREAKS[key]); assert m,key; assert int(m.group(1))==num
 text=m.group(3)
 if num==525:
  text=text.replace("في الجزء ب","في الجزء ج"); assert "في الجزء ج" in text
 if any(c in text for c in "():;."):
  for _c in "():;.": text=text.replace(_c,"")
  text=re.sub(r"  +"," ",text).strip()
 FRACTURES.append((num,int(m.group(2)),text,int(m.group(4)),int(m.group(5)),m.group(6) or ""))
assert len(FRACTURES)==2283
print("STEP0: breaks normalised in memory")
def fracture_span(entry):
 parts=[]
 for num,iw,text,ba,bb,tail in FRACTURES:
  if entry<=ba: ph=dist_phrase("بعد",ba-entry)
  elif entry<bb: ph=dist_phrase("قبل",0)
  else: ph=dist_phrase("قبل",entry-bb)
  parts.append("والكسر %d صفحة إسلام ويب %d %s %s بين المدخلين %d و%d%s"%(num,iw,text,ph,ba,bb,tail))
 return " ".join(parts)
# box order to al-Mizzi order
for rec in records:
 n=rec["n"]; fl=full_lists[str(n)]
 for kind in ("shuyukh","talamid"):
  full_names=[x["name"] for x in fl[kind]]; box=rec[kind]
  idx=[full_names.index(x["name"]) for x in box]
  if idx!=sorted(idx):
   old=[x["name"] for x in box]; box.sort(key=lambda x:full_names.index(x["name"])); new=[x["name"] for x in box]
   q=[a for a in rec["alerts"] if a["name"]=="القائمتان"]; assert q,n
   assert q[0]["note"].count(" و".join(old))==1,(n,kind)
   q[0]["note"]=q[0]["note"].replace(" و".join(old)," و".join(new))
   print(f"BOX-ORDER {n} {kind}")
MAP={8182: (8304, 7567, 9455, 589, 737, 1888), 8183: (8305, 7568, 9460, 590, 737, 1892), 8184: (8306, 7569, 9461, 590, 737, 1892), 8185: (8307, 7570, 9469, 590, 737, 1899), 8186: (8308, 7571, 9470, 590, 737, 1899), 8187: (8309, 7572, 9473, 591, 737, 1901), 8188: (8310, 7573, 9474, 591, 737, 1901), 8189: (8312, 7575, 9479, 591, 737, 1904), 8190: (8313, 7576, 9481, 591, 737, 1905), 8191: (8315, 7577, 9486, 591, 738, 1909), 8192: (8316, 7578, 9497, 592, 738, 1919), 8193: (8318, 7580, 9501, 593, 738, 1921), 8194: (8320, 7582, 9503, 593, 738, 1921), 8195: (8321, 7583, 9504, 593, 738, 1921), 8196: (8323, 7584, 9505, 593, 739, 1921), 8197: (8324, 7585, 9506, 593, 739, 1921)}
EXTRA_B=list(range(1145,1178))
trimmed=[]; full=[]
for rec0 in records:
 rec=copy.deepcopy(rec0); n=rec["n"]; entry,tk,iw,sh,off,iwoff=MAP[n]
 assert entry-off==tk and tk+iwoff==iw,n
 assert rec["gauge"]==0 and len(rec["shuyukh"])<=6 and len(rec["talamid"])<=6 and len(rec["alerts"])==5,n
 assert rec["chain"][rec["hi"]]==rec["name"],n
 num=rec["alerts"][0]; assert num["name"]=="ترقيم تراجم المزي والتقريب",(n,num["name"])
 note=num["note"]
 s=note.find("وكان في أول الدفعة 417"); e=note.find("الكسر 456"); assert s>=0 and e>s,n
 if note[s:e].rstrip() not in (HISTORY+" و",HISTORY):
  print(f"HISTORY-FIX {n}: span restored to canonical (part {part_of[n]} wording differed)")
 note=note[:s]+HISTORY+" و"+note[e:]
 _s=note.find("والكسر 456"); _t=note.find("والمدخل قبله",_s); assert _s>=0 and _t>_s,n
 _head,_old,_tail=note[:_s],note[_s:_t],note[_t:]; _new=fracture_span(entry)+" "
 if _old!=_new: print(f"SPAN {n}: break span unified to BREAKS canonical")
 note=_head+_new+_tail
 assert "مكتوب بالراوي 7311 في الجزء ب" not in note and "مكتوب بالراوي 7311 في الجزء ج" in note,n
 assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب",note)]==list(range(456,2739))+(EXTRA_B if part_of[n]=="B" else []),n
 num["note"]=note
 for tok in (str(tk),str(entry),str(iw),str(sh),str(iwoff),str(off)): assert tok in note,(n,tok)
 assert ("يساوي" in note or "تساوي" in note) and "=" not in note and "#" not in note,n
 assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)",note))==2283+(len(EXTRA_B) if part_of[n]=="B" else 0),n
 _sh=[x["name"] for x in rec["shuyukh"]]; _ta=[x["name"] for x in rec["talamid"]]
 if rec["hi"]>0:
  prev=rec["chain"][rec["hi"]-1]; assert prev in _sh or prev in ("رسول الله","النبي محمد","النبي صلى الله عليه وسلم"),(n,prev)
 if rec["hi"]<len(rec["chain"])-1: assert rec["chain"][rec["hi"]+1] in _ta,n
 assert rec["chain"][0] in _sh or rec["chain"][0] in ("رسول الله","النبي محمد","النبي صلى الله عليه وسلم",rec["name"]),n
 assert rec["chain"][-1] in _ta or rec["chain"][-1] in ("رسول الله","النبي محمد","النبي صلى الله عليه وسلم",rec["name"]),n
 for s_ in rec["shuyukh"]+rec["talamid"]: assert s_["status"] in ("thabit","mukhtalaf","mursal"),(n,s_)
 fl=full_lists[str(n)]; rec["shuyukh_full"]=copy.deepcopy(fl["shuyukh"]); rec["talamid_full"]=copy.deepcopy(fl["talamid"])
 full_sh=[x["name"] for x in rec["shuyukh_full"]]; full_ta=[x["name"] for x in rec["talamid_full"]]
 for kind,flist,bx in (("shuyukh",full_sh,_sh),("talamid",full_ta,_ta)):
  idx=[flist.index(b) for b in bx]; assert idx==sorted(idx),(n,kind)
 drop_sh=[x for x in full_sh if x not in _sh]; drop_ta=[x for x in full_ta if x not in _ta]
 dst={x["name"]:x["status"] for x in rec["shuyukh_full"]+rec["talamid_full"]}
 nt=[x for x in drop_sh+drop_ta if dst[x]!="thabit"]
 if nt: print(f"  NOTE {n}: dropped non-thabit documented: {nt}")
 q=[a for a in rec["alerts"] if a["name"]=="القائمتان"]; assert q,n; qnote=q[0]["note"]
 if len(full_sh)>=2 and len(full_ta)>=2: assert str(len(full_sh)) in qnote and str(len(full_ta)) in qnote,n
 for x in drop_sh+drop_ta: assert x in qnote,(n,x)
 assert not re.search(r"أبا(?![\u0600-\u06FF])",qnote),n
 for a in rec["alerts"]:
  for field in ("name","note"):
   v=a[field]; assert "=" not in v and "#" not in v and "/" not in v,(n,a["name"],field)
  assert a["name"] and a["note"],n
 assert rec["alerts"][-1]["name"]=="وفيات الصناديق",n
 trec=copy.deepcopy(rec); del trec["shuyukh_full"],trec["talamid_full"]; trimmed.append(trec)
 frec=copy.deepcopy(rec); frec["shuyukh"]=frec.pop("shuyukh_full"); frec["talamid"]=frec.pop("talamid_full"); full.append(frec)
 print(f"{n}: entry {entry} TK {tk} IW {iw} Shamela {sh} | sh {len(_sh)}/{len(full_sh)} ta {len(_ta)}/{len(full_ta)} dropped {len(drop_sh)+len(drop_ta)} alerts {len(rec['alerts'])}")
def hist_span(note):
 s=note.find("وكان في أول الدفعة 417"); e=note.find("الكسر 456"); return note[s:e]
spans={hist_span(r["alerts"][0]["note"]) for r in trimmed}; assert len(spans)==1
assert list(spans)[0].rstrip() in (HISTORY+" و",HISTORY)
print("HISTORY identical in all 16")
def _scan(o,path):
 if isinstance(o,str): assert "=" not in o and "#" not in o,(path,o[:120])
 elif isinstance(o,dict):
  for k,v in o.items(): _scan(v,path+"/"+k)
 elif isinstance(o,list):
  for i,v in enumerate(o): _scan(v,"%s[%d]"%(path,i))
for r in trimmed+full: _scan(r,str(r["n"]))
print("SCAN: no equals/hash in any string")
JARH_LITERAL={8184,8188,8189,8195,8196,8197}; JARH_FORMULATED={8192}
JARH_UNKNOWN=set(range(8182,8198))-JARH_LITERAL-JARH_FORMULATED
HADITH_TEXT={8184,8185,8186,8187,8188,8189,8191,8192,8193,8194,8195,8196}; HADITH_TOPIC={8182}
HADITH_NONE=set(range(8182,8198))-HADITH_TEXT-HADITH_TOPIC
_j={"literal":0,"formulated":0,"unmentioned":0}; _h={"text":0,"topic":0,"none":0}; _d={"numeric":0,"textual":0,"none":0}
for r in trimmed:
 if r["n"] in JARH_UNKNOWN: assert r["jarh"].startswith("غير مذكور"),r["n"]; _j["unmentioned"]+=1
 elif r["n"] in JARH_FORMULATED: _j["formulated"]+=1
 else: _j["literal"]+=1
 if r["n"] in HADITH_NONE: assert r["hadith"].startswith("لم يرد في ترجمته عند المزي حديث"),(r["n"],r["hadith"][:80]); _h["none"]+=1
 elif r["n"] in HADITH_TOPIC: _h["topic"]+=1
 else: _h["text"]+=1
 if r["n"] in (8192,): assert any(c.isdigit() for c in r["death"]),r["n"]; _d["numeric"]+=1
 elif r["n"] in (): assert r["death"]!="غير مذكورة",r["n"]; _d["textual"]+=1
 else: assert r["death"]=="غير مذكورة",r["n"]; _d["none"]+=1
_full_sh=sum(len(r["shuyukh"]) for r in full); _full_ta=sum(len(r["talamid"]) for r in full)
_box_sh=sum(len(r["shuyukh"]) for r in trimmed); _box_ta=sum(len(r["talamid"]) for r in trimmed)
_alerts=sum(len(r["alerts"]) for r in trimmed)
print("TALLY jarh",_j); print("TALLY hadith",_h); print("TALLY deaths",_d)
print("TALLY relations full",_full_sh,_full_ta,"boxes",_box_sh,_box_ta,"alerts",_alerts)
assert (_j["literal"],_j["formulated"],_j["unmentioned"],_h["text"],_h["topic"],_h["none"],_d["numeric"],_d["textual"],_d["none"])==(6,1,9,12,1,3,1,0,15)
assert (_full_sh,_full_ta,_box_sh,_box_ta)==(42,45,37,40)
assert _alerts==80
out=os.path.join(ROOT,"data",f"batch{BATCH}.json")
with open(out,"w",encoding="utf-8") as f: json.dump(trimmed,f,ensure_ascii=False,indent=2)
full_out=os.path.join(ROOT,"data","full_lists_archive",f"batch{BATCH}_full.json")
with open(full_out,"w",encoding="utf-8") as f: json.dump(full,f,ensure_ascii=False,indent=2)
print("WROTE",out); print("WROTE",full_out); print(f"ASSEMBLE{BATCH} OK")
