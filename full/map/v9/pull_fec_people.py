#!/usr/bin/env python3
"""Append-only pull of FEC Schedule A/B rows for Susan (Susie) Wiles and Fabrizio. Raw JSONL per query, timestamped."""
import sys, json, datetime
sys.path.insert(0, '.')
import fecq
now = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
CYC = list(range(2010, 2028, 2))
out = {}
def run(tag, path, base, cycles=CYC):
    rows = []
    for c in cycles:
        p = dict(base); p['two_year_transaction_period'] = c
        n = 0
        for r in fecq.pages(path, p):
            r['_pulled_at'] = now; rows.append(r); n += 1
        print(tag, c, n, flush=True)
    fn = f"raw/fec_{tag}_{now.replace(':','')}.jsonl"
    with open(fn, 'w') as f:
        for r in rows:
            f.write(json.dumps(r) + '\n')
    print('wrote', fn, len(rows))
which = sys.argv[1]
if which == 'fab_b':
    run('schedB_FABRIZIO', 'schedules/schedule_b/', {'recipient_name': 'FABRIZIO', 'sort': '-disbursement_date'})
elif which == 'wiles_a':
    run('schedA_WILES_SUSAN', 'schedules/schedule_a/', {'contributor_name': 'WILES, SUSAN', 'sort': '-contribution_receipt_date'})
elif which == 'wiles_b':
    run('schedB_WILES', 'schedules/schedule_b/', {'recipient_name': 'WILES', 'sort': '-disbursement_date'})
elif which == 'fab_a2':
    run('schedA_FABRIZIO_TONY2', 'schedules/schedule_a/', {'contributor_name': 'FABRIZIO, TONY', 'sort': '-contribution_receipt_date'})
elif which == 'fab_a':
    run('schedA_FABRIZIO_TONY', 'schedules/schedule_a/', {'contributor_name': 'FABRIZIO, ANTHONY', 'sort': '-contribution_receipt_date'})
