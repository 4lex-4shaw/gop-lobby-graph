#!/usr/bin/env python3
"""Tiny FEC API helper. Reads the key from /home/box/secrets/fec_api_key; never prints it."""
import json, sys, time, urllib.parse, urllib.request
KEY = open('/home/box/secrets/fec_api_key').read().strip()
BASE = 'https://api.open.fec.gov/v1/'

def get(path, params, tries=8):
    q = dict(params); q['api_key'] = KEY
    url = BASE + path + '?' + urllib.parse.urlencode(q, doseq=True)
    for t in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'gop-lobby-graph/1.0'}), timeout=60) as r:
                return json.load(r)
        except Exception as e:
            msg = str(e).replace(KEY, 'REDACTED')
            if t == tries - 1:
                raise RuntimeError(msg)
            time.sleep(90 if '429' in msg else 3 * (t + 1))

def pages(path, params, max_pages=200):
    """Keyset pagination for schedule_a / schedule_b."""
    p = dict(params); p.setdefault('per_page', 100)
    n = 0
    while n < max_pages:
        d = get(path, p)
        res = d.get('results', [])
        for r in res:
            yield r
        li = d.get('pagination', {}).get('last_indexes')
        if not res or not li:
            return
        p.update(li)
        n += 1
        time.sleep(1.5)
