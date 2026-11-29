# 025 (16:9): the 001 engine helpers (easing, limbs, eyes, mouths, visemes, hand) + world_025.js (characters) + parts_025.js (sets, shots)
L=open('../001-earwax-cotton-buds/scene.html').read().split('\n')
head='\n'.join(L[0:69])
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
head=rep(head,'<svg id="S" width="720" height="1280" viewBox="0 0 720 1280"','<svg id="S" width="1920" height="1080" viewBox="0 0 1920 1080"')
viseme='\n'.join(L[310:320])
pt=open('parts_025.js').read().replace('//__VISEME__',viseme)
out=head+'\n'+open('world_025.js').read()+'\n'+pt+'\n</script></body></html>\n'
open('scene.html','w').write(out); print('ok',len(out))
