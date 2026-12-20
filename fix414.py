#!/usr/bin/env python3
"""Coordinator corrections for batch 414 (after my own full-field reads
of all 16 live IW bodies + live Taqrib texts, before rendering):

FIX 1 — 6694 (Malik ibn 'Umayr al-Hanafi): the Prophet's relation is
MURSAL, not thabit. Live body IW 6968 (TK 5747): «روى عن : النبي صلى
الله عليه وسلم مرسلا». Part A's own notes (§3) and its «مخضرم أدرك
الجاهلية» alert state this explicitly («فلم يصح له سماع»), but the
`e()` helper hardcoded status 'thabit' and the draft recorded the
Prophet as thabit in both `shuyukh` and `shuyukh_full`. Fix: `e()`
takes an optional status, and the two 6694 occurrences become mursal.
6695/6701/6703/6705 (Companions, direct narration) stay thabit.

FIX 2 — 6708 numbering note (break #463, IW 6992): the note asserted
«هدفه ثمامة بن عبد الله بن أنس تقدم في موضعه». Live body IW 6992:
the wahm is the false lineage «عبد الله بن المثنى بن ثمامة» — «وذلك
وهم ليس في نسبه ثمامة، إنما ثمامة عمه وهو معروف مشهور، وقد تقدم في
موضعه على الصواب». The correct reading is «عبد الله بن المثنى عن
عمه ثمامة»; the break's covered target is adjudicated by the 415
survey, so the 414 note must not pre-decide it as Thumama. Fix: the
sentence becomes «والصواب عبد الله بن المثنى عن عمه ثمامة».

Both fixes are applied to the part build scripts (regenerated via the
scripts themselves) and then re-assembled; the audit records them.
"""
import re

root = '/home/hatch/workspace/rijal_isnad'

# ---- FIX 1: part A build script ----
p = f'{root}/tmp/414/A/build_draft.py'
s = open(p, encoding='utf-8').read()
old_e = 'def e(name, death):\n    return {"name": name, "death": death, "status": T}'
new_e = 'def e(name, death, status=T):\n    return {"name": name, "death": death, "status": status}'
assert s.count(old_e) == 1
s = s.replace(old_e, new_e)
# scope to the 6694 record block only (between "n": 6694 and "n": 6695)
i6694 = s.index('"n": 6694')
i6695 = s.index('"n": 6695')
blk = s[i6694:i6695]
old_prophet = 'e("النبي محمد", "ت 11 هـ")'
assert blk.count(old_prophet) == 2, blk.count(old_prophet)
blk = blk.replace(old_prophet, 'e("النبي محمد", "ت 11 هـ", "mursal")')
s = s[:i6694] + blk + s[i6695:]
old_doc = "Statuses all thabit: no sama' dispute in any of the four live bodies."
assert s.count(old_doc) == 1
s = s.replace(old_doc, "Statuses: all thabit EXCEPT 6694's Prophet (mursal — live body IW 6968 says «مرسلا»; coordinator fix 414/1).")
open(p, 'w', encoding='utf-8').write(s)
print('part A build script patched (FIX 1)')

# ---- FIX 2: part D build script ----
p = f'{root}/tmp/414/D/build_draft.py'
s = open(p, encoding='utf-8').read()
old_t = 'وهم المثنى بن ثمامة هدفه ثمامة بن عبد الله بن أنس تقدم في موضعه'
new_t = 'وهم المثنى بن ثمامة والصواب عبد الله بن المثنى عن عمه ثمامة'
assert s.count(old_t) == 1, s.count(old_t)
s = s.replace(old_t, new_t)
open(p, 'w', encoding='utf-8').write(s)
print('part D build script patched (FIX 2)')
print('FIX414 OK — now re-run build_draft A + D, then assemble414.py')
