#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-445 appendix into _7205 (batch 445 on the DELIVERED _7189 base).
Usage: python3 merge_445_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7205 from the DELIVERED _7189 pair in
goal files (14,198 pages) — batch 444 delivered 2026-12-09 by the serial
verification run (16 new 7174-7189; 1 covered; 0 deferred by name;
2 new breaks #518/#519; audit_batch444.md; md5s measured by this run from the files
on disk via pdfinfo + md5sum, before merging, and re-verified before merging:
cum 1ec0a88af05a179676f45c6f9e6eb267, phone 0e3bc0a4a9797ef5ef35de81564dfecb).
BASE IS THE _7189 PAIR **AS DELIVERED**:
expected md5s below — measured by this run from the files on disk
(2026-12-09 ~08:3x EET, before merging, pdfinfo + md5sum).
  cum   1ec0a88af05a179676f45c6f9e6eb267 (4,431,093,294 bytes, 14,198 pp)
  phone 0e3bc0a4a9797ef5ef35de81564dfecb (2,392,316,121 bytes, 14,198 pp)
Batch 445: 16 new narrators (7190-7205, sequential, NO vacant number);
4 covered (7077 نافع بن عبد الرحمن بن أبي نعيم القارئ <-1032;
7080 نافع بن عمر بن عبد الله بن جميل الجمحي <-1063;
7081 نافع بن مالك بن أبي عامر الأصبحي <-777;
7086 نافع مولى ابن عمر <-7);
1 deferred by name in range (#253: 7087 نافع مولى عامر بن سعد); active
deferrals 251 after 445 (next #254);
1 new break (#520, IW 7654 إحالة نافع ويقال رافع أبو غالب الباهلي الخياط
يأتي في الكنى -> أبو غالب في الكنى لم يكتب بعد; enters 445's notes first);
jarh/hadith/deaths counted by the coordinator at audit (7/5/4, 7/2/7, 1/0/15);
verified independently by this run (validate + scan + verify445 green,
audit_checks445 0 numbering violations; jarh/hadith mismatches adjudicated by
direct reads; assembly fixes FIX 2b/4/5/6/7/8/9 documented in audit_batch445.md).
- phone: merge on the HOME disk (phone output is ~2.4 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14230 pages with pdfinfo, then rename.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold the _7173 AND _7189 pairs; the _7189 base pair MUST
  NEVER be deleted before both merges complete (batch-402 lesson). If the
  test fails, free quota ONLY by permanently deleting the OLDEST GOAL pair
  WITH actual content EXCEPT the base _7189 (check du, not the list — many
  old trash entries are empty shells; per AGENTS.md batch 393: when headroom
  is ~0, TWO oldest pairs may be needed). NEVER delete the _7189 base pair;
  the _7173 pair may be deleted FIRST (it is the oldest pair with content,
  fully inside _7189 by construction). Delete only one pair at a time, with a
  re-test between.
  Delete stale .quota_test_* files first (they eat quota themselves). If the
  test fails before the PHONE merge after the cum merge, merge the phone on
  the available margin instead (phone alone needs ~2.5 GB, not 6.0 GB).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_445.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '1ec0a88af05a179676f45c6f9e6eb267',
    'phone': '0e3bc0a4a9797ef5ef35de81564dfecb',
}
# NOTE: _7189 md5s measured by this run from the delivered pair on disk
# (2026-12-09 ~03:0x EET, before merging); the script aborts on mismatch,
# so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7189.pdf')
    app = '/var/tmp/new32_cum_7205.pdf'
    final_name = 'rijal_isnad_cumulative_7205.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7205.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7189.pdf')
    app = '/var/tmp/new32_phone_7205.pdf'
    final_name = 'rijal_isnad_phone_7205.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14230  # 14198 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7189 PAIR - ABORT'
cmd = ['pdfunite', old, app, tmp_out]
r = subprocess.run(cmd, capture_output=True, text=True)
print('pdfunite rc:', r.returncode, r.stdout, r.stderr, flush=True)
assert r.returncode == 0, 'pdfunite failed'
info = subprocess.run(['pdfinfo', tmp_out], capture_output=True, text=True)
got = int(re.search(r'^Pages:\s+(\d+)', info.stdout, re.M).group(1))
print('merged pages (pdfinfo):', got, flush=True)
assert got == total, f'page mismatch {got} != {total}'
h = hashlib.md5()
with open(tmp_out, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
dest = os.path.join(gf, final_name)
shutil.move(tmp_out, dest)
print('MOVED to', dest, os.path.getsize(dest), 'bytes md5', h.hexdigest(), flush=True)
