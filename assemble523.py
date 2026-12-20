#!/usr/bin/env python3
"""assemble523.py - batch 523: entries 8629-8651 = 23 = 16 new 8438-8453
+ 4 covered (8629<-445, 8633<-2, 8643<-652, 8650<-443) + 3 deferred
(8646 no.333, 8647 no.334, 8648 no.335);
deferrals 329 active/next 333 before, 332/next 336 after (recomputed).
Breaks 456-2738 (2283, unchanged from 522; 2699-2702 in range).
Offsets: TK entry-748 (8630-8645) then -751 (8649,8651);
IW TK+3416 to TK7898 then +3420 at TK7900 (live heads).
Parts built on final HISTORY_523/BREAKS_523 (HISTORY_523 starts with
HISTORY_522 verbatim + 523 survey paragraph).
In-memory only normalisations as in 522, plus coordinator fix of the
524-boundary IW offset in parts A/B/D (survey generalisation corrected
by part C from live heads: +3420 TK7901-7905, +3421 TK7906-7908,
+3422 TK7909-7916); no part repeats breaks.
Expected: jarh/hadith/deaths (2,1,13,6,1,9,1,0,15); relations full/box
(20,49,20,34); alerts 80. No visible exceptions; no mukhtalaf shown.
No render/merge, no PROGRESS edit.
"""
import copy, json, os, re
ROOT=os.path.dirname(os.path.abspath(__file__))
PARTS=["A","B","C","D"]; BATCH=523; FIRST,LAST=8438,8453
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
 for tok in ("329","333","332","336","8629","8651","8652","8669"):
  assert tok in note,(rec["n"],tok)
print("covered/deferral/boundary tokens in all 16 notes")
HISTORY_PREV=open(os.path.join(ROOT,"tmp/522/HISTORY_522.txt"),encoding="utf-8").read().strip()
HISTORY_STORED=open(os.path.join(ROOT,"tmp/523/HISTORY_523.txt"),encoding="utf-8").read().strip()
assert HISTORY_STORED.startswith(HISTORY_PREV)
assert HISTORY_STORED.count("#")==2 and "(TK 6947)" in HISTORY_STORED
def _norm_history(h):
 h=(h.replace("المؤجل #270","المؤجل 270").replace("المؤجل #262","المؤجل 262")
    .replace("(TK 6947)","برقم الترجمة 6947")
    .replace("الأجسام IW","الأجسام إسلام ويب").replace("الجسم IW","الجسم إسلام ويب")
    .replace("بنود BREAKS_523","بنود كسور 523").replace("بنود BREAKS_522","بنود كسور 522").replace("بنود BREAKS_521","بنود كسور 521").replace("بنود BREAKS_520","بنود كسور 520").replace("بنود BREAKS_519","بنود كسور 519").replace("بنود BREAKS_518","بنود كسور 518").replace("بنود BREAKS_517","بنود كسور 517").replace("بنود BREAKS_516","بنود كسور 516").replace("بنود BREAKS_515","بنود كسور 515").replace("بنود BREAKS_513","بنود كسور 513").replace("بنود BREAKS_511","بنود كسور 511").replace("بنود BREAKS_510","بنود كسور 510").replace("بنود BREAKS_509","بنود كسور 509").replace("بنود BREAKS_508","بنود كسور 508").replace("بنود BREAKS_507","بنود كسور 507").replace("بنود BREAKS_506","بنود كسور 506").replace("بنود BREAKS_505","بنود كسور 505").replace("بنود BREAKS_504","بنود كسور 504").replace("بنود BREAKS_503","بنود كسور 503").replace("بنود BREAKS_502","بنود كسور 502").replace("بنود BREAKS_501","بنود كسور 501").replace("بنود BREAKS_500","بنود كسور 500").replace("بنود BREAKS_499","بنود كسور 499").replace("بنود BREAKS_498","بنود كسور 498").replace("بنود BREAKS_497","بنود كسور 497")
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
    assert 0 <= n <= 2999, n
    if n >= 2000:
        if n == 2000:
            return 'ألفين'
        return 'ألفين و' + arwords(n - 2000)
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
_BREAKS=json.load(open(os.path.join(ROOT,"tmp/523/BREAKS_523.json"),encoding="utf-8"))
_BREAKS_PREV=json.load(open(os.path.join(ROOT,"tmp/522/BREAKS_522.json"),encoding="utf-8"))
assert len(_BREAKS)==2283 and min(map(int,_BREAKS))==456 and max(map(int,_BREAKS))==2738
assert _BREAKS==_BREAKS_PREV  # no new breaks in 523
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
MAP={8438:(8630,7882,11298,673,748,3416),8439:(8631,7883,11299,673,748,3416),8440:(8632,7884,11300,673,748,3416),8441:(8634,7886,11302,673,748,3416),8442:(8635,7887,11303,673,748,3416),8443:(8636,7888,11304,673,748,3416),8444:(8637,7889,11305,673,748,3416),8445:(8638,7890,11306,673,748,3416),8446:(8639,7891,11307,673,748,3416),8447:(8640,7892,11308,673,748,3416),8448:(8641,7893,11309,673,748,3416),8449:(8642,7894,11310,673,748,3416),8450:(8644,7896,11312,673,748,3416),8451:(8645,7897,11313,674,748,3416),8452:(8649,7898,11314,674,751,3416),8453:(8651,7900,11320,674,751,3420)}
EXTRA_B=[]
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
 for _wrong,_right in (
  ("وإسلام ويب تساوي الترجمة زائد 3420 عند الترجمة 7901 إلى 7916 كلها","وإسلام ويب تساوي الترجمة زائد 3420 عند الترجمة 7901 إلى 7905 ثم زائد 3421 عند الترجمة 7906 إلى 7908 ثم زائد 3422 عند الترجمة 7909 إلى 7916"),
  ("وإسلام ويب تساوي الترجمة زائد 3420 عند رقم الترجمة 7901 إلى 7916 كلها","وإسلام ويب تساوي الترجمة زائد 3420 عند رقم الترجمة 7901 إلى 7905 ثم زائد 3421 عند رقم الترجمة 7906 إلى 7908 ثم زائد 3422 عند رقم الترجمة 7909 إلى 7916"),
  ("وإسلام ويب تساوي الترجمة زائد 3420 عند التراجم 7901 إلى 7916 كلها","وإسلام ويب تساوي الترجمة زائد 3420 عند التراجم 7901 إلى 7905 ثم زائد 3421 عند التراجم 7906 إلى 7908 ثم زائد 3422 عند التراجم 7909 إلى 7916")):
  if _wrong in note:
   note=note.replace(_wrong,_right); print(f"BOUNDARY-OFFSET-FIX {n}: 524 IW offset segmented per live heads (part C)")
 if "والمدخل بعده كسور 2699 و2700 و2701 و2702 بين المدخلين 8649 و8650 ثم المدخل 8650" in note:
  note=note.replace("والمدخل بعده كسور 2699 و2700 و2701 و2702 بين المدخلين 8649 و8650 ثم المدخل 8650","والمدخل بعده 8650 وكسور 2699 و2700 و2701 و2702 بين المدخلين 8649 و8650 ثم المدخل 8650")
  print(f"NEIGHBOUR-FIX {n}: next-entry number restored before breaks (part D wording)")
 assert "3420 عند الترجمة 7901 إلى 7916" not in note and "3420 عند رقم الترجمة 7901 إلى 7916" not in note and "3420 عند التراجم 7901 إلى 7916" not in note,n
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
JARH_LITERAL={8440,8443}; JARH_FORMULATED={8441}
JARH_UNKNOWN=set(range(8438,8454))-JARH_LITERAL-JARH_FORMULATED
HADITH_TEXT={8438,8440,8446,8450,8452,8453}; HADITH_TOPIC={8445}
HADITH_NONE=set(range(8438,8454))-HADITH_TEXT-HADITH_TOPIC
_j={"literal":0,"formulated":0,"unmentioned":0}; _h={"text":0,"topic":0,"none":0}; _d={"numeric":0,"textual":0,"none":0}
for r in trimmed:
 if r["n"] in JARH_UNKNOWN: assert r["jarh"].startswith("غير مذكور"),r["n"]; _j["unmentioned"]+=1
 elif r["n"] in JARH_FORMULATED: _j["formulated"]+=1
 else: _j["literal"]+=1
 if r["n"] in HADITH_NONE: assert r["hadith"].startswith("لم يرد"),(r["n"],r["hadith"][:80]); _h["none"]+=1
 elif r["n"] in HADITH_TOPIC: _h["topic"]+=1
 else: _h["text"]+=1
 if r["n"] in (8441,): assert any(c.isdigit() for c in r["death"]),r["n"]; _d["numeric"]+=1
 elif r["n"] in (): assert r["death"]!="غير مذكورة",r["n"]; _d["textual"]+=1
 else: assert r["death"]=="غير مذكورة",r["n"]; _d["none"]+=1
_full_sh=sum(len(r["shuyukh"]) for r in full); _full_ta=sum(len(r["talamid"]) for r in full)
_box_sh=sum(len(r["shuyukh"]) for r in trimmed); _box_ta=sum(len(r["talamid"]) for r in trimmed)
_alerts=sum(len(r["alerts"]) for r in trimmed)
print("TALLY jarh",_j); print("TALLY hadith",_h); print("TALLY deaths",_d)
print("TALLY relations full",_full_sh,_full_ta,"boxes",_box_sh,_box_ta,"alerts",_alerts)
assert (_j["literal"],_j["formulated"],_j["unmentioned"],_h["text"],_h["topic"],_h["none"],_d["numeric"],_d["textual"],_d["none"])==(2,1,13,6,1,9,1,0,15)
assert (_full_sh,_full_ta,_box_sh,_box_ta)==(20,49,20,34)
assert _alerts==80
out=os.path.join(ROOT,"data",f"batch{BATCH}.json")
with open(out,"w",encoding="utf-8") as f: json.dump(trimmed,f,ensure_ascii=False,indent=2)
full_out=os.path.join(ROOT,"data","full_lists_archive",f"batch{BATCH}_full.json")
with open(full_out,"w",encoding="utf-8") as f: json.dump(full,f,ensure_ascii=False,indent=2)
print("WROTE",out); print("WROTE",full_out); print(f"ASSEMBLE{BATCH} OK")
