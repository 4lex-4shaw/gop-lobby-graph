import json, urllib.request, urllib.parse, time, sys
KEY = open('/home/box/secrets/fec_api_key').read().strip()
def fec(path, **params):
    params['api_key'] = KEY
    url = 'https://api.open.fec.gov/v1' + path + '?' + urllib.parse.urlencode(params, doseq=True)
    for i in range(6):
        try:
            return json.load(urllib.request.urlopen(url, timeout=90))
        except Exception as e:
            print('retry', path, str(e).replace(KEY, 'REDACTED'), file=sys.stderr); time.sleep(5 * (i + 1))
    raise SystemExit('fail ' + path)
