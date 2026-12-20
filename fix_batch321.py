# -*- coding: utf-8 -*-
"""Fix-up pass for batch 321 data (coordinator, 2026-12-04).

The parallel scheduled-run assembler wrote data/batch321.json +
data/full_lists_archive/batch321_full.json (18:29 UTC) from the R1-R4
researchers' reports, but WITHOUT the independent scheduled-run
verification corrections delivered to the coordinator at 18:15 UTC and
WITHOUT several coordinator-decided keeps/expansions. The coordinator
re-opened every affected head live (IW 4859, 4860, 4862, 4866, 4868,
4872, 4876 tail, 4877 tail, 4879, 4880, 4881, 4882, 4885) and applies
here, before any render, the missing corrections to BOTH files
(trimmed + full archive), keeping them consistent. Batch 321 is NOT
delivered yet, so this is assembly, not a modification of delivered data.

Colon convention: jarh/hadith/alert texts are colon-stripped at assembly
(batches 272/279 precedent; clean() strips ':'); only the documented
`full` literal keeps its colon (5206). Live «؟!» at the end of 5218's
jarh is normalized to «؟» (the '!' is Latin punctuation never used in
any delivered text, same risk class as the stripped ':').
"""
import json, copy, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
BASE = '/home/hatch/workspace/rijal_isnad/'
trimmed = json.load(open(BASE + 'data/batch321.json', encoding='utf-8'))
archive = json.load(open(BASE + 'data/full_lists_archive/batch321_full.json', encoding='utf-8'))
assert [r['n'] for r in trimmed] == list(range(5204, 5220))
assert [r['n'] for r in archive] == list(range(5204, 5220))
by_n_t = {r['n']: r for r in trimmed}
by_n_a = {r['n']: r for r in archive}
# archive and trimmed must agree on jarh/hadith/name/full/chain (trim only
# touches boxes + the قطع alert); alerts differ only by القائمتان/تنبيه القطع/قطع
for t, f in zip(trimmed, archive):
    assert t['jarh'] == f['jarh'] and t['hadith'] == f['hadith']
    assert t['name'] == f['name'] and t['full'] == f['full'] and t['chain'] == f['chain'], t['n']
    an = [a['name'] for a in f['alerts']]
    tn = [a['name'] for a in t['alerts']]
    if 'قطع القوائم بالشهرة' in tn:
        expected = [a for a in an if a not in ('القائمتان', 'تنبيه القطع')] + ['قطع القوائم بالشهرة']
    else:
        expected = an
    assert tn == expected, t['n']

RENAME = {  # live al-Mizzi forms (IW heads re-opened by the coordinator)
 'إبراهيم بن إسحاق القارئ القاضي': 'أبو إسحاق إبراهيم بن إسحاق بن إبراهيم بن إسحاق بن عبد الرحمن القارئ القاضي القاص المصري حليف بني زهرة',
 'عثمان بن عتيق الغافقي': 'أبو سعيد عثمان بن عتيق الغافقي',
 'أحمد بن نباتة الصدفي': 'أحمد بن نباتة بن عمر الصدفي',
 'حميد بن زنجويه': 'حميد بن زنجويه النسائي',
 'أبو حاتم الرازي': 'أبو حاتم محمد بن إدريس الرازي',
 'محمد بن سهل بن عسكر': 'محمد بن سهل بن عسكر التميمي البخاري',
 'محمد بن عبد الملك بن زنجويه': 'أبو بكر محمد بن عبد الملك بن زنجويه البغدادي',
 'الوليد بن محمد المصري النحوي': 'الوليد بن محمد المصري النحوي ولاد',
 'محمد بن مسلم بن وارة': 'محمد بن مسلم بن وارة الرازي',
 'أبو حازم سلمة بن دينار': 'أبو حازم سلمة بن دينار المديني',
 'عبد الله بن أبي مليكة': 'عبد الله بن مليكة',
 'الضحاك بن عثمان الحزامي': 'الضحاك بن عثمان الخزاعي',
 'خالد بن معدان': 'خالد بن معدان بن عبيد الحضرمي',
 'عمار بن نصير السلمي': 'عمار بن نصير بن ميسرة السلمي والد هشام بن عمار',
 'داود بن عبد الرحمن العطار': 'داود بن عبد الرحمن بن العطار',
 'عمر بن هارون البلخي': 'عمر بن هارون البلهي',
 'مغيرة بن مغيرة الرملي': 'مغير بن مغيرة الرملي',
 'عراك بن خالد المري': 'عراك بن خالد بن يزيد بن صالح بن صبيح المري',
}
def rename_in(rec):
    for side in ('shuyukh', 'talamid'):
        for b in rec[side]:
            if b['name'] in RENAME:
                b['name'] = RENAME[b['name']]
    rec['chain'] = [RENAME.get(c, c) for c in rec['chain']]

# ---- 1) renames in the archive (full lists) + trimmed boxes/chains ----
for r in archive:
    rename_in(r)
for r in trimmed:
    rename_in(r)

# ---- 2) name fixes (narrator's own name + chain[hi]) ----
for n, new in ((5208, 'عثمان بن عبد الله بن أوس بن أبي أوس الثقفي الطائفي'),
               (5210, 'عثمان بن عبد الله بن عبد الله بن سراقة العدوي'),
               (5211, 'عثمان بن عبد الرحمن بن عثمان بن عبيد الله التيمي')):
    for rec in (by_n_t[n], by_n_a[n]):
        rec['name'] = new
        rec['chain'][rec['hi']] = new
        assert rec['chain'][rec['hi']] == rec['name']

# ---- 3) jarh / hadith replacements (colon-stripped live text) ----
NEW_JARH_5206 = ('ذكره أبو الحسن بن سميع في الطبقة الخامسة، وقال عباس الدوري عن يحيى بن معين ليس بالقوي وقال في موضع آخر ليس بشيء، وكذلك قال الغلابي عن يحيى وزاد أحاديثه أصح من أحاديث عبيد الله بن زحر، وقال إبراهيم بن عبد الله بن الجنيد عن يحيى عفير بن معدان وأبو مهدي سعيد بن سنان وأبو حفص القاص عثمان بن أبي العاتكة هؤلاء ليسوا بشيء، وقال إبراهيم بن يعقوب الجوزجاني رأيت يحيى بن معين لا يحمد حديثه، وقال عثمان بن سعيد الدارمي عن يحيى ليس بشيء، وقال عثمان بن سعيد أيضا سمعت دحيما ينسبه إلى الصدق ويثني عليه ويقول كان معلم أهل دمشق قال ويقال بالشام للمقرئ معلم، وقال ميمون بن الأصبغ سألت أبا مسهر عنه فقال كان قاصا فإن كان وهم فهو منه، وقال أبو جعفر العقيلي بلغني عن إسحاق بن سيار النصيبي قال سمعت أبا مسهر يقول عثمان بن أبي العاتكة ضعيف الحديث قال إسحاق هو كما قال، وقال أبو حاتم سمعت دحيما يقول عثمان بن أبي العاتكة لا بأس به قال كان قاص الجند يعني ببلده ولم ينكر حديثه عن غير علي بن يزيد والأمر من علي بن يزيد فقيل له إن يحيى بن معين يقول الأمر من القاسم أبي عبد الرحمن فقال لا، وقال عبد الرحمن بن أبي حاتم سألت أبي عنه فقال لا بأس به بليته من كثرة روايته عن علي بن يزيد فأما ما روى عن غير علي بن يزيد فهو مقارب يكتب حديثه، وقال أبو زرعة الدمشقي شيخان معناهما واحد عثمان بن أبي العاتكة ومعان بن رفاعة وأخبرني دحيم أن معانا أرفعهما، وقال يعقوب بن سفيان ضعيف الحديث، وقال أبو عبيد الآجري عن أبي داود صالح، وقال النسائي ضعيف وقال في موضع آخر ليس بالقوي، وقال أبو أحمد بن عدي عامة ما يرويه بهذا الإسناد عن علي بن يزيد عن القاسم عن أبي أمامة ومع ضعفه يكتب حديثه، وقال الحاكم أبو أحمد ليس بالقوي عندهم، وقال أبو زرعة الدمشقي حدثني محمد بن العلاء شيخ من أهل المسجد قد أدرك الأوزاعي وسعيد بن عبد العزيز قديم ثم قال رأيت عثمان بن أبي العاتكة يقص على الناس مات وعلينا الفضل بن صالح ولينا سنة تسع وأربعين ومائة تسع سنين قال وعلى يديه أفلح أصحابنا صدقة بن خالد والوليد بن مسلم ومحمد بن شعيب، وقال يعقوب بن سفيان سألت عبد الرحمن بن إبراهيم عن عثمان بن أبي العاتكة قال كان معلم أهل دمشق وقاص الجند ومات سنة نيف وأربعين ومائة، وقال خليفة بن خياط سنة خمس وخمسين ومائة فيها مات عثمان بن أبي العاتكة مولى عمر بن الخطاب وكان ثقة في الحديث')
NEW_HADITH_5205 = ('روى له الترمذي حديثا واحدا عن محمد بن يوسف بن عبد الله بن سلام عن أبيه عن جده قال يدفن عيسى عليه السلام مع رسول الله صلى الله عليه وسلم وصاحبيه فيكون قبره رابعا، وقد وقع للمزي عاليا عن الطبراني عن محمد بن أحمد الترمذي عن بكر بن عبد الوهاب عن عبد الله بن نافع عن عثمان بن الضحاك به، ورواه الترمذي عن زيد بن أخزم الطائي عن سلم بن قتيبة عن أبي مودود عنه نحوه وقال حسن غريب، وقال أيضا هكذا قال عثمان بن الضحاك والمعروف الضحاك بن عثمان')
NEW_HADITH_5210 = ('روى له البخاري حديثا واحدا عن جابر بن عبد الله قال رأيت رسول الله صلى الله عليه وسلم في غزوة أنمار يصلي على راحلته متوجها قبل المشرق تطوعا، وروى له ابن ماجه آخر عن عمر بن الخطاب قال سمعت رسول الله صلى الله عليه وسلم يقول من أظل رأس غاز أظله الله يوم القيامة ومن جهز غازيا حتى يستقل كان له مثل أجره حتى يموت أو يرجع ومن بنى مسجدا يذكر فيه اسم الله بنى الله له بيتا في الجنة، وروى ابن ماجه منه قوله من بنى مسجدا وقوله من جهز غازيا ولم يذكر ما قبل ذلك ولا ما بعده')
NEW_HADITH_5213 = ('روى عن إبراهيم بن أبي عبلة رأيت واثلة بن الأسقع يستمع النوح ويبكي، وروى له ابن ماجه حديث الحجامة عن عبد الله بن عصمة عن سعيد بن ميمون عن نافع عن ابن عمر ذكر بالعنوان في تهذيب الكمال وله أيضا عن إبراهيم بن محمد عن محمد بن المنكدر عن أبيه عن أبي هريرة حديث إذا انتصف شعبان فأفطروا')
NEW_HADITH_5215 = ('روى له الترمذي حديثا واحدا بنصه في تهذيب الكمال عن عفير بن معدان عن أبي دوس اليحصبي عن ابن عائذ اليحصبي عن عمارة بن زعكرة قال سمعت رسول الله صلى الله عليه وسلم يقول قال الله عز وجل إن عبدي كل عبدي الذي يذكرني وهو ملاق قرنه، ورواه الترمذي عن أبي الوليد أحمد بن عبد الرحمن الدمشقي عن الوليد بن مسلم به وقال غريب لا نعرفه إلا من هذا الوجه وليس إسناده بالقوي')
NEW_HADITH_5216 = ('حديثه عند مسلم وأبي داود والنسائي بنصه في تهذيب الكمال نهى رسول الله صلى الله عليه وسلم عن الفرع، والفرع أن يحلق الصبي فيترك بعض شعره، رواه مسلم عن محمد بن المثنى عنه وليس له عنده غيره، ورواه أبو داود عن أحمد بن حنبل، وأخرجه البخاري والنسائي وابن ماجه من حديث عمر بن نافع')
for n, field, val in ((5206, 'jarh', NEW_JARH_5206),
                      (5205, 'hadith', NEW_HADITH_5205),
                      (5210, 'hadith', NEW_HADITH_5210),
                      (5213, 'hadith', NEW_HADITH_5213),
                      (5215, 'hadith', NEW_HADITH_5215),
                      (5216, 'hadith', NEW_HADITH_5216)):
    by_n_t[n][field] = val
    by_n_a[n][field] = val

# 5217 jarh: restore the Mus'ab al-Zubayri sentences (live IW 4881 L15-18)
old = by_n_t[5217]['jarh']
frag = ('وقال يعقوب بن شيبة كان من خطباء الناس وعلمائهم من ذوي الأقدار منهم، وهو الذي يقول الشكر وإن قل ثمن لكل نوال وإن جل قال وكان عثمان بن عروة أصغر من هشام بن عروة لكنه مات قبل هشام')
assert frag in old
new = frag + ' قال ذلك مصعب الزبيري وغيره من أصحابنا قال مصعب وأمه أم يحيى بنت الحكم عمة عبد الملك بن مروان بن الحكم وكان من وجوه قريش وساداتهم وليس له عقب إلا من قبل بناته'
by_n_t[5217]['jarh'] = old.replace(frag, new)
by_n_a[5217]['jarh'] = by_n_t[5217]['jarh']

# 5218 jarh: Ibn Sami' line FIRST (live IW 4882 L15), not appended at the end
old = by_n_t[5218]['jarh']
tail = '، وذكره أبو الحسن بن سميع في الطبقة الخامسة'
assert old.endswith(tail)
core = old[:-len(tail)]
assert core.endswith('واستحسن حديثه')
core = core + '؟'  # live «؟!» normalized to «؟» (see docstring)
by_n_t[5218]['jarh'] = 'ذكره أبو الحسن بن سميع في الطبقة الخامسة، ' + core
by_n_a[5218]['jarh'] = by_n_t[5218]['jarh']

# 5219 jarh: prepend al-Zubayr ibn Bakkar (live IW 4885 L11-12) + append the
# «استشهد به البخاري» tail (live L23-25)
old = by_n_t[5219]['jarh']
pre = 'قال الزبير بن بكار أمه أم ولد وكان على قضاء المدينة في زمن مروان بن محمد ثم ولاه أمير المؤمنين المنصور قضاءه وكان مع المنصور حتى مات بالحيرة قبل أن يبني أمير المؤمنين مدينة السلام، '
assert old.endswith('وهو على أصل البخاري محتمل')
by_n_t[5219]['jarh'] = pre + old + '، استشهد به البخاري وروى له أبو داود وابن ماجه'
by_n_a[5219]['jarh'] = by_n_t[5219]['jarh']

# ---- 4) 5212: al-Qasim mawla Abd al-Rahman is mursal (live IW 4876 tail:
# «روى له أبو داود في المراسيل هذا الحديث الواحد») ----
for rec in (by_n_t[5212], by_n_a[5212]):
    for b in rec['shuyukh']:
        if b['name'] == 'القاسم مولى عبد الرحمن':
            assert b['status'] == 'thabit'  # the parallel build's error
            b['status'] = 'mursal'

# ---- 5) alerts (both files; new alerts go before the قطع alert in trimmed) ----
def alert(rec, name):
    for a in rec['alerts']:
        if a['name'] == name:
            return a
    return None
def add_alert_both(n, name, note):
    for rec in (by_n_t[n], by_n_a[n]):
        assert alert(rec, name) is None, (n, name)
        a = {'name': name, 'note': note}
        names = [x['name'] for x in rec['alerts']]
        if 'قطع القوائم بالشهرة' in names:
            rec['alerts'].insert(names.index('قطع القوائم بالشهرة'), a)
        else:
            rec['alerts'].append(a)
def replace_alert_both(n, old_name, name, note):
    for rec in (by_n_t[n], by_n_a[n]):
        a = alert(rec, old_name)
        assert a is not None, (n, old_name)
        a['name'] = name
        a['note'] = note
add_alert_both(5204, 'والد يحيى وقاضي مصر',
    'والد يحيى بن عثمان بن صالح مولى قيس بن أبي العاص بن قيس بن عدي بن سهم قاضي مصر لعمر بن الخطاب ويقال إنه أول قاض تولى قضاء مصر في الإسلام ومات في المحرم سنة تسع عشرة ومائتين قاله أبو سعيد بن يونس')
add_alert_both(5205, 'حكاية البخاري عنه',
    'قال البخاري قال عثمان بن الضحاك كنت بالشام فقال لي رجل أريك قبر معاوية وعبد الملك')
add_alert_both(5208, 'جده أوس بن أبي أوس واسمه حذيفة',
    'جده أوس بن أبي أوس واسمه حذيفة كما في رأس ترجمته عند المزي')
replace_alert_both(5211, 'صيغتا اسمين على المشهور', 'صيغتا اسمين على صيغة المزي',
    'قراءة إسلام ويب الرقمية عبد الله بن مليكة بلا أبي والضحاك بن عثمان الخزاعي، وهما المشهوران عبد الله بن أبي مليكة المتوفى سنة 117 والضحاك بن عثمان الحزامي المتوفى سنة 153')
add_alert_both(5211, 'بلده حجازي أم مدني',
    'قال المزي حجازي وقال ابن حجر في التقريب المدني')
add_alert_both(5213, 'تصحيح الطبقة',
    'قال ابن حجر في التقريب من التاسعة فأثبت الطبقة التاسعة')
add_alert_both(5206, 'طبقة ابن سميع',
    'ذكره أبو الحسن بن سميع في الطبقة الخامسة وابن حجر في التقريب من السابعة')
add_alert_both(5218, 'طبقة ابن سميع',
    'ذكره أبو الحسن بن سميع في الطبقة الخامسة وابن حجر في التقريب من السابعة')
# 5206 وفاته: extend with Abu Zur'a's witness + Khalifa's mawla line (live IW 4862 L54-59)
for rec in (by_n_t[5206], by_n_a[5206]):
    a = alert(rec, 'وفاته')
    a['note'] += '، وشهد أبو زرعة الدمشقي أنه مات وعلينا الفضل بن صالح وليها سنة تسع وأربعين ومائة تسع سنين، وقال خليفة بن خياط مولى عمر بن الخطاب'

# ---- 6) re-trim with the coordinator's final keeps (from the corrected archive) ----
FINAL_KEEPS = {
 5204: {'shuyukh': ['مالك بن أنس', 'الليث بن سعد', 'عبد الله بن وهب', 'عبد الله بن لهيعة', 'مسلم بن خالد الزنجي', 'ضمرة بن ربيعة'],
        'talamid': ['البخاري', 'يحيى بن معين', 'أبو حاتم محمد بن إدريس الرازي', 'أبو عبيد القاسم بن سلام', 'محمد بن يحيى الذهلي', 'يعقوب بن سفيان']},
 5206: {'talamid': ['أيوب بن تميم', 'صدقة بن خالد', 'محمد بن شعيب بن شابور', 'محمد بن يزيد الواسطي', 'الوليد بن مزيد', 'الوليد بن مسلم']},
 5216: {'talamid': ['أحمد بن حنبل', 'علي بن المديني', 'أبو بكر عبد الله بن محمد بن أبي شيبة', 'أبو موسى محمد بن المثنى', 'نصر بن علي الجهضمي', 'محمد بن موسى الحرشي']},
 5218: {'talamid': ['عبد الله بن المبارك', 'عبد الله بن وهب', 'حجاج بن محمد المصيصي', 'الوليد بن مسلم', 'سعيد بن منصور الرقي', 'ضمرة بن ربيعة']},
}
for n, keeps in FINAL_KEEPS.items():
    t, f = by_n_t[n], by_n_a[n]
    for side, keep in keeps.items():
        names = [b['name'] for b in f[side]]
        for k in keep:
            assert k in names, (n, side, k)
        t[side] = [copy.deepcopy(b) for b in f[side] if b['name'] in keep]
        assert [b['name'] for b in t[side]] == [b['name'] for b in f[side] if b['name'] in keep]
    # regenerate the قطع alert note from (corrected archive - final keeps)
    parts = []
    for side, label in (('shuyukh', 'الشيوخ'), ('talamid', 'التلاميذ')):
        kept = {b['name'] for b in t[side]}
        dropped = [b['name'] for b in f[side] if b['name'] not in kept]
        if dropped:
            parts.append('أسقط من %s بالشهرة، %s' % (label, '، '.join(dropped)))
    note = '؛ '.join(parts) + '، والقائمتان الكاملتان محفوظتان في أرشيف القوائم الكاملة'
    a = alert(t, 'قطع القوائم بالشهرة')
    assert a is not None, n
    a['note'] = note

# ---- 7) final assertions ----
nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in archive)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
print('full relations:', nf, '| trimmed:', nt, '| dropped:', nf - nt)
assert (nf, nt, nf - nt) == (201, 128, 73)
# no non-thabit dropped; in-box mursal are exactly 5210 Umar + 5212 al-Qasim
inbox_mursal = []
for t, f in zip(trimmed, archive):
    tnames = {b['name'] for b in t['shuyukh'] + t['talamid']}
    for x in f['shuyukh'] + f['talamid']:
        if x['status'] != 'thabit':
            assert x['name'] in tnames, (t['n'], 'dropped non-thabit', x)
            if x['status'] == 'mursal':
                inbox_mursal.append((t['n'], x['name']))
print('in-box mursal:', inbox_mursal)
assert inbox_mursal == [(5210, 'عمر بن الخطاب'), (5212, 'القاسم مولى عبد الرحمن')]
for r in trimmed:
    assert r['chain'][r['hi']] == r['name'], r['n']
    assert r['gauge'] == 0
# forbidden chars in every new/changed text (colon/paren/latin/plus/equals/fffd/emdash/tatwil)
import re
BAD = re.compile(r'[A-Za-z]|\+|=|:|\(|\)|\ufdfa|/|\ufffd|\u2014')
def deep_strs(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, list):
        for v in x:
            yield from deep_strs(v)
    elif isinstance(x, dict):
        for k, v in x.items():
            if k in ('status', 'gauge', 'hi', 'n'):
                continue  # internal codes, not visible fields (as in verify321.py)
            yield from deep_strs(v)
for r in trimmed + archive:
    for s in deep_strs(r):
        if r.get('n') == 5206 and s == r.get('full'):
            continue  # documented colon/bracket literal in 5206 full
        m = BAD.search(s)
        assert not m, (r['n'], repr(m.group(0)), s[:60])
# brackets only in the four documented full fields
for r in trimmed + archive:
    for field in ('full',):
        v = r[field]
        if '[' in v or ']' in v:
            assert r['n'] in (5206, 5210, 5215, 5218), (r['n'], v[:60])
print('forbidden-char + bracket checks OK')

with open(BASE + 'data/batch321.json', 'w', encoding='utf-8') as fh:
    json.dump(trimmed, fh, ensure_ascii=False, indent=1)
with open(BASE + 'data/full_lists_archive/batch321_full.json', 'w', encoding='utf-8') as fh:
    json.dump(archive, fh, ensure_ascii=False, indent=1)
print('fix_batch321.py: wrote data/batch321.json + data/full_lists_archive/batch321_full.json')
for n in (5204, 5205, 5206, 5208, 5210, 5211, 5212, 5213, 5215, 5216, 5217, 5218, 5219):
    r = by_n_t[n]
    print(n, r['name'], '| shuyukh', len(r['shuyukh']), 'talamid', len(r['talamid']), 'alerts', len(r['alerts']))
