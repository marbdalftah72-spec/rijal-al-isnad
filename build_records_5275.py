#!/usr/bin/env python3
"""Build the 22 records for slice 5275-5306 from LIVE TK bodies + taqrib_live.
Lists transcribed from the live bodies (iw_5275/bodies.json + manual gap pages).
Trim: fame-first (corpus mention counts), keep all non-thabit + chain members,
boxes in al-Mizzi order. Deaths of box members from the delivered-book index."""
import json, os, re

BASE = os.path.expanduser('~/workspace/rijal_isnad')
idx = json.load(open(os.path.join(BASE, 'iw_5275/index.json')))
DEATHS, MENTIONS = idx['deaths'], idx['mentions']
cand = json.load(open(os.path.join(BASE, 'data/ahead_candidates/cand_5275_5306.json')))
TAQ = cand['taqrib_live']

def fame(name):
    if name in MENTIONS:
        return MENTIONS[name]
    toks = set(name.replace('أبو ', 'ابو ').split())
    best = 0
    for k, v in MENTIONS.items():
        kt = set(k.replace('أبو ', 'ابو ').split())
        if toks and (toks <= kt or kt <= toks) and len(toks & kt) >= 2:
            best = max(best, v)
    return best

def death_of(name):
    if name in DEATHS:
        return DEATHS[name]
    toks = set(name.replace('أبو ', 'ابو ').split())
    best = None
    for k, v in DEATHS.items():
        kt = set(k.replace('أبو ', 'ابو ').split())
        if toks and (toks <= kt or kt <= toks) and len(toks & kt) >= 2:
            best = v
            break
    return best or 'غير مذكورة'

def member(name, status='thabit'):
    return {'name': name, 'death': death_of(name), 'status': status}

def trim(members, chain_names, cap=6):
    """members: list of dicts in al-Mizzi order. Returns (kept, dropped)."""
    if len(members) <= cap:
        return members, []
    protected = [m for m in members if m['status'] != 'thabit' or m['name'] in chain_names]
    rest = [m for m in members if m not in protected]
    rest_sorted = sorted(rest, key=lambda m: -fame(m['name']))
    keep_rest = rest_sorted[:max(0, cap - len(protected))]
    kept = [m for m in members if m in protected or m in keep_rest]
    dropped = [m for m in members if m not in kept]
    return kept, dropped

NUMWORD = {1: 'واحد', 2: 'اثنان', 3: 'ثلاثة', 4: 'أربعة', 5: 'خمسة', 6: 'ستة'}

def lists_alert(ns, nt, ks, kt, drops, drop_t):
    if not drops and not drop_t:
        return {'name': 'القائمتان',
                'note': f'القائمتان عند المزي {ns} من الشيوخ و{nt} من التلاميذ فأدرجوا جميعا بلا قطع'}
    parts = [f'القائمتان عند المزي {ns} من الشيوخ و{nt} من التلاميذ، فاقتصر على ستة وستة الأشهر أولا مع حفظ كل مختلف فيه ومرسل وكل عضو في السلسلة']
    if drops:
        parts.append('والمسقطون من الشيوخ بأسمائهم: ' + '، '.join(m['name'] for m in drops))
    if drop_t:
        parts.append('والمسقطون من التلاميذ بأسمائهم: ' + '، '.join(m['name'] for m in drop_t))
    parts.append('والقائمتان الكاملتان محفوظتان في حقل القوائم الكاملة بملف الترشيح هذا')
    return {'name': 'قطع القائمتين', 'note': '، '.join(parts)}

DEATHS_ALERT = {'name': 'وفيات الصناديق',
                'note': 'سنوات وفيات الشيوخ والتلاميذ في الصناديق من سجل الكتاب الموحد، وما لم يتحرر أثبت غير مذكورة'}

def numbering_alert(tk, iw, shamela, diff, plus):
    return {'name': 'ترقيم تراجم المزي والتقريب',
            'note': f'ترقيم تراجم المزي والتقريب عند التجميع الحي، ترجمة المزي {tk} وإسلام ويب {iw} والشاملة ص {shamela}، فالفرق مدخل التقريب ناقص الترجمة {diff}، وإسلام ويب يساوي الترجمة زائد {plus}، وكل الصفحات فتحت حيا عند التجميع'}

def build(spec):
    e = str(spec['entry'])
    sh = [member(n, s) for n, s in spec['shuyukh']]
    ta = [member(n, s) for n, s in spec['talamid']]
    chain_names = {spec['chain'][0], spec['chain'][1]}
    ksh, dsh = trim(sh, chain_names)
    kta, dta = trim(ta, chain_names)
    full_lists = {'shuyukh': sh, 'talamid': ta}
    alerts = [numbering_alert(spec['tk'], spec['iw'], spec['shamela'], spec['diff'], spec['plus']),
              lists_alert(len(sh), len(ta), len(ksh), len(kta), dsh, dta)]
    alerts += spec.get('alerts', [])
    alerts.append(DEATHS_ALERT)
    rec = {
        'entry': spec['entry'], 'n': None,
        'name': spec['name'], 'full': TAQ[e],
        'rank': spec['rank'], 'tabaqa': spec['tabaqa'],
        'birth': 'غير مذكورة', 'age': 'غير مذكورة',
        'death': spec['death'], 'city': spec['city'], 'kunya': spec['kunya'],
        'places': [], 'gauge': 0, 'hi': 1, 'aqran': [],
        'chain': [spec['chain'][0], spec['name'], spec['chain'][1]],
        'chain_title': f"سلسلة روايته عن {spec['chain'][0]} إلى {spec['chain'][1]}",
        'jarh': spec['jarh'], 'hadith': spec['hadith'],
        'alerts': alerts, 'shuyukh': ksh, 'talamid': kta,
    }
    return rec, full_lists

SPECS = []  # filled by chunk modules
