"""Automatic vetting of every downloaded clip: AI watermark (aiscan.json), 24 fps, exact AI lengths, width,
the uploader's account (AI/prompt/3D accounts out; brand or shop reels of ~5-10 s out). -> vet.json"""
import json, subprocess, re, os
ai = json.load(open('aiscan.json')) if os.path.exists('aiscan.json') else {}
out = {}
for f in sorted(os.listdir('src')):
    k = f[2:-4]; g, i = re.match(r'([A-Za-z]+)(\d+)$', k).groups(); p = json.load(open(f'pin/{g}.json'))[int(i)]
    o = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,avg_frame_rate:format=duration', '-of', 'json', f'src/{f}'], capture_output=True, text=True).stdout)
    s = o['streams'][0]; n, dd = map(int, s['avg_frame_rate'].split('/')); fps = n / dd if dd else 0; d = float(o['format']['duration'])
    who = f"{p['creator']} @{p['creator_user']}"; bad = []
    if ai.get(k, 0) >= 0.40: bad.append('AI-mark')
    if abs(fps - 24) < 0.3: bad.append('24fps')
    if any(abs(d - x) < 0.12 for x in (5, 6, 8, 10, 15)): bad.append(f'len{d:.1f}')
    if s['width'] < 700: bad.append(f'w{s["width"]}')
    if re.search(r'\bai\b|a\.i\.|dall|prompt|midjourney|openai|generat|\b3d\b|render|virtual|artificial|\bgpt\b|sora|kling|veo\b|runway|clanker|whitening|simulation', who, re.I) or re.search(r'\bIA\b', who): bad.append('AI-acct')
    if re.search(r'shop|brand|store|boutique|official|clothing|wear\b|collection|label|studio|agency', who, re.I) and d < 11: bad.append('brand-short')
    out[k] = dict(w=s['width'], h=s['height'], fps=round(fps, 2), dur=round(d, 2), who=who, link=p['src_link'], bad=bad)
json.dump(out, open('vet.json', 'w'), indent=0)
ok = [k for k, v in out.items() if not v['bad']]
print(len(out), 'clips,', len(ok), 'pass;', 'rejected:', {b: sum(1 for v in out.values() if any(x.startswith(b) for x in v['bad'])) for b in ['AI-mark', '24fps', 'len', 'w', 'AI-acct', 'brand-short']})
open('pass1.txt', 'w').write(' '.join(ok))
