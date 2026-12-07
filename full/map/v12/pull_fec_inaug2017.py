import json, gzip, datetime, time
from fec import fec
TS = datetime.datetime.now().strftime('%Y%m%d_%H%M')
out = gzip.open(f'raw/fec_schedule_a_C00629584_{TS}.jsonl.gz', 'wt'); n = 0; last = {}
while True:
    d = fec('/schedules/schedule_a/', committee_id='C00629584', per_page=100, sort='-contribution_receipt_amount', **last)
    for r in d['results']:
        r['_pulled_at'] = datetime.datetime.now().astimezone().isoformat(); out.write(json.dumps(r) + '\n'); n += 1
    li = d['pagination'].get('last_indexes')
    if not d['results'] or not li: break
    last = li; time.sleep(0.5)
out.close(); print('rows', n)
