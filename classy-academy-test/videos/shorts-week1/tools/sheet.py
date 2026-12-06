# sheet.py -> SOCIAL-POSTING-SHEET.md : Facebook/Instagram Reels + Pinterest video pins, captions and times for Shorts #46-#64
import json,re,datetime as dt
fb=json.load(open('fb.json'))
ids={l.split()[0]:l.split()[2] for l in open('drive_ids.txt')}
LINK='https://lnk.bio/TheClassyElegance'
def et_ist(t):
    u=dt.datetime.strptime(t,'%Y-%m-%dT%H:%M:%SZ')
    e=u-dt.timedelta(hours=5); i=u+dt.timedelta(hours=5,minutes=30)
    f=lambda d:d.strftime('%a %d %b, %I:%M %p').replace(' 0',' ')
    return f(e)+' ET',f(i)+' IST'
def noemoji(s): return re.sub(r'[^\w\s\'’“”",.:;!?()&–\-]','',s).strip()
def pin_desc(r,n):
    cap=r['caption'].split('\n\n'); story=cap[1]
    if len(story)>300:
        cut=story[:300]; story=cut[:cut.rfind('. ')+1] or cut
    tags=[p for p in cap if p.startswith('#')][0]
    if n in (54,58): return f"{story} Remember her as she lived 🕊️ {tags}"
    c=[p for p in cap if '👉' in p][0].split('\n')[0]
    c=re.sub(r'^\W+\s*','',c).split(':')[0]
    return f"{story} {c}: tap the link on this pin. (Our link page includes Amazon affiliate links.) {tags}"
L=[]
L.append('# Facebook, Instagram and Pinterest posting sheet: Shorts #46-#64 (6-10 Dec 2026)\n')
L.append('The videos are in Google Drive (the account connected in Zapier), folder "The Classy Elegance - Reels for Facebook". One caption works for Facebook and Instagram. #48 is left out on purpose: it uses BBC Panorama audio, and a copyright match on a new Page is not worth the risk.\n')
L.append('## Do once, before the first post\n')
L.append('1. **Facebook Page:** Edit Page info. Website: `'+LINK+'`. Bio/intro: `Diana\'s story, in her own words 🤍 Every story → lnk.bio/TheClassyElegance`.')
L.append('2. **Instagram:** connect it to the Page in Meta Business Suite (Settings, Accounts) and put the same link in the Instagram bio.')
L.append('3. **Amazon Associates:** Account settings, website and mobile app list: add the Facebook Page, Instagram and Pinterest addresses.')
L.append('4. **lnk.bio button 1:** `🎧 Every secret Diana told on her tapes — listen here` (the captions promise exactly this).\n')
L.append('## How to schedule\n')
L.append('- **Facebook + Instagram:** business.facebook.com → Create reel → tick Facebook and Instagram → upload the video (download it from the Drive folder first) → paste the caption → Schedule → the IST time below.')
L.append('- **Pinterest video pin:** pinterest.com on a computer → Create → Pin → upload the same video → title, description, link → board "Princess Diana Stories" → "Publish at a later date" → the same time.')
L.append('- **Right after each Reel goes live:** comment from the Page with the "first comment" line. Links in Facebook comments can be tapped.\n')
for k in sorted(fb,key=lambda x:fb[x]['ts']):
    r=fb[k]; n=int(k)
    if r['skip']: continue
    e,i=et_ist(r['fb'])
    L.append(f"---\n\n## #{n} · {r['title']}\n")
    L.append(f"- **Video file:** `{ids[k]}`")
    L.append(f"- **Time:** {i} ({e})" + ('  ← Facebook-only slot, already public on YouTube' if n==46 else ''))
    death=n in (54,58)
    L.append('- **First comment (Page):** ' + ('none (remembrance post, no link)' if death else f'`The whole story, in her own words 🤍 {LINK}`'))
    L.append('\n**Facebook + Instagram caption:**\n')
    L.append('```\n'+r['caption'].replace('👉 '+LINK,'👉 '+LINK+' (also the link in our bio)')+'\n```')
    L.append('\n**Pinterest:**\n')
    L.append(f"- Title: `{noemoji(r['title'])[:100]}`")
    L.append(f"- Link: `{'(leave empty)' if death else LINK}`")
    L.append('- Description:\n\n```\n'+pin_desc(r,n)+'\n```\n')
open('SOCIAL-POSTING-SHEET.md','w').write('\n'.join(L))
print(len('\n'.join(L)),'chars')
for k in fb:
    if not fb[k]['skip']: assert len(pin_desc(fb[k],int(k)))<=500, (k,len(pin_desc(fb[k],int(k))))
print('pin descriptions all <=500')
