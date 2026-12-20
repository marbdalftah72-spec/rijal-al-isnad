#!/usr/bin/env python3
"""Runner: build specs (chunk given as argv) and merge into the candidate file.
Saves via .tmp + os.replace. Prints a review summary of trims and box deaths."""
import json, os, sys, importlib
sys.path.insert(0, os.path.expanduser('~/workspace/rijal_isnad'))
import build_records_5275 as B

BASE = os.path.expanduser('~/workspace/rijal_isnad')
CAND = os.path.join(BASE, 'data/ahead_candidates/cand_5275_5306.json')

def main(chunk_mod):
    mod = importlib.import_module(chunk_mod)
    cand = json.load(open(CAND))
    done = {r['entry'] for r in cand['records']}
    for spec in mod.SPECS:
        if spec['entry'] in done:
            print(f"SKIP {spec['entry']} already built")
            continue
        rec, full_lists = B.build(spec)
        cand['records'].append(rec)
        cand['full_lists'][str(spec['entry'])] = full_lists
        cand['excluded_pending_iw'] = [x for x in cand['excluded_pending_iw'] if x['entry'] != spec['entry']]
        # review print
        print(f"=== {spec['entry']} {spec['name']}")
        print(f"  shuyukh {len(full_lists['shuyukh'])}->{len(rec['shuyukh'])}: "
              + ' | '.join(f"{m['name']}({m['death']},{m['status']})" for m in rec['shuyukh']))
        print(f"  talamid {len(full_lists['talamid'])}->{len(rec['talamid'])}: "
              + ' | '.join(f"{m['name']}({m['death']},{m['status']})" for m in rec['talamid']))
        print(f"  chain: {rec['chain']}")
        for a in rec['alerts']:
            if a['name'] in ('قطع القائمتين',):
                print(f"  TRIM: {a['note']}")
    cand['records'].sort(key=lambda r: r['entry'])
    tmp = CAND + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(cand, f, ensure_ascii=False, indent=1)
    os.replace(tmp, CAND)
    print(f"SAVED: records={len(cand['records'])}, excluded={len(cand['excluded_pending_iw'])}, full_lists={len(cand['full_lists'])}")

if __name__ == '__main__':
    main(sys.argv[1])
