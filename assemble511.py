#!/usr/bin/env python3
"""assemble511.py - batch 511: entries 8383-8405 = 16 new 8246-8261
+ 2 covered (8390 Abu al-Malih ibn Asama <-708, 8400 Abu Musa al-Hadhdha
Suhayb <-3991) + 5 deferred (8384 no. 302, 8388 no. 303, 8389 no. 304,
8396 no. 305, 8404 no. 306); deferrals 298 active/next 302 before,
303 active/next 307 after (arithmetic correction of the 302 in survey511/
HISTORY_511 and the 304 after 512 in the part tails: 298+5=303, +2=305).
Breaks 456-2738 (2283, unchanged from 510; in-range 1245-1281).
Offsets: TK entry-740 at 8383, -741 at 8385, -740 at 8386-8387,
-742 at 8391-8403, -743 at 8405; IW TK+1989 at 7643 to +2019 at 7662.
Parts built on final HISTORY_511/BREAKS_511 (part C has no notes.md;
gate is draft+full_lists). In-memory only normalisations as in 512;
part B repeats in-range breaks 1245-1281 after span.
Expected: jarh/hadith/deaths (5,0,11,6,3,7,0,1,15); relations full/box
(31,48,29,39); alerts 80. Visible exception only: literal Taqrib
brackets in full at 8252.
No render/merge, no PROGRESS edit.
"""
import copy, json, os, re
ROOT=os.path.dirname(os.path.abspath(__file__))
PARTS=["A","B","C","D"]; BATCH=511; FIRST,LAST=8246,8261
for _p in PARTS:
 for _f in ("draft.json","full_lists.json"):  # batch 511 part C has no notes.md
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
_COUNT_FIX=[("وبعدها 302 والتالي 307","وبعدها 303 والتالي 307"),
 ("وبعدها 302 نشطا والمؤجل التالي بعدها 307","وبعدها 303 نشطا والمؤجل التالي بعدها 307"),
 ("والمؤجلون بعدها 304 والتالي 309","والمؤجلون بعدها 305 والتالي 309"),
 ("والمؤجلون بعدها 304 نشطا والمؤجل التالي بعدها 309","والمؤجلون بعدها 305 نشطا والمؤجل التالي بعدها 309"),
 ("بعد حدودية 512 ثلاثمئة وأربعة نشطين والتالي 309","بعد حدودية 512 ثلاثمئة وخمسة نشطين والتالي 309"),
 ("بعد 512 ثلاثمئة وأربعة نشطين والتالي 309","بعد 512 ثلاثمئة وخمسة نشطين والتالي 309"),
 ("فالمؤجلون الفعالون 302 والتالي 307","فالمؤجلون الفعالون 303 والتالي 307")]
for rec in records:
 note=rec["alerts"][0]["note"]; _fixed=0
 for _old,_new in _COUNT_FIX:
  if _old in note:
   assert note.count(_old)==1,(rec["n"],_old); note=note.replace(_old,_new); _fixed+=1
 assert _fixed==(3 if part_of[rec["n"]]=="D" else 2),(rec["n"],_fixed)
 rec["alerts"][0]["note"]=note
 for tok in ("298","303","305","307","308","309","8390","708","8400","3991","8384","302","8388","8389","8396","8404","306"):
  assert tok in note,(rec["n"],tok)
 assert "وبعدها 302" not in note and "بعدها 304" not in note and "فالمؤجلون الفعالون 302" not in note,rec["n"]
print("COUNT-FIX: deferral counts corrected in all 16 numbering tails (303 after 511, 305 after 512)")
print("covered/deferral/boundary tokens in all 16 notes")
HISTORY_PREV=open(os.path.join(ROOT,"tmp/510/HISTORY_510.txt"),encoding="utf-8").read().strip()
HISTORY_STORED=open(os.path.join(ROOT,"tmp/511/HISTORY_511.txt"),encoding="utf-8").read().strip()
assert HISTORY_STORED.startswith(HISTORY_PREV)
assert HISTORY_STORED.count("#")==2 and "(TK 6947)" in HISTORY_STORED
def _norm_history(h):
 assert h.count("وبعدها ثلاثمئة واثنان نشطا والتالي 307 إذ المؤجلات 8384")==1
 h=h.replace("وبعدها ثلاثمئة واثنان نشطا والتالي 307 إذ المؤجلات 8384",
             "وبعدها ثلاثمئة وثلاثة نشطا والتالي 307 إذ المؤجلات 8384")
 h=(h.replace("المؤجل #270","المؤجل 270").replace("المؤجل #262","المؤجل 262")
    .replace("(TK 6947)","برقم الترجمة 6947")
    .replace("الأجسام IW","الأجسام إسلام ويب").replace("الجسم IW","الجسم إسلام ويب")
    .replace("بنود BREAKS_512","بنود كسور 512").replace("بنود BREAKS_511","بنود كسور 511").replace("بنود BREAKS_510","بنود كسور 510").replace("بنود BREAKS_509","بنود كسور 509").replace("بنود BREAKS_508","بنود كسور 508").replace("بنود BREAKS_507","بنود كسور 507").replace("بنود BREAKS_506","بنود كسور 506").replace("بنود BREAKS_505","بنود كسور 505").replace("بنود BREAKS_504","بنود كسور 504").replace("بنود BREAKS_503","بنود كسور 503").replace("بنود BREAKS_502","بنود كسور 502").replace("بنود BREAKS_501","بنود كسور 501").replace("بنود BREAKS_500","بنود كسور 500").replace("بنود BREAKS_499","بنود كسور 499").replace("بنود BREAKS_498","بنود كسور 498").replace("بنود BREAKS_497","بنود كسور 497")
    .replace("على إسلام ويب IW 11501","على إسلام ويب 11501")
    .replace("مرقمة TK 8045","مرقمة برقم الترجمة 8045")
    .replace("عند TK","عند الترجمة").replace("الأجسام IW","الأجسام إسلام ويب").replace("على إسلام ويب IW","على إسلام ويب").replace("مرقمة TK","مرقمة برقم الترجمة")
    .replace("–"," إلى ").replace("(","").replace(")","").replace(".","").replace(":",""))
 h=h.rstrip()
 if h.endswith("."): h=h[:-1]
 return re.sub(r"  +"," ",h)
HISTORY=_norm_history(HISTORY_STORED)
assert ":" not in HISTORY and "#" not in HISTORY and "TK" not in HISTORY and "IW" not in HISTORY and "BREAKS" not in HISTORY and "(" not in HISTORY and ")" not in HISTORY and "–" not in HISTORY and "." not in HISTORY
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
    """Arabic words for 0..2999 (alf branch as in 462-465; 2000s added batch 512)."""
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
_BREAKS=json.load(open(os.path.join(ROOT,"tmp/511/BREAKS_511.json"),encoding="utf-8"))
_BREAKS_PREV=json.load(open(os.path.join(ROOT,"tmp/510/BREAKS_510.json"),encoding="utf-8"))
assert len(_BREAKS)==2283 and min(map(int,_BREAKS))==456 and max(map(int,_BREAKS))==2738
assert _BREAKS==_BREAKS_PREV  # no new breaks in 511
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
MAP={8246: (8383, 7643, 9632, 600, 740, 1989), 8247: (8385, 7644, 9633, 600, 741, 1989), 8248: (8386, 7646, 9638, 600, 740, 1992), 8249: (8387, 7647, 9640, 600, 740, 1993), 8250: (8391, 7649, 9647, 601, 742, 1998), 8251: (8392, 7650, 9651, 601, 742, 2001), 8252: (8393, 7651, 9652, 601, 742, 2001), 8253: (8394, 7652, 9655, 601, 742, 2003), 8254: (8395, 7653, 9659, 601, 742, 2006), 8255: (8397, 7655, 9664, 601, 742, 2009), 8256: (8398, 7656, 9665, 601, 742, 2009), 8257: (8399, 7657, 9670, 601, 742, 2013), 8258: (8401, 7659, 9678, 602, 742, 2019), 8259: (8402, 7660, 9679, 602, 742, 2019), 8260: (8403, 7661, 9680, 602, 742, 2019), 8261: (8405, 7662, 9681, 602, 743, 2019)}
EXTRA_B=list(range(1245,1282))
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
JARH_LITERAL={8249,8250,8254,8255,8258}; JARH_FORMULATED=set()
JARH_UNKNOWN=set(range(8246,8262))-JARH_LITERAL-JARH_FORMULATED
HADITH_TEXT={8248,8250,8252,8254,8260,8261}; HADITH_TOPIC={8249,8258,8259}
HADITH_NONE=set(range(8246,8262))-HADITH_TEXT-HADITH_TOPIC
_j={"literal":0,"formulated":0,"unmentioned":0}; _h={"text":0,"topic":0,"none":0}; _d={"numeric":0,"textual":0,"none":0}
for r in trimmed:
 if r["n"] in JARH_UNKNOWN: assert r["jarh"].startswith("غير مذكور"),r["n"]; _j["unmentioned"]+=1
 elif r["n"] in JARH_FORMULATED: _j["formulated"]+=1
 else: _j["literal"]+=1
 if r["n"] in HADITH_NONE: assert r["hadith"].startswith("لم يرد في ترجمته عند المزي حديث"),(r["n"],r["hadith"][:80]); _h["none"]+=1
 elif r["n"] in HADITH_TOPIC: _h["topic"]+=1
 else: _h["text"]+=1
 if r["n"] in (): assert any(c.isdigit() for c in r["death"]),r["n"]; _d["numeric"]+=1
 elif r["n"] in (8246,): assert r["death"]!="غير مذكورة",r["n"]; _d["textual"]+=1
 else: assert r["death"]=="غير مذكورة",r["n"]; _d["none"]+=1
_full_sh=sum(len(r["shuyukh"]) for r in full); _full_ta=sum(len(r["talamid"]) for r in full)
_box_sh=sum(len(r["shuyukh"]) for r in trimmed); _box_ta=sum(len(r["talamid"]) for r in trimmed)
_alerts=sum(len(r["alerts"]) for r in trimmed)
print("TALLY jarh",_j); print("TALLY hadith",_h); print("TALLY deaths",_d)
print("TALLY relations full",_full_sh,_full_ta,"boxes",_box_sh,_box_ta,"alerts",_alerts)
assert (_j["literal"],_j["formulated"],_j["unmentioned"],_h["text"],_h["topic"],_h["none"],_d["numeric"],_d["textual"],_d["none"])==(5,0,11,6,3,7,0,1,15)
assert (_full_sh,_full_ta,_box_sh,_box_ta)==(31,48,29,39)
assert _alerts==80
out=os.path.join(ROOT,"data",f"batch{BATCH}.json")
with open(out,"w",encoding="utf-8") as f: json.dump(trimmed,f,ensure_ascii=False,indent=2)
full_out=os.path.join(ROOT,"data","full_lists_archive",f"batch{BATCH}_full.json")
with open(full_out,"w",encoding="utf-8") as f: json.dump(full,f,ensure_ascii=False,indent=2)
print("WROTE",out); print("WROTE",full_out); print(f"ASSEMBLE{BATCH} OK")
