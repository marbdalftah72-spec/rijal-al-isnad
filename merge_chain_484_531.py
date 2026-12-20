#!/usr/bin/env python3
"""Sequential merge chain 484..531 (final). For each batch: refuse if a
parallel merge/target/tmp exists, run merge_driver_482plus.py, verify the
summary against pdfinfo on disk, append a closure paragraph to
PROGRESS.md, then immediately start the next batch. Stops honestly on
any failure, recording exactly what completed. Never touches _7669
(driver enforces), never deletes the running merge's base (driver
enforces). Usage: merge_chain_484_531.py [start_batch]"""
import os, sys, json, re, subprocess, time

ROOT = os.path.expanduser('~/workspace/rijal_isnad')
GF = os.path.expanduser('~/workspace/goals/goal/files')
PROGRESS = os.path.join(ROOT, 'PROGRESS.md')
start = int(sys.argv[1]) if len(sys.argv) > 1 else 484

def log(msg):
    print(f"[{time.strftime('%F %T UTC', time.gmtime())}] {msg}", flush=True)

def pages_of(p):
    info = subprocess.run(['pdfinfo', p], capture_output=True, text=True)
    return int(re.search(r'^Pages:\s+(\d+)', info.stdout, re.M).group(1))

def append_progress(text):
    with open(PROGRESS, 'a', encoding='utf-8') as fh:
        fh.write(text)

def goal_pairs():
    nums = sorted({int(m.group(1)) for f in os.listdir(GF)
                   for m in [re.match(r'rijal_isnad_(?:cumulative|phone)_(\d+)\.pdf$', f)] if m})
    return nums

for N in range(start, 532):
    data = json.load(open(os.path.join(ROOT, 'data', f'batch{N}.json')))
    nums = [r['n'] for r in data]
    first, last = nums[0], nums[-1]
    base_last = first - 1
    # parallel-work guard
    raw = subprocess.run(['pgrep', '-af', r'merge_driver_482plus|merge_[0-9]+_pdfunite|^pdfunite '],
                         capture_output=True, text=True).stdout
    # keep only real python/pdfunite processes, not shells mentioning the pattern
    others = '\n'.join(l for l in raw.splitlines()
                        if re.match(r'^\d+ (/\S+/)?(python3|pdfunite) ', l)).strip()
    if others:
        log(f'batch {N}: parallel merge process present, stopping chain:\n{others}')
        append_progress(f"\n## سلسلة الدمج — توقف عند {N} ({time.strftime('%F %H:%M UTC', time.gmtime())})\n"
                        f"- وُجد عمل دمج متوازٍ جارٍ قبل بدء {N} فلم تُلمس ملفاتها؛ الدمج مغلق حتى {N-1}، والتشغيل التالي يتحقق ويكمل من {N}.\n")
        sys.exit(2)
    targets = [os.path.join(GF, f'rijal_isnad_{k}_{last}.pdf{suf}')
               for k in ('cumulative', 'phone') for suf in ('', '.tmp.pdf')]
    existing = [t for t in targets if os.path.exists(t)]
    if existing:
        log(f'batch {N}: target/tmp already exists {existing}, stopping chain')
        append_progress(f"\n## سلسلة الدمج — توقف عند {N} ({time.strftime('%F %H:%M UTC', time.gmtime())})\n"
                        f"- وُجد هدف/مؤقت موجود سلفًا للدفعة {N} ({', '.join(os.path.basename(e) for e in existing)}) فلم يُلمس؛ "
                        f"الدمج مغلق حتى {N-1} على الأقل، والتشغيل التالي يتحقق من اكتمال {N} أو يكملها.\n")
        sys.exit(2)
    log(f'batch {N}: narrators {first}-{last} ({len(nums)}), base _{base_last} — driver start')
    with open(f'/tmp/merge{N}.log', 'w') as lf:
        r = subprocess.run([sys.executable, os.path.join(ROOT, 'merge_driver_482plus.py'), str(N)],
                           cwd=ROOT, stdout=lf, stderr=subprocess.STDOUT)
    if r.returncode != 0:
        tail = open(f'/tmp/merge{N}.log', encoding='utf-8', errors='replace').read()[-1500:]
        cum_done = os.path.exists(targets[0]); phone_done = os.path.exists(targets[2])
        log(f'batch {N}: DRIVER FAILED rc={r.returncode} cum_done={cum_done} phone_done={phone_done}')
        append_progress(f"\n## سلسلة الدمج — فشل عند {N} ({time.strftime('%F %H:%M UTC', time.gmtime())})\n"
                        f"- فشل سائق دمج {N} (rc={r.returncode})؛ التراكمي _{last} {'مكتمل على القرص' if cum_done else 'غير مكتمل'} "
                        f"والهاتف {'مكتمل' if phone_done else 'غير مكتمل'}؛ لا ادعاء إغلاق. ذيل السجل /tmp/merge{N}.log:\n```\n{tail}\n```\n"
                        f"- الدمج مغلق حتى {N-1}؛ التشغيل التالي يشخّص ويصلح ويكمل {N} ثم ما بعدها.\n")
        sys.exit(1)
    summary = json.load(open(f'/tmp/merge_summary_{N}.json'))
    cum_p = os.path.join(GF, f'rijal_isnad_cumulative_{last}.pdf')
    phone_p = os.path.join(GF, f'rijal_isnad_phone_{last}.pdf')
    total = summary['total_pages']
    assert pages_of(cum_p) == total and pages_of(phone_p) == total
    assert os.path.getsize(cum_p) == summary['cum']['bytes']
    assert os.path.getsize(phone_p) == summary['phone']['bytes']
    narrators = total // 2
    deleted = summary.get('deleted') or []
    del_txt = ('؛ حُذف عند فشل اختبار الحصة أقدم زوج داخل القاعدة: ' +
               '، '.join(f"{d['file']} ({d['bytes']:,} بايتًا)" for d in deleted)) if deleted else \
              '؛ نجح اختبارا الحصة 6,442,450,944 بايتًا بلا حذف'
    pairs = goal_pairs()
    eet = time.strftime('%F ~%H:%M EET', time.gmtime(time.time() + 2 * 3600))
    final = ' وهي الأخيرة' if N == 531 else ''
    append_progress(
        f"\n## الدفعة {N} — مغلقة{final} ({eet}؛ سلسلة دمج آلية في هذا التشغيل)\n"
        f"- **{N} مغلقة:** {len(nums)} جديدًا {first}–{last} على قاعدة _{base_last}{del_txt}. "
        f"**الزوج الحي _{last}:** {total:,} صفحة للملفين (pdfinfo)؛ "
        f"التراكمي {summary['cum']['bytes']:,} بايتًا / md5 {summary['cum']['md5']}؛ "
        f"الهاتف {summary['phone']['bytes']:,} / md5 {summary['phone']['md5']}. "
        f"العينات مصيّرة في /tmp/samples{N} (ص {summary['samples']['pages'][0]:,} خريطة {summary['samples']['narrators'][0]} "
        f"و{summary['samples']['pages'][1]:,} خريطة {summary['samples']['narrators'][1]} "
        f"و{summary['samples']['pages'][2]:,} تفاصيل {summary['samples']['narrators'][2]}). "
        f"**إغلاق {N}: {total:,} صفحة / {narrators:,} راويًا، آخر رقم {last}.** "
        f"ملفات الهدف تحوي أزواج {' و'.join('_' + str(p) for p in pairs)}.\n"
        + (f"- **الحالة:** اكتمل دمج الكتاب كله حتى الدفعة 531 الأخيرة؛ الزوج الحي النهائي _{last} "
           f"({total:,} صفحة / {narrators:,} راويًا). زوج _7669 لعمال الرفع لم يُلمس.\n" if N == 531 else
           f"- **الحالة:** التجميع والتدقيق مكتملان حتى 531 الأخيرة (آخر راوٍ 8575، لا دفعة 532)؛ "
           f"الدمج مغلق حتى {N} والزوج الحي _{last}، وإغلاق {N+1} يليه تباعًا في نفس السلسلة حتى 531. "
           f"زوج _7669 لعمال الرفع لا يُلمس أبدًا؛ قاعدة الدمج الجاري لا تُحذف قبل اكتمال الدمجين.\n"))
    log(f'batch {N} CLOSED: _{last} {total}pp cum {summary["cum"]["bytes"]} md5 {summary["cum"]["md5"]} '
        f'phone {summary["phone"]["bytes"]} md5 {summary["phone"]["md5"]}')

log('CHAIN COMPLETE through 531')
