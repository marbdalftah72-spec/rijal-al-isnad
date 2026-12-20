"""Splice the fixed 3843/3850 pages into the phone _3857 PDF (retry).
Assigns each replacement page into the target PDF immediately while its
source Pdf is still open (pikepdf copies on assignment)."""
import os, pikepdf
goal = os.path.expanduser('~/workspace/goals/goal/files')
src = os.path.join(goal, 'rijal_isnad_phone_3857.pdf')
tmp = '/var/tmp/rijal_isnad_phone_3857.pdf'
repl = {7525: '/var/tmp/splice236p_7525.pdf', 7526: '/var/tmp/splice236p_7526.pdf',
        7539: '/var/tmp/splice236p_7539.pdf', 7540: '/var/tmp/splice236p_7540.pdf'}
pdf = pikepdf.open(src)
print('pages:', len(pdf.pages), flush=True)
assert len(pdf.pages) == 7554
for pg, f in repl.items():
    new = pikepdf.open(f)
    assert len(new.pages) == 1
    pdf.pages[pg - 1] = new.pages[0]
    new.close()
    print('replaced page', pg, flush=True)
pdf.save(tmp)
pdf.close()
chk = pikepdf.open(tmp)
print('spliced pages:', len(chk.pages), flush=True)
assert len(chk.pages) == 7554
chk.close()
print('DONE splice phone ->', tmp, flush=True)
