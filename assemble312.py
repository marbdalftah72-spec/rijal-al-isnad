#!/usr/bin/env python3
"""Assemble batch 312 (narrators 5060-5075, Taqrib entries 4305-4328) from the
scout_ahead drafts, after the coordinator re-verified every head and body live
(Islamweb content/1001 pages 4654-4682 + Shamela 8609 pages 298-299, 2026-12-04).
Writes data/full_lists_archive/batch312_full.json (complete lists) and
data/batch312.json (6+6 fame-first trim, al-Mizzi order preserved).

Live-verification summary (coordinator, 2026-12-04): 24 entries scanned
(4305-4328) = 16 new + 8 covered (4309<-27, 4316<-64, 4317<-1241, 4318<-1137,
4320<-516, 4324<-236, 4325<-1465, 4327<-1103). Break 244 = IW 4657 (extra
numbered TK 3651, no Taqrib entry); break 245 = IW 4664 (pure referral).
Wahm appendages IW 4660/4667/4673 are NOT breaks. TK offset: entry - 657
through 4307, - 656 from 4308. No new mixed pages (mixed cumulative stays 163).
Entries 4329/4330 NOT reached - batch 313 starts at 4329.
"""
import json, copy

ROOT = '/home/hatch/workspace/rijal_isnad'
KEYS = ['n', 'name', 'full', 'rank', 'tabaqa', 'birth', 'age', 'death', 'city',
        'kunya', 'places', 'gauge', 'hi', 'aqran', 'chain', 'chain_title',
        'jarh', 'hadith', 'alerts', 'shuyukh', 'talamid']
ORDER = [4305, 4306, 4307, 4308, 4310, 4311, 4312, 4313, 4314, 4315,
         4319, 4321, 4322, 4323, 4326, 4328]

# ---- load scout drafts ----
recs = {}
for f in ('scout_4299-4314.json', 'scout_4315-4330.json'):
    d = json.load(open(f'{ROOT}/data/scout_ahead/{f}', encoding='utf-8'))
    for it in d:
        if it.get('status') == 'new' and it.get('record') and it['entry'] in ORDER:
            recs[it['entry']] = dict(it['record'])
assert sorted(recs) == sorted(ORDER), sorted(recs)

# ---- coordinator fixes verified live ----
# 4308: chain middle node must be the record name verbatim (verify step 3);
# the draft chain dropped the final «بن محصن».
recs[4308]['chain'][1] = recs[4308]['name']
# 4315: strip the colon from the jarh field (jarh-colon deletion precedent,
# batch 279+): «قال أبو حاتم : شيخ ، وحديثه مستقيم» -> clean prose.
assert ' : ' in recs[4315]['jarh']
recs[4315]['jarh'] = 'قال أبو حاتم شيخ وحديثه مستقيم'
# 4310: parentheses in the wahm alert note are forbidden in visible fields -
# rewrite without them (content unchanged).
for a in recs[4310]['alerts']:
    if 'الأوهام' in a['name']:
        a['note'] = a['note'].replace('(إسلام ويب 4660) ', 'بإسلام ويب 4660 ')
        assert '(' not in a['note'] and ')' not in a['note']
# 4314: parentheses in the symbols alert note - same rewrite.
for a in recs[4314]['alerts']:
    if 'رمزه' in a['name']:
        a['note'] = a['note'].replace(' (روى له البخاري في الأدب وأبو داود والنسائي وابن ماجه) ',
                                      ' روى له البخاري في الأدب وأبو داود والنسائي وابن ماجه ')
        assert '(' not in a['note'] and ')' not in a['note']
# 4323/4326/4328: `full` corrected to the LIVE Shamela 299 text (re-read at
# assembly) - the scout drafts deviated in three places: 4323 omitted the
# clause «ويقال له عبيد بلا إضافة»; 4326 expanded «شيخ لابن المبارك» into
# «شيخ لعبد الله ابن المبارك» (verify step 7 caught the extra token «لعبد»);
# 4328 omitted «بلا إضافة» and «بتشديد الياء» and wrote «الحجازي» for «حجازي».
# The norm dump matches the live page in all three - the drafts were wrong.
recs[4323]['full'] = 'عبيد الله ابن علي ابن عرفطة السلمي ويقال له عبيد بلا إضافة مجهول من الرابعة ق'
recs[4326]['full'] = 'عبيد الله ابن عمر القرشي البصري شيخ لابن المبارك مقبول من السادسة س'
recs[4328]['full'] = 'عبيد الله ابن عياض ابن عمرو ابن عبد بلا إضافة القاري بتشديد الياء حجازي ثقة من الثالثة خ'
# 4328: the record name also dropped «بن عبد» - both live heads (Taqrib 4328
# and TK 3672 on IW 4682) read «عبيد الله بن عياض بن عمرو بن عبد القاري»;
# name set to the live form (batch-311 precedent: 5059's name on the live
# Taqrib text), and the chain node follows the name verbatim.
recs[4328]['name'] = 'عبيد الله بن عياض بن عمرو بن عبد القاري'
recs[4328]['chain'][recs[4328]['hi']] = recs[4328]['name']

# ---- reconstruct COMPLETE lists for the two pre-trimmed scout-2 records ----
# 4319 (IW 4672, read live in full): the draft box is 6+6; the full al-Mizzi
# lists are 7 shuyukh + 12 talamid. Deaths of box members from the draft;
# dropped names' deaths are not stated on the page -> «غير مذكورة».
def rel(name, death='غير مذكورة', status='thabit'):
    return {'name': name, 'death': death, 'status': status}
box319 = {x['name']: x for x in recs[4319]['shuyukh'] + recs[4319]['talamid']}
def from_box319(name):
    x = box319[name]
    return rel(x['name'], x['death'], x['status'])
recs[4319]['shuyukh'] = [
    from_box319('بلال بن سعد'), from_box319('حسان بن عطية'),
    from_box319('أبو مخارق زهير بن سالم العنسي'), from_box319('سليمان بن موسى الدمشقي'),
    from_box319('القاسم بن عمرو العنسي'), rel('معروف صاحب الزهري'),
    from_box319('مكحول الشامي')]
recs[4319]['talamid'] = [
    rel('أبو النضر إسحاق بن سيار الشامي'), from_box319('إسماعيل بن عياش'),
    from_box319('سويد بن عبد العزيز'), from_box319('صدقة بن عبد الله'),
    from_box319('عبد الرحمن بن عمرو الأوزاعي'), rel('عبد الرحمن بن مرزوق الشامي'),
    rel('عبد الملك بن شبيب الغساني'), rel('محمد بن راشد المكحولي'),
    from_box319('الهيثم بن حميد الغساني'), from_box319('يحيى بن حمزة الحضرمي'),
    rel('أبو خالد يزيد بن يحيى بن الصباغ'), rel('أبو بشر الكلاعي')]
# 4322 (IW 4676, read live in full): draft box talamid is 6 of 11; shuyukh (3,
# incl. the mursal grandfather) are complete in the draft already.
box322 = {x['name']: x for x in recs[4322]['talamid']}
def from_box322(name):
    x = box322[name]
    return rel(x['name'], x['death'], x['status'])
recs[4322]['talamid'] = [
    rel('حارثة بن أبي الرجال'), rel('سعيد بن مسلم بن بانك'),
    from_box322('سعيد بن أبي هلال'), from_box322('فائد المدني مولاه'),
    from_box322('محمد بن إسحاق بن يسار'), rel('محمد بن عبد الرحمن بن أبي لبيبة'),
    rel('محمد بن عبيد الله بن علي بن أبي رافع'), from_box322('محمد بن عجلان'),
    from_box322('هشام بن سعد'), from_box322('يزيد بن عبد الله بن الهاد'),
    rel('أبو المعتمر بن عمرو بن رافع المدني')]

REVERIFY = 'وأعيد فتح رؤوسها حيا عند تجميع الدفعة 312'
def fix_alerts(r):
    out = []
    for a in r['alerts']:
        if a['name'] == 'مسودة كشاف':
            continue  # draft marker; the audit log documents the scout origin
        a = dict(a)
        if 'ترقيم' in a['name']:
            a['note'] = a['note'].replace('وكل الصفحات فتحت حيا في هذا الجزء',
                                          f'وكل الصفحات فتحت حيا في جولة الكشاف {REVERIFY}')
            a['note'] = a['note'].replace('وكل الصفحات فتحت حيا في هذا الكشف',
                                          f'وكل الصفحات فتحت حيا في جولة الكشاف {REVERIFY}')
            a['note'] = a['note'].replace('وفتحت حيا كاملة في هذا الكشف',
                                          'وأعيد فتحها حيا كاملة عند تجميع الدفعة 312')
            a['note'] = a['note'].replace('وفتح حيا في هذا الكشف',
                                          'وأعيد فتح رأسه حيا عند تجميع الدفعة 312')
        out.append(a)
    r['alerts'] = out

for e in ORDER:
    fix_alerts(recs[e])

# ---- full records (archive) ----
full = []
for i, e in enumerate(ORDER):
    r = recs[e]
    rec = {k: copy.deepcopy(r[k]) for k in KEYS if k != 'n'}
    rec = {'n': 5060 + i, **rec}
    full.append(rec)
json.dump(full, open(f'{ROOT}/data/full_lists_archive/batch312_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

# ---- trims: keep-sets by exact full-list name (fame-first; non-thabit and
# chain members always kept); box order = al-Mizzi's order in the full lists.
# 4319/4322 keep-sets = the scout draft boxes (drops already documented by the
# scout; the regenerated lists alert below re-documents them from the data).
KEEP = {
    (4310, 'talamid'): ['عبيد الله بن عمر بن حفص بن عاصم العمري', 'محمد بن إسحاق بن يسار',
                        'أبو الأسود محمد بن عبد الرحمن بن نوفل', 'محمد بن مسلم بن شهاب الزهري',
                        'نافع مولى ابن عمر', 'يزيد بن أبي حبيب'],
    (4312, 'shuyukh'): ['الحسن البصري', 'سعيد بن جبير', 'عبد الله بن بريدة',
                        'عطاء بن أبي رباح', 'عكرمة مولى ابن عباس', 'عمر بن عبد العزيز'],
    (4312, 'talamid'): ['إسحاق بن نجيخ الملطي', 'زيد بن الحباب', 'عبدان بن عثمان',
                        'علي بن الحسن بن شقيق', 'الفضل بن موسى السيناني', 'أبو تميلة يحيى بن واضح'],
    (4314, 'shuyukh'): ['سعيد بن المسيب', 'شهر بن حوشب', 'عبيد الله بن عبد الله بن موهب',
                        'علي بن الحسين بن علي بن أبي طالب', 'القاسم بن محمد بن أبي بكر الصديق',
                        'نافع بن جبير بن مطعم'],
    (4314, 'talamid'): ['حفص بن غياث', 'حماد بن مسعدة', 'سفيان الثوري',
                        'عبد الله بن المبارك', 'عبد الله بن مسلمة القعنبي', 'وكيع بن الجراح'],
    (4319, 'shuyukh'): ['بلال بن سعد', 'حسان بن عطية', 'أبو مخارق زهير بن سالم العنسي',
                        'سليمان بن موسى الدمشقي', 'القاسم بن عمرو العنسي', 'مكحول الشامي'],
    (4319, 'talamid'): ['إسماعيل بن عياش', 'سويد بن عبد العزيز', 'صدقة بن عبد الله',
                        'عبد الرحمن بن عمرو الأوزاعي', 'الهيثم بن حميد الغساني', 'يحيى بن حمزة الحضرمي'],
    (4322, 'talamid'): ['سعيد بن أبي هلال', 'فائد المدني مولاه', 'محمد بن إسحاق بن يسار',
                        'محمد بن عجلان', 'هشام بن سعد', 'يزيد بن عبد الله بن الهاد'],
}
def join_names(names):
    return ' و'.join(names)

trimmed = []
for i, e in enumerate(ORDER):
    rec = copy.deepcopy(full[i])
    drops = {}
    for kind in ('shuyukh', 'talamid'):
        keep = KEEP.get((e, kind))
        if keep is None:
            continue
        names = [x['name'] for x in rec[kind]]
        for k in keep:
            assert k in names, (e, kind, 'keep name not in full list', k)
        box = [x for x in rec[kind] if x['name'] in keep]
        assert len(box) == 6, (e, kind, len(box))
        drops[kind] = [x['name'] for x in rec[kind] if x['name'] not in keep]
        rec[kind] = box
    nsh_f, nta_f = len(full[i]['shuyukh']), len(full[i]['talamid'])
    # lists alert: replace the scout draft alert with the regenerated one
    rec['alerts'] = [a for a in rec['alerts'] if 'قائمت' not in a['name']]
    if drops:
        parts = [f'{nsh_f} شيخا و{nta_f} تلميذا عند المزي']
        if 'shuyukh' in drops and 'talamid' in drops:
            parts.append('فأدرج 6 و6 بالشهرة أولا')
        elif 'talamid' in drops:
            parts.append('فأدرج الشيوخ كلهم بلا قطع وأدرج من التلاميذ 6 بالشهرة أولا')
        else:
            parts.append('فأدرج التلاميذ كلهم بلا قطع وأدرج من الشيوخ 6 بالشهرة أولا')
        if 'shuyukh' in drops:
            parts.append('وأسقط من الشيوخ ' + join_names(drops['shuyukh']))
        if 'talamid' in drops:
            parts.append('وأسقط من التلاميذ ' + join_names(drops['talamid']))
        rec['alerts'].insert(1, {'name': 'القائمتان وقطعهما', 'note': ' '.join(parts)})
    else:
        rec['alerts'].insert(1, {'name': 'القائمتان كاملتان بلا قطع',
                                 'note': f'{nsh_f} شيوخ و{nta_f} تلاميذ عند المزي فأدرجوا كلهم بلا قطع'
                                         if (nsh_f, nta_f) != (1, 1) else
                                         'شيخ واحد وتلميذ واحد عند المزي فأدرجا كلاهما بلا قطع'})
    # records lacking the box-deaths alert get the standard one
    if not any('وفيات' in a['name'] for a in rec['alerts']):
        rec['alerts'].append({'name': 'وفيات الصناديق',
                              'note': 'سنوات وفيات الشيوخ والتلاميذ في الصناديق هي المشهورة المتداولة لا نص المزي في كل موضع وما لم يتحرر أثبت غير مذكورة'})
    trimmed.append(rec)

json.dump(trimmed, open(f'{ROOT}/data/batch312.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
print(f'batch312 assembled: 16 narrators 5060-5075; full relations {nf}; box {nt}; dropped {nf - nt}')
for r in trimmed:
    print(r['n'], r['name'], f"box {len(r['shuyukh'])}+{len(r['talamid'])}")
