"""yt.py check | upload <date-slot>: posts one finished town video with YouTube's own API (free, 100 uploads a day).
Keys come only from GitHub's encrypted secrets and are never printed. Never uploads the same title twice."""
import json, os, sys, re, time, html, urllib.request as U, urllib.parse as P, urllib.error
CH = 'UCg0by8lEIhhwyRSUtwaIukA'  # Crazy Town Creations
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def call(url, data=None, head={}, method=None, t=120):
    try:
        with U.urlopen(U.Request(url, data=data, headers=head, method=method), timeout=t) as r: return r.status, dict(r.headers), r.read()
    except urllib.error.HTTPError as e: return e.code, dict(e.headers), e.read()
def reason(b):
    try: d = json.loads(b); e = d.get('error'); return (e if isinstance(e, str) else e.get('message', '')) + ' ' + str(d.get('error_description', ''))
    except Exception: return 'no readable reason'
def token():
    miss = [k for k in ('YT_CLIENT_ID', 'YT_CLIENT_SECRET', 'YT_REFRESH_TOKEN') if not os.environ.get(k, '').strip()]
    if miss: sys.exit('MISSING SECRETS: ' + ', '.join(miss))
    c, _, b = call('https://oauth2.googleapis.com/token', P.urlencode(dict(client_id=os.environ['YT_CLIENT_ID'].strip(), client_secret=os.environ['YT_CLIENT_SECRET'].strip(), refresh_token=os.environ['YT_REFRESH_TOKEN'].strip(), grant_type='refresh_token')).encode())
    if c != 200: sys.exit(f'SIGN-IN FAILED {c}: {reason(b)}')
    return json.loads(b)['access_token']
def api(path, tk):
    c, _, b = call('https://www.googleapis.com/youtube/v3/' + path, head={'Authorization': 'Bearer ' + tk})
    if c != 200: sys.exit(f'YOUTUBE SAID {c}: {reason(b)}')
    return json.loads(b)
def channel(tk):
    it = api('channels?part=snippet,contentDetails&mine=true', tk).get('items') or []
    if not it or it[0]['id'] != CH: sys.exit('WRONG CHANNEL: signed in to ' + (it[0]['snippet']['title'] if it else 'an account with no channel'))
    return it[0]['contentDetails']['relatedPlaylists']['uploads']
def recent(tk, pl): return {html.unescape(x['snippet']['title']).strip(): x['snippet']['resourceId']['videoId'] for x in api('playlistItems?part=snippet&maxResults=50&playlistId=' + pl, tk).get('items', [])}
def story(n):
    if not re.fullmatch(r'\d{4}-\d\d-\d\d-[abc]', n): sys.exit('BAD NAME')
    s = json.load(open(f'{R}/stories/{n}.json')); v = f'{R}/videos/{n}.mp4'
    if os.path.getsize(v) < 1e6: sys.exit('VIDEO TOO SMALL')
    assert len(s['title']) <= 100 and '<' not in s['title'] + s['description']
    return s, v
def main(a):
    if a[0] == 'check':
        tk = token(); channel(tk); print('READY: signed in to the right channel'); return
    s, v = story(a[1]); tk = token(); pl = channel(tk); old = recent(tk, pl).get(s['title'].strip())
    if old: print('ALREADY THERE https://www.youtube.com/shorts/' + old); return
    body = json.dumps(dict(snippet=dict(title=s['title'], description=s['description'], tags=s['tags'], categoryId='1', defaultLanguage='en', defaultAudioLanguage='en'), status=dict(privacyStatus='public', selfDeclaredMadeForKids=False))).encode(); size = os.path.getsize(v)
    c, h, b = call('https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status', body, {'Authorization': 'Bearer ' + tk, 'Content-Type': 'application/json; charset=UTF-8', 'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(size)})
    if c != 200: sys.exit(f'UPLOAD REFUSED {c}: {reason(b)}')
    url = {k.lower(): x for k, x in h.items()}['location']; data = open(v, 'rb').read(); pos = 0
    for t in range(6):   # same upload session every time, so a retry can never make a second video
        try: c, h, b = call(url, data[pos:], {'Content-Type': 'video/mp4', 'Content-Range': f'bytes {pos}-{size - 1}/{size}'}, 'PUT', 600)
        except Exception: c = 0
        if c in (200, 201): break
        if 400 <= c < 500: sys.exit(f'UPLOAD FAILED {c}: {reason(b)}')
        time.sleep(5 * (t + 1))
        try: c, h, b = call(url, b'', {'Content-Range': f'bytes */{size}'}, 'PUT')
        except Exception: continue
        if c in (200, 201): break
        m = re.search(r'-(\d+)$', {k.lower(): x for k, x in h.items()}.get('range', '')); pos = int(m.group(1)) + 1 if c == 308 and m else 0
    else: sys.exit('UPLOAD UNCLEAR: look at the channel before trying again')
    r = json.loads(b); print('UPLOADED https://www.youtube.com/shorts/' + r['id'], r['status']['privacyStatus'])
if __name__ == '__main__': main(sys.argv[1:])
