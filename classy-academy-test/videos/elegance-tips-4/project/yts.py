"""YouTube search scrape (no API): python3 yts.py OUT.json "query" ... ; two orders per query (relevance, view count)."""
import sys, json, re, time, urllib.request, urllib.parse
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
def get(q, sp):
    u = 'https://www.youtube.com/results?' + urllib.parse.urlencode({'search_query': q, **({'sp': sp} if sp else {})})
    h = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA, 'Accept-Language': 'en-US,en;q=0.9'}), timeout=30).read().decode()
    m = re.search(r'var ytInitialData = (\{.*?\});</script>', h)
    return json.loads(m.group(1)) if m else {}
def walk(o):
    if isinstance(o, dict):
        if 'videoRenderer' in o: yield o['videoRenderer']
        for v in o.values(): yield from walk(v)
    elif isinstance(o, list):
        for v in o: yield from walk(v)
def num(s):
    s = (s or '').replace(',', '').split(' ')[0]
    try: return int(s)
    except: return None
import os
SPS = tuple(os.environ['SPS'].split(',')) if os.environ.get('SPS') else (None, 'CAMSAhAB')
out = {}
try: out = json.load(open(sys.argv[1]))
except Exception: pass
for q in sys.argv[2:]:
    for sp in (SPS if 'SPS' in globals() else (None, 'CAMSAhAB')):
        try: d = get(q, sp)
        except Exception as e: print('ERR', q, e); continue
        n = 0
        for v in walk(d):
            vid = v.get('videoId'); 
            if not vid: continue
            r = out.get(vid, {'q': []})
            r.update(id=vid, title=''.join(x.get('text', '') for x in v.get('title', {}).get('runs', [])),
                     views=num((v.get('viewCountText') or {}).get('simpleText')),
                     channel=((v.get('ownerText') or {}).get('runs') or [{}])[0].get('text'),
                     cid=(((v.get('ownerText') or {}).get('runs') or [{}])[0].get('navigationEndpoint') or {}).get('browseEndpoint', {}).get('browseId'),
                     age=(v.get('publishedTimeText') or {}).get('simpleText'), length=(v.get('lengthText') or {}).get('simpleText'))
            if q not in r['q']: r['q'].append(q)
            out[vid] = r; n += 1
        print(q, 'rel' if not sp else 'views', n, flush=True); time.sleep(1.5)
json.dump(out, open(sys.argv[1], 'w'), indent=0)
print(len(out), 'videos')
