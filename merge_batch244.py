#!/usr/bin/env python3
"""Merge batch 244 parts into data/batch244.json + full-lists archive.
Parts: A (3970-3973), B (3974-3976), B2 (3977), C2 (3978-3981), D2 (3982-3985).
Coordinator merge fixes applied here:
 1) 3974 rank «صدوق» -> «صدوق يهم» (literal Taqrib wording).
 2) 3974 القطع alert expanded to name every dropped shaykh/talmid by name
    (researcher wrote only «مذكورون في ملف المسقطين»).
 3) 3984 alert «فأثبت mursal» -> «فأثبت مرسلًا» (Latin word in a visible field).
 4) Full lists rebuilt: B/B2 _full files equal the trimmed lists, so dropped
    names (from _trim_dropped) are appended with status thabit (except the
    wijada «كتاب عمر بن عبد العزيز» -> mursal) and death «غير مذكورة»;
    C2/D2 _full files are genuinely full and are used as-is (dedupe by name).
Archive: data/full_lists_archive/batch244_full.json (same objects, lists
reduced to name+status only, as in batch243_full.json).
"""
import json, copy, re, sys

ROOT = '/home/hatch/workspace/rijal_isnad'
PARTS = ['A', 'B', 'B2', 'C2', 'D2']

def load(p):
    return json.load(open(f'{ROOT}/data/batch244_part{p}.json', encoding='utf-8'))

def load_full(p):
    return json.load(open(f'{ROOT}/data/batch244_part{p}_full.json', encoding='utf-8'))

def load_trim(p):
    try:
        return json.load(open(f'{ROOT}/data/batch244_part{p}_trim_dropped.json', encoding='utf-8'))
    except FileNotFoundError:
        return []

def dropped_by_kind(trim, n):
    """Return {shuyukh:[names], talamid:[names]} for narrator n."""
    out = {'shuyukh': [], 'talamid': []}
    if isinstance(trim, dict):
        d = trim.get('dropped', trim)
        ent = d.get(str(n), d.get(n, {}))
        if isinstance(ent, dict):
            out['shuyukh'] = ent.get('shuyukh', [])
            out['talamid'] = ent.get('talamid', [])
        elif isinstance(ent, list):
            # unknown split; caller handles via _full comparison
            out['shuyukh'] = ent
    elif isinstance(trim, list):
        out['shuyukh'] = trim  # flat list; split resolved against _full below
    return out

def full_lists(part_full_narr, trim, n):
    """Full shuyukh/talamid (dicts with name/death/status) for one narrator."""
    fs = part_full_narr.get('shuyukh_full', part_full_narr.get('shuyukh', []))
    ft = part_full_narr.get('talamid_full', part_full_narr.get('talamid', []))
    fs = [dict(x) for x in fs]
    ft = [dict(x) for x in ft]
    drop = dropped_by_kind(trim, n)
    # flat-list trim files (D2): one list for the whole part, belonging to the
    # narrator(s) with cuts; dropped names are already inside _full lists.
    # Assign by membership in this narrator's _full lists, and assert every
    # trim name belongs to exactly one narrator's full lists (checked by caller).
    if isinstance(trim, list) and trim:
        return fs, ft
    for kind, lst in (('shuyukh', fs), ('talamid', ft)):
        have = {x['name'] for x in lst}
        for nm in drop[kind]:
            if nm not in have:
                status = 'mursal' if nm.startswith('كتاب ') else 'thabit'
                lst.append({'name': nm, 'death': 'غير مذكورة', 'status': status})
    return fs, ft

trimmed, full = [], []
flat_trim_names = []  # (part, [names]) for flat-list trim files, verified below
for p in PARTS:
    part = load(p)
    pf = load_full(p)
    trim = load_trim(p)
    pf_by_n = {x['n']: x for x in pf}
    if isinstance(trim, list) and trim:
        flat_trim_names.append((p, trim))
    for r in part:
        n = r['n']
        assert n in pf_by_n, (p, n, 'missing from _full file')
        r = copy.deepcopy(r)
        # --- coordinator merge fixes ---
        if n == 3974:
            assert r['rank'] == 'صدوق', r['rank']
            r['rank'] = 'صدوق يهم'
            drop = dropped_by_kind(trim, n)
            sh = '، '.join(drop['shuyukh'])
            ta = '، '.join(drop['talamid'])
            for a in r['alerts']:
                if a['name'] == 'القطع':
                    a['note'] = (f"اثنا عشر شيخا شخصا مع روايته عن كتاب عمر بن عبد العزيز وثمانية عشر تلميذا "
                                 f"فقطع إلى ستة وستة بالأشهر أولا، والمسقطون من الشيوخ وهم {sh}، ومن التلاميذ وهم {ta}، "
                                 f"وروايته عن كتاب عمر بن عبد العزيز وجادة لا شخص فلم توضع في صندوق وأثبتت في القائمة الكاملة مرسلة")
        if n == 3984:
            for a in r['alerts']:
                if 'mursal' in a.get('note', ''):
                    a['note'] = a['note'].replace('فأثبت mursal', 'فأثبت مرسلًا')
        trimmed.append(r)
        fr = copy.deepcopy(r)
        fs, ft = full_lists(pf_by_n[n], trim, n)
        fr['shuyukh'] = [{'name': x['name'], 'status': x['status']} for x in fs]
        fr['talamid'] = [{'name': x['name'], 'status': x['status']} for x in ft]
        full.append(fr)

trimmed.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
assert [r['n'] for r in trimmed] == list(range(3970, 3986)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(3970, 3986))
# flat-list trim files: every dropped name must live in exactly one narrator's full lists
all_full_names = {}
for f in full:
    for x in f['shuyukh'] + f['talamid']:
        all_full_names.setdefault(x['name'], []).append(f['n'])
for p, names in flat_trim_names:
    for nm in names:
        assert nm in all_full_names, (p, 'flat-trim name in no full list:', nm)
# chain members / non-thabit must survive in trimmed boxes
for t, f in zip(trimmed, full):
    boxes = {x['name'] for x in t['shuyukh'] + t['talamid']} | {t['name']}
    for x in f['shuyukh'] + f['talamid']:
        if x['status'] != 'thabit' and not x['name'].startswith('كتاب '):
            assert x['name'] in boxes, (t['n'], 'dropped non-thabit', x)
    full_boxes = {x['name'] for x in f['shuyukh'] + f['talamid']} | {t['name']}
    for c in t['chain']:
        if c in full_boxes:
            assert c in boxes, (t['n'], 'chain member dropped', c)
json.dump(trimmed, open(f'{ROOT}/data/batch244.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{ROOT}/data/full_lists_archive/batch244_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
print(f'merged 16 narrators 3970-3985; full relations {nf}; trimmed {nt}; dropped {nf-nt}')
for t, f in zip(trimmed, full):
    print(f"  {t['n']} {t['name']}: full {len(f['shuyukh'])}/{len(f['talamid'])} trimmed {len(t['shuyukh'])}/{len(t['talamid'])}")
print('MERGE244 OK')
