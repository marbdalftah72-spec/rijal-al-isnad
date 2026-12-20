#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Correct 5212 al-Qasim status to THABIT (reversing fix_batch321.py step 4).
Live re-read of IW 4876 (tarjama 3840, 2026-12-04 19:52 UTC) by the
coordinator: «عن : القاسم مولى عبد الرحمن (مد) أن النبي صلى الله عليه
وسلم أوصى رجلا عشرا... روى له أبو داود في المراسيل هذا الحديث الواحد».
The isnad is Uthman <- al-Qasim <- the Prophet: the mursal gap is
between al-Qasim (a Tabi'i) and the Prophet (no Companion), which is
why the hadith sits in Abu Dawud's al-Marasil. The link
Uthman <- al-Qasim is a plain unqualified «عن» — the sama' is thabit,
as the alert itself always said («وسماعه من القاسم ثابت»). Setting the
box status to mursal (fix_batch321.py step 4, on the bare phrase
«في المراسيل») misapplied the hadith's mursal quality to the wrong
link. The parallel run's second verification caught this; the
coordinator confirmed it live and reverts it here. After this, the
in-box mursal in the batch is exactly one: Umar ibn al-Khattab,
shaykh of 5210. Sets 'thabit' in BOTH files (trimmed + archive).
Idempotent.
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
                    b['status'] = 'thabit'
for label, recs in (('trimmed', trimmed), ('archive', archive)):
    inbox = []
    for r in recs:
        tnames = {b['name'] for b in r['shuyukh'] + r['talamid']}
        for x in r['shuyukh'] + r['talamid']:
            if x['status'] == 'mursal':
                assert x['name'] in tnames, (label, r['n'], x)
                inbox.append((r['n'], x['name']))
    print(label, 'in-box mursal:', inbox)
    assert inbox == [(5210, 'عمر بن الخطاب')], label
json.dump(trimmed, open(tp, 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(archive, open(ap, 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('correct_5212_thabit.py: 5212 al-Qasim -> thabit in both files')
