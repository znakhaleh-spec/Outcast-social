#!/usr/bin/env python3
"""study.py: read the channel's public view counts (free, no login), remember them in views.json and say which videos are hits.
A hit: at least 24 hours old, 500 views or more, and either 3 times the middle video or 1,000 views (so hits still count once most videos do well). YouTube's feed lists only the newest 15 videos, so older ones keep their last count."""
import json, os, statistics, sys, urllib.request, xml.etree.ElementTree as X
from datetime import datetime, timezone
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = D + '/views.json'; now = datetime.now(timezone.utc)
db = json.load(open(F)) if os.path.exists(F) else {}
log = {e['youtube'].rstrip('/').split('/')[-1]: e for e in json.load(open(D + '/log.json')) if e.get('youtube')}
N = {'a': 'http://www.w3.org/2005/Atom', 'y': 'http://www.youtube.com/xml/schemas/2015', 'm': 'http://search.yahoo.com/mrss/'}
for go in range(3):
    try: root = X.fromstring(urllib.request.urlopen('https://www.youtube.com/feeds/videos.xml?channel_id=UCg0by8lEIhhwyRSUtwaIukA', timeout=20).read()); break
    except Exception as e: err = e
else: sys.exit(f'could not read the channel: {err}. Use the last ranking in views.json.')
for e in root.findall('a:entry', N):
    i = e.find('y:videoId', N).text; st = e.find('.//m:statistics', N); r = e.find('.//m:starRating', N); v = db.setdefault(i, {'counts': []})
    v['title'] = e.find('a:title', N).text; v['published'] = e.find('a:published', N).text
    c = [now.strftime('%Y-%m-%dT%H:%MZ'), int(st.get('views')) if st is not None else 0, int(r.get('count')) if r is not None else 0]
    if v['counts'] and v['counts'][-1][0][:10] == c[0][:10]: v['counts'][-1] = c
    else: v['counts'].append(c)
age = lambda v: (now - datetime.fromisoformat(v['published'])).total_seconds() / 3600
old = [v['counts'][-1][1] for v in db.values() if age(v) >= 24]; mid = statistics.median(old) if old else 0; hits = 0
print(f'middle video: {mid:.0f} views')
for i, v in sorted(db.items(), key=lambda x: -x[1]['counts'][-1][1]):
    n, likes = v['counts'][-1][1:]; a = age(v); v['hit'] = a >= 24 and n >= 500 and (n >= 3 * mid or n >= 1000); hits += v['hit']; e = log.get(i, {})
    print(f"{'HIT ' if v['hit'] else 'new ' if a < 24 else '    '}{n:>7} views {likes:>4} likes {a / 24:5.1f} days  {v['title']}  [theme: {e.get('theme', '?')}]")
G = {}
for i, v in db.items():
    g = log.get(i, {}).get('genre')
    if g and age(v) >= 24 and v['counts'][-1][1] >= 50: G.setdefault(g, []).append(v['counts'][-1][1])   # under 50 = YouTube never showed it
print('GENRES (average of videos over a day old):')
for g, c in sorted(G.items(), key=lambda x: -sum(x[1]) / len(x[1])): print(f'  {sum(c) / len(c):6.0f}  {g}  {sorted(c, reverse=True)}')
json.dump(db, open(F, 'w'), indent=1, ensure_ascii=False); print('hits:', hits)
