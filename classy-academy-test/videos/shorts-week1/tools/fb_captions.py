# fb_captions.py -> fb.json: Facebook Reel caption + schedule for each Short, built from the repo youtube.json files.
import json,glob,os,re,calendar,time
R='/home/user/AISalesAgent1/classy-academy-test/videos/shorts-week1'
OUT='/tmp/claude-0/-home-user-AISalesAgent1/60bc6851-c16b-5b2f-beaa-9c7ccd24f818/scratchpad/short-b1/out'
LINK='https://lnk.bio/TheClassyElegance'
BOOK='the audiobook "Diana: Her True Story – In Her Own Words"'
FILES={46:'S46_camilla_ec',47:'S47_last_call_ec',48:'S48_queen',49:'S49_wedding_ec',50:'S50_tapes_ec',51:'S51_dance',52:'S52_uptown',
 53:'S53_black_ec',54:'S54_words',55:'S55_christening_ec',56:'S56_jewels',57:'S57_piano',58:'S58_bow',59:'S59_eve_ec',
 60:'S60_separation_ec',61:'S61_echoes',62:'S62_school',63:'S63_toronto',64:'S64_vjday'}
FB_TIME={46:'2026-12-06T23:00:00Z'}   # #46 is already public on YouTube: a Facebook-only evening slot
NO_LINK={54,58}                          # death topics: no link, no CTA
SKIP={48:'BBC Panorama audio: a copyright match on a brand-new Page is not worth the risk'}
def cta(p):
    s=p.lower()
    if p.startswith('🎁'): return f'🎁 A Christmas gift idea for a Diana fan: {BOOK}.'
    if p.startswith('👑'): return f'👑 Diana told her own story, in her own words, in {BOOK}.'
    if 'her boys' in s: return f'🤍 What she said about her boys, in her own words: {BOOK}.'
    if 'tapes' in s or 'every secret' in s: return f'🎧 She told her side herself, on tapes she recorded in secret. Every secret, in her own words: {BOOK}.'
    return f'📖 The rest of her story, in her own words: {BOOK}.'
res={}
for d in sorted(glob.glob(R+'/s[4-6][0-9]-*')):
    n=int(os.path.basename(d)[1:3])
    if n<46 or n>64: continue
    j=json.load(open(d+'/youtube.json')); sn=j.get('snippet',j); st=j.get('status',j)
    title=sn['title']; desc=sn['description']; pub=st.get('publishAt') or j.get('publishAt')
    paras=desc.split('\n\n')
    ci=next(i for i,p in enumerate(paras) if 'tap our name' in p.lower())
    ai=next(i for i,p in enumerate(paras) if p.startswith('As an Amazon Associate'))
    tags=next(p for p in paras if p.startswith('#'))
    cred=desc.split('— — —\n',1)[1].strip()
    story=paras[:ci]; after=[p for p in paras[ci+1:ai]]
    body=[title]+story
    if n in NO_LINK:
        body+= [p for p in after]
    else:
        body+=[cta(paras[ci])+'\n👉 '+LINK]+after+['As an Amazon Associate I earn from qualifying purchases.']
    body+=[tags, cred]
    cap='\n\n'.join(body)
    t=FB_TIME.get(n,pub)
    res[n]=dict(n=n,title=title,yt=pub,fb=t,ts=calendar.timegm(time.strptime(t,'%Y-%m-%dT%H:%M:%SZ')),
                file=f'{OUT}/{FILES[n]}_final.mp4',bytes=os.path.getsize(f'{OUT}/{FILES[n]}_final.mp4'),caption=cap,skip=SKIP.get(n))
json.dump(res,open('fb.json','w'),ensure_ascii=False,indent=1)
for n,r in res.items(): print(n,r['fb'],r['ts'],r['bytes'],len(r['caption']),'SKIP' if r['skip'] else '',r['title'])
