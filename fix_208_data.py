#!/usr/bin/env python3
"""Coordinator data fix for batch 208 (found at review, pre-delivery):
validate_batch.py failed with 3 errors (':' '(' ')' in 3405's numbering
alert) and the coordinator's own scan found Latin fragments in trim
alerts — '_full' in 3399 and 3400 (renders as tofu boxes) and the
filename 'batch208_partD_full.json' in 3405's trim alert. Same defect
class as batch 207 (Latin in alert notes is NOT caught by the validator).
Fixes (exact full-string replacements, meaning preserved):
 - 3399 trim alert: 'في ملف _full' -> 'محفوظة في أرشيف القوائم الكاملة'
 - 3400 trim alert: 'في ملف _full' -> 'محفوظة في أرشيف القوائم الكاملة'
 - 3405 numbering alert: ':' -> '،'; the parenthetical referral
   '(إحالة غير مرقمة ...)' is folded into the sentence as
   '، وهي إحالة غير مرقمة ...،' (no parens, inner quote kept).
 - 3405 trim alert: 'محفوظة في ملف batch208_partD_full.json' ->
   'محفوظة في أرشيف القوائم الكاملة'
Applied to every file of the batch-208 family that contains the string:
batch208.json, batch208_part*.json, batch208_part*_full.json,
full_lists_archive/batch208_full.json. Usage: python3 fix_208_data.py
"""
import json, glob, os

ROOT = os.path.expanduser('~/workspace/rijal_isnad')

FIXES = [
 ("سبعة شيوخ وسبعة تلاميذ عند المزي، قُطع شيخ واحد وتلميذ واحد وبقي في الصناديق الأشهر ستة وستة، وأسماء المقطوعين الكاملة في ملف _full",
  "سبعة شيوخ وسبعة تلاميذ عند المزي، قُطع شيخ واحد وتلميذ واحد وبقي في الصناديق الأشهر ستة وستة، وأسماء المقطوعين الكاملة محفوظة في أرشيف القوائم الكاملة"),
 ("ستة شيوخ واثنا عشر تلميذا عند المزي، أدرج الشيوخ الستة كاملين بلا قطع وقُطع ستة تلاميذ وبقي في الصناديق الأشهر ستة، وأسماء المقطوعين الكاملة في ملف _full",
  "ستة شيوخ واثنا عشر تلميذا عند المزي، أدرج الشيوخ الستة كاملين بلا قطع وقُطع ستة تلاميذ وبقي في الصناديق الأشهر ستة، وأسماء المقطوعين الكاملة محفوظة في أرشيف القوائم الكاملة"),
 ("رقم ترجمته في تهذيب الكمال 2157 ورقمه في التقريب 2184 وصفحة إسلام ويب 2310 وهي المطبوعة 168 من المجلد العاشر، والترجمة تساوي المدخل ناقص 27 لا ناقص 28 كما توقع التكليف؛ وموضع كسر الإزاحة من ناقص 28 إلى ناقص 27 محدد بدقة: ترجمة المزي 2145 سالم بن رزين الأحمري على إسلام ويب 2298 لا يقابلها مدخل مرقم في التقريب (إحالة غير مرقمة «سالم بن رزين في رزين» بين المدخلين 2172 و2173)، فمن المدخل 2173 فصاعدًا الترجمة تساوي المدخل ناقص 27؛ وإسلام ويب تساوي الترجمة زائد 153 للترجمة 2157",
  "رقم ترجمته في تهذيب الكمال 2157 ورقمه في التقريب 2184 وصفحة إسلام ويب 2310 وهي المطبوعة 168 من المجلد العاشر، والترجمة تساوي المدخل ناقص 27 لا ناقص 28 كما توقع التكليف؛ وموضع كسر الإزاحة من ناقص 28 إلى ناقص 27 محدد بدقة، ترجمة المزي 2145 سالم بن رزين الأحمري على إسلام ويب 2298 لا يقابلها مدخل مرقم في التقريب، وهي إحالة غير مرقمة «سالم بن رزين في رزين» بين المدخلين 2172 و2173، فمن المدخل 2173 فصاعدًا الترجمة تساوي المدخل ناقص 27؛ وإسلام ويب تساوي الترجمة زائد 153 للترجمة 2157"),
 ("سبعة شيوخ عند المزي فقطعنا إلى ستة وأسقطنا أبا مروان التجيبي من الصندوق وبقي في القائمة الكاملة، والقائمة الكاملة محفوظة في ملف batch208_partD_full.json",
  "سبعة شيوخ عند المزي فقطعنا إلى ستة وأسقطنا أبا مروان التجيبي من الصندوق وبقي في القائمة الكاملة، والقائمة الكاملة محفوظة في أرشيف القوائم الكاملة"),
]

def fix_obj(o):
    n = 0
    if isinstance(o, str):
        for old, new in FIXES:
            if old in o:
                o = o.replace(old, new)
                n += 1
        return o, n
    if isinstance(o, list):
        tot = 0
        out = []
        for v in o:
            v2, c = fix_obj(v)
            tot += c
            out.append(v2)
        return out, tot
    if isinstance(o, dict):
        tot = 0
        out = {}
        for k, v in o.items():
            v2, c = fix_obj(v)
            tot += c
            out[k] = v2
        return out, tot
    return o, 0

files = [os.path.join(ROOT, 'data', 'batch208.json')]
files += sorted(glob.glob(os.path.join(ROOT, 'data', 'batch208_part*.json')))
files.append(os.path.join(ROOT, 'data', 'full_lists_archive', 'batch208_full.json'))

grand = 0
for f in files:
    d = json.load(open(f, encoding='utf-8'))
    d2, c = fix_obj(d)
    print(os.path.basename(f), 'replacements:', c, flush=True)
    grand += c
    if c:
        json.dump(d2, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('TOTAL replacements:', grand, flush=True)
assert grand >= 4, grand
