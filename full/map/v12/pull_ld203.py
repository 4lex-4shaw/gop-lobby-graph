#!/usr/bin/env python3
"""Pull LD-203 contribution filings whose payee/honoree mention Trump-controlled vehicles (append-only raw pulls)."""
import json, sys, time, urllib.request, urllib.parse, gzip, datetime
TS = datetime.datetime.now().strftime('%Y%m%d_%H%M')
def get(url):
    for i in range(6):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={'Accept': 'application/json'}), timeout=60)
            return json.load(r)
        except Exception as e:
            print('retry', url, e, file=sys.stderr); time.sleep(10 * (i + 1))
    raise SystemExit('fail ' + url)
QUERIES = [('contribution_payee', t) for t in ['trump', 'freedom 250', 'freedom250', 'national mall', 'board of peace', 'kennedy center', 'america250', 'america 250', 'semiquincentennial', 'inaugural', 'national park foundation', 'ballroom', 'white house historical', 'library foundation', 'save america', 'never surrender', 'maga']] + [('contribution_honoree', t) for t in ['trump', 'melania', 'vance']]
years = range(2016, 2027)
out = gzip.open(f'raw/ld203_trump_vehicles_{TS}.jsonl.gz', 'wt'); seen = set(); n = 0
for f, t in QUERIES:
    for y in years:
        url = f'https://lda.gov/api/v1/contributions/?{f}={urllib.parse.quote(t)}&filing_year={y}&page_size=25'
        c = 0
        while url:
            d = get(url)
            for r in d['results']:
                c += 1
                if r['filing_uuid'] in seen: continue
                seen.add(r['filing_uuid']); r['_query'] = [f, t, y]; r['_pulled_at'] = datetime.datetime.now().astimezone().isoformat()
                out.write(json.dumps(r) + '\n'); n += 1
            url = d.get('next'); time.sleep(1.1)
        print(f, t, y, c, flush=True)
out.close(); print('filings', n)
