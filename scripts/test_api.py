import urllib.request
import urllib.error

urls = [
    'http://127.0.0.1:8000/api/v1/bookings/my/',
    'http://127.0.0.1:8000/api/v1/bookings/',
    'http://127.0.0.1:8000/api/v1/lsas/search/',
]

for url in urls:
    print('URL:', url)
    try:
        req = urllib.request.Request(url, method='GET')
        with urllib.request.urlopen(req, timeout=10) as resp:
            print('  status', resp.status)
            print('  body', resp.read()[:200])
    except urllib.error.HTTPError as e:
        print('  HTTPError', e.code)
        print('  body', e.read()[:200])
    except Exception as e:
        print('  ERROR', type(e).__name__, e)
