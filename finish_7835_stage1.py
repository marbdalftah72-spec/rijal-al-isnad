# -*- coding: utf-8 -*-
"""Finisher stage 1 for scout range 7835-7866: apply the 11 verified corrections
to the 24 saved records + the 2 extra Shamela-page fixes found on live re-read
(7848, 7849: 536 -> 535). Saves via .tmp + os.replace."""
import json, os

P = 'data/scout_ahead/scout_7835-7866.json'
d = json.load(open(P))
recs = d if isinstance(d, list) else d.get('records', d)
by = {r['entry']: r for r in recs if r.get('entry') is not None}
assert len(by) == 24, len(by)

TK_PP = {7835:'372-374',7836:'374-375',7837:'375-376',7838:'376',7839:'378-380',
7840:'381-382',7841:'383-384',7842:'385',7843:'387-388',7844:'389-392',
7845:'393-394',7846:'396',7847:'398-399',7848:'399-400',7849:'400-401',
7850:'401-402',7851:'402',7852:'404',7853:'405-406',7854:'407-408',
7855:'410',7856:'411-412',7857:'413-414',7858:'415-416'}
SHAMELA = {7835:535,7836:535,7837:535,7838:535,7839:535,7840:535,7841:535,7842:535,
7843:535,7844:535,7845:535,7846:535,7847:535,7848:535,7849:535,
7850:536,7851:536,7852:536,7853:536,7854:536,7855:536,7856:536,7857:536,7858:536}

def numbering_alert(r):
    e = r['entry']
    txt = (f"رقم ترجمته في تهذيب الكمال {r['tk']} ومدخله في التقريب {e} "
           f"وصفحة الشاملة {r['shamela']} والترجمة تساوي المدخل ناقص 729، "
           f"قرئ الرأس حيا على الشاملة 3722 (المجلد 32 ص {TK_PP[e]})، "
           f"أما إسلام ويب فمحجوب بالتحقق البشري (تأكد حيا 2026-12-05 03:00 بتوقيت غرينتش) "
           f"فرقمها {r['iw']} بالتسلسل من مرساة 7867 الحية "
           f"(إسلام ويب 8454 يساوي تهذيب الكمال 7139 زائد 1315) ويعاد حيا عند التجميع")
    if e == 7835:
        txt += "، والإزاحة تغيرت من ناقص 720 عند 7483 إلى ناقص 729 هنا، تسعة مداخل بينهما بلا ترجمة مرقمة في تهذيب الكمال"
    return txt

def alert(r, name):
    for a in r['alerts']:
        if a['name'] == name:
            return a
    raise KeyError((r['entry'], name))

# 1) IW offset +1311 -> +1315 (iw +4) + numbering alert rewrite + Shamela fixes
for e, r in by.items():
    r['iw'] = r['iw'] + 4
    r['shamela'] = SHAMELA[e]
    alert(r, 'ترقيم تراجم المزي والتقريب')['note'] = numbering_alert(r)

# 2) full-field corrections (Taqrib verbatim, live 8609/536)
by[7855]['full'] = 'يوسف بن إبراهيم التميمي أبو شيبة الجوهري الواسطي ضعيف من الخامسة ت ق'
by[7856]['full'] = 'يوسف بن إسحاق بن أبي إسحاق السبيعي وقد ينسب لجده ثقة من السابعة مات سنة سبع وخمسين ع'
by[7857]['full'] = 'يوسف بن أبي بردة بن أبي موسى الأشعري مقبول من السادسة بخ ٤'
by[7858]['full'] = 'يوسف بن بهلول التميمي الأنباري بفتح الهمزة وسكون النون بعدها موحدة نزيل الكوفة ثقة من العاشرة مات سنة ثماني عشرة خ'

# 3) list-count corrections (both OCR copies agree)
a = alert(by[7839], 'القائمتان')
a['note'] = a['note'].replace('والتلاميذ 14', 'والتلاميذ 13')
assert 'والتلاميذ 13' in a['note']
a = alert(by[7844], 'القائمتان')
a['note'] = a['note'].replace('الشيوخ 29', 'الشيوخ 28')
assert 'الشيوخ 28' in a['note']

# 4) death phrases recorded (b328 convention: imprecise Taqrib phrases ARE recorded)
by[7839]['death'] = 'بضع وأربعين'
by[7854]['death'] = 'بعد الستين'

# 5) 7843 wahm alert: Latin IW -> إسلام ويب
a = alert(by[7843], 'قسم الأوهام')
a['note'] = a['note'].replace('في IW غير معلوم', 'في إسلام ويب غير معلوم')
assert 'IW' not in a['note']

# 6) 7855 p409 alert: resolved from the printed text (no referral 7854->7855)
a = alert(by[7855], 'صفحة 409')
a['note'] = ('صفحة الشاملة 17524 (المجلد 32 ص 409) لم تستخرج نصا، رجعت صفحة مساعدة بحث مرتين؛ '
             'ورأس الترجمة حي على 17525 (ص 410) فلا أثر على السجل؛ وراجعتها في المطبوع (نسختا المسح الضوئي): '
             'لا إحالة بين 7854 و7855، وإنما قسم «ومن الأوهام» في يمان عن قيس في ترجمة وهب بن سفيان، فلا أثر على السجل')

# 7) covered conversions (identity verified directly in the merged batch files)
COVERED = {7839: (372, 23), 7841: (815, 50), 7844: (176, 11), 7845: (737, 46), 7856: (952, 59)}
for e, (cn, b) in COVERED.items():
    r = by[e]
    r['status'] = 'covered'
    r['covered_n'] = cn
    note = (f"هذا المدخل مغطى بالراوي {cn} في هذا الكتاب وهو {r['name']}، تحققت من الهوية مباشرة "
            f"في ملف الدفعة المدمجة {b} (الاسم الكامل والرتبة والطبقة والوفاة والقوائم مطابقة لترجمة المزي {r['tk']})، "
            f"فلا يبنى له سجل جديد؛ والقوائم الكاملة محفوظة في هذا السجل على سابقة 6163")
    r['alerts'] = [{'name': 'مغطى سابقا', 'note': note}] + r['alerts']

# save incrementally
tmp = P + '.tmp'
with open(tmp, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
os.replace(tmp, P)
print('stage1 saved. records:', len(recs))
for e in sorted(by):
    r = by[e]
    print(e, r['status'], 'tk', r['tk'], 'iw', r['iw'], 'shamela', r['shamela'],
          'SH', len(r['shuyukh']), 'TA', len(r['talamid']), 'death', r['death'])
print('full 7855:', by[7855]['full'])
print('full 7856:', by[7856]['full'])
print('full 7857:', by[7857]['full'])
print('full 7858:', by[7858]['full'])
