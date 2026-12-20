# -*- coding: utf-8 -*-
"""Coordinator fix for batch 413 numbering-alert distance phrases.
RULE (coordinator, batch 413; precedent: 411 coordinator's correction
of part C, 6653 «قبل أربعة عشر» -> «قبل ثلاثة عشر» = 6390-6377):
«قبل» N = this entry - (first entry AFTER the break); «بعد» N =
(last entry BEFORE the break) - this entry; 0 = «قبل/بعد هذا المدخل
مباشرة». Parts A and D used mixed counts; 10 phrases are corrected
here (7 in A, 3 in D) in data/batch413.json AND
data/full_lists_archive/batch413_full.json together, with a
one-occurrence assertion per phrase per record per file.
Part A errors (all «قبل», counted to the entry BEFORE the break
instead of the entry AFTER it): 6677 #456 «قبل مدخل واحد» (0) ->
«قبل هذا المدخل مباشرة»; 6678 #456 «قبل مدخلين» (1) -> «قبل مدخل
واحد», #457 «قبل مدخل واحد» (0) -> «قبل هذا المدخل مباشرة»;
6679 #456 «قبل ستة» (5) -> «قبل خمسة», #457 «قبل خمسة» (4) ->
«قبل أربعة»; 6680 #456 «قبل سبعة» (6) -> «قبل ستة», #457 «قبل
ستة» (5) -> «قبل خمسة». Part D errors (all #460, counted to the
entry AFTER the break instead of the entry BEFORE it): 6689 «بعد
ثلاثة» (2) -> «بعد مدخلين»; 6690 «بعد مدخلين» (1) -> «بعد مدخل
واحد»; 6692 «قبل مدخل واحد» (0) -> «قبل هذا المدخل مباشرة».
Parts B and C are correct as written (verified arithmetically)."""
import json

FIXES = {
    6677: [("يقع قبل مدخل واحد بين المدخلين 6421 و6422",
             "يقع قبل هذا المدخل مباشرة بين المدخلين 6421 و6422")],
    6678: [("يقع قبل مدخلين بين المدخلين 6421 و6422",
             "يقع قبل مدخل واحد بين المدخلين 6421 و6422"),
           ("يقع قبل مدخل واحد بين المدخلين 6422 و6423",
             "يقع قبل هذا المدخل مباشرة بين المدخلين 6422 و6423")],
    6679: [("يقع قبل ستة مداخل بين المدخلين 6421 و6422",
             "يقع قبل خمسة مداخل بين المدخلين 6421 و6422"),
           ("يقع قبل خمسة مداخل بين المدخلين 6422 و6423",
             "يقع قبل أربعة مداخل بين المدخلين 6422 و6423")],
    6680: [("يقع قبل سبعة مداخل بين المدخلين 6421 و6422",
             "يقع قبل ستة مداخل بين المدخلين 6421 و6422"),
           ("يقع قبل ستة مداخل بين المدخلين 6422 و6423",
             "يقع قبل خمسة مداخل بين المدخلين 6422 و6423")],
    6689: [("يليه بعد ثلاثة مداخل بين المدخلين 6442 و6443",
             "يليه بعد مدخلين بين المدخلين 6442 و6443")],
    6690: [("يليه بعد مدخلين بين المدخلين 6442 و6443",
             "يليه بعد مدخل واحد بين المدخلين 6442 و6443")],
    6692: [("يقع قبل مدخل واحد بين المدخلين 6442 و6443",
             "يقع قبل هذا المدخل مباشرة بين المدخلين 6442 و6443")],
}

for path in ('data/batch413.json', 'data/full_lists_archive/batch413_full.json'):
    d = json.load(open(path, encoding='utf-8'))
    applied = 0
    for r in d:
        n = r['n']
        if n not in FIXES:
            continue
        note = r['alerts'][0]['note']
        assert r['alerts'][0]['name'] == 'ترقيم تراجم المزي والتقريب', (path, n)
        for old, new in FIXES[n]:
            assert note.count(old) == 1, (path, n, old, note.count(old))
            note = note.replace(old, new)
            applied += 1
        r['alerts'][0]['note'] = note
    json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(path, 'applied', applied, 'fixes')
print('FIX413 OK — 10 distance phrases corrected in both files')
