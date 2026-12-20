#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Repair the single field the parallel scheduled run reverted.
At 19:33 UTC a parallel run overwrote data/batch321.json (19:16, the
coordinator's fix-up output) with its own version: every fix-up
correction survived except 5212's al-Qasim status, which it set back
to 'thabit' (its build never knew the mursal correction — it is not
in steer 1). The archive (19:16) was untouched and still has
'mursal'. This script restores 'mursal' in the trimmed file only,
then asserts the in-box mursal pair is exactly (5210 Umar, 5212
al-Qasim) in BOTH files. Run once; idempotent.
"""
import json, os
root = os.path.expanduser('~/workspace/rijal_isnad')
tp = os.path.join(root, 'data', 'batch321.json')
ap = os.path.join(root, 'data', 'full_lists_archive', 'batch321_full.json')
trimmed = json.load(open(tp, encoding='utf-8'))
archive = json.load(open(ap, encoding='utf-8'))
for rec in (trimmed, archive):
    for r in rec:
        if r['n'] == 5212:
            for b in r['shuyukh']:
                if b['name'] == 'القاسم مولى عبد الرحمن':
                    b['status'] = 'mursal'
for label, recs in (('trimmed', trimmed), ('archive', archive)):
    inbox = []
    for r in recs:
        tnames = {b['name'] for b in r['shuyukh'] + r['talamid']}
        for x in r['shuyukh'] + r['talamid']:
            if x['status'] == 'mursal':
                assert x['name'] in tnames, (label, r['n'], x)
                inbox.append((r['n'], x['name']))
    print(label, 'in-box mursal:', inbox)
    assert inbox == [(5210, 'عمر بن الخطاب'),
                     (5212, 'القاسم مولى عبد الرحمن')], label
json.dump(trimmed, open(tp, 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(archive, open(ap, 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('repair_5212_status.py: 5212 al-Qasim -> mursal in both files')
