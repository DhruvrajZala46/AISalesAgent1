// =============== 025 characters: 2D cartoon, bold dark-brown outlines, glossy highlights, big oval eyes ===============
const K='#3a2016';
const OL=(w=6)=>`stroke="${K}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
let GID=0;
const RG=(stops,cx=.35,cy=.3,r=.8)=>{const id='g'+(GID++);DEFS+=`<radialGradient id="${id}" cx="${cx}" cy="${cy}" r="${r}">${stops.map(([o,c])=>`<stop offset="${o}" stop-color="${c}"/>`).join('')}</radialGradient>`;return `url(#${id})`;};
const LG=(stops,x2=0,y2=1)=>{const id='g'+(GID++);DEFS+=`<linearGradient id="${id}" x1="0" y1="0" x2="${x2}" y2="${y2}">${stops.map(([o,c])=>`<stop offset="${o}" stop-color="${c}"/>`).join('')}</linearGradient>`;return `url(#${id})`;};
// ---- eyes (tall ovals), brows, mouths with thick scaling outlines ----
function eye(id,rx,ry,lidCol,sw){sw=sw||Math.max(3,rx*.11);const c='ec'+(GID++);DEFS+=`<clipPath id="${c}"><ellipse rx="${rx}" ry="${ry}"/></clipPath>`;
  return `<g id="${id}"><ellipse rx="${rx}" ry="${ry}" fill="#fff"/><g clip-path="url(#${c})"><g id="${id}_pg"><circle id="${id}_p" r="${rx*.52}" fill="#1b1414"/><circle r="${rx*.17}" cx="${-rx*.16}" cy="${-rx*.2}" fill="#fff"/></g>
   <g id="${id}_lid"><rect x="${-rx*2}" y="${-ry*3}" width="${rx*4}" height="${ry*2}" fill="${lidCol}"/><line x1="${-rx*2}" x2="${rx*2}" y1="${-ry}" y2="${-ry}" stroke="${K}" stroke-width="${sw}"/></g></g>
   <ellipse rx="${rx}" ry="${ry}" fill="none" stroke="${K}" stroke-width="${sw}"/></g>`;}
function setEye(id,rx,ry,{dx=0,dy=0,lid=0,blink=0,small=false,tilt=0,pcol=null}={}){const g=$(id+'_pg');if(!g)return;
  g.setAttribute('transform',`translate(${(dx*rx*.42).toFixed(1)},${(dy*ry*.42).toFixed(1)}) scale(${small?.62:1})`);
  if(pcol)$(id+'_p').setAttribute('fill',pcol);
  const L=Math.max(lid,blink);$(id+'_lid').setAttribute('transform',`rotate(${tilt}) translate(0,${(L*2*ry).toFixed(1)})`);}
function brow2(id,sw){return `<path id="${id}" fill="none" stroke="${K}" stroke-width="${sw}" stroke-linecap="round"/>`;}
function setBrow2(id,x,y,w,ang,arch=0){const e=$(id);if(!e)return;e.setAttribute('d',`M${x-w/2},${y} Q${x},${y-arch} ${x+w/2},${y}`);e.setAttribute('transform',`rotate(${ang},${x},${y})`);}
function mouth2(id,x,y,sc,sw){return `<g transform="translate(${x},${y}) scale(${sc})"><path id="${id}" stroke="${K}" stroke-width="${sw}" stroke-linejoin="round" stroke-linecap="round"/><path id="${id}_w" fill="#fff" opacity="0"/><ellipse id="${id}_t" cx="0" cy="0" rx="1" ry="1" fill="#e2707a" opacity="0"/></g>`;}
function faceSet(p,{ex=26,ey=34,dx=0,dy=0,lid=0,blink=0,small=false,bx=30,by=-40,bw=36,bA=0,arch=6,talk=0,mw=12,mood=0,T=0,seed=0,pcol=null,lidTilt=0}){
  setEye(p+'_eL',ex,ey,{dx,dy,lid,blink,small,pcol,tilt:lidTilt});setEye(p+'_eR',ex,ey,{dx,dy,lid,blink,small,pcol,tilt:-lidTilt});
  setBrow2(p+'_bL',-bx,by,bw,bA,arch);setBrow2(p+'_bR',bx,by,bw,-bA,arch);if($(p+'_m'))setMouthV(p+'_m',talk,mw,mood,T,seed);}
function faceSVG(p,{ex,ey,gap,lid,mx=0,my,msc,bsw,msw,ry=null}){return `<g transform="translate(${-gap},0)">${eye(p+'_eL',ex,ry||ey,lid)}</g><g transform="translate(${gap},0)">${eye(p+'_eR',ex,ry||ey,lid)}</g>${brow2(p+'_bL',bsw)}${brow2(p+'_bR',bsw)}${mouth2(p+'_m',mx,my,msc,msw)}`;}
const sweatDrop=(x,y,s=1)=>`<path transform="translate(${x},${y}) scale(${s})" d="M0,-16 C7,-6 10,2 7,8 C4,14 -5,14 -8,8 C-10,2 -6,-6 0,-16 Z" fill="#bfe6fb" ${OL(3)}/>`;
const spark=(x,y,s)=>`<path transform="translate(${x},${y}) scale(${s})" d="M0,-30 C4,-6 6,-4 30,0 C6,4 4,6 0,30 C-4,6 -6,4 -30,0 C-6,-4 -4,-6 0,-30 Z" fill="#fff"/>`;

// ---------------- the exerciser on the bike (side view, facing right), origin = top of the seat ----------------
const SKIN='#F4A949', SKIN_D='#d98a2e';
function bikeSVG(p){return `<g id="${p}_bike">
  <path d="M-150,300 H260" stroke="${K}" stroke-width="40" stroke-linecap="round"/><path d="M-150,300 H260" stroke="#6b7179" stroke-width="28" stroke-linecap="round"/>
  <path d="M10,10 L28,180 L170,150 L185,-25" fill="none" stroke="${K}" stroke-width="30" stroke-linejoin="round" stroke-linecap="round"/><path d="M10,10 L28,180 L170,150 L185,-25" fill="none" stroke="#9aa1a9" stroke-width="18" stroke-linejoin="round" stroke-linecap="round"/>
  <path d="M28,180 L-40,300 M170,150 L230,300" stroke="${K}" stroke-width="26" stroke-linecap="round"/><path d="M28,180 L-40,300 M170,150 L230,300" stroke="#868d95" stroke-width="14" stroke-linecap="round"/>
  <circle cx="175" cy="190" r="78" fill="#c9ced4" ${OL(7)}/><circle cx="175" cy="190" r="56" fill="#8d949c" ${OL(4)}/><g id="${p}_fw">${[0,60,120].map(a=>`<path d="M175,190 l${(Math.cos(a*Math.PI/180)*52).toFixed(0)},${(Math.sin(a*Math.PI/180)*52).toFixed(0)} M175,190 l${(-Math.cos(a*Math.PI/180)*52).toFixed(0)},${(-Math.sin(a*Math.PI/180)*52).toFixed(0)}" stroke="#5d636b" stroke-width="6"/>`).join('')}</g><circle cx="175" cy="190" r="12" fill="#5d636b" ${OL(3)}/>
  <path d="M185,-25 L232,-46" stroke="${K}" stroke-width="22" stroke-linecap="round"/><path d="M185,-25 L232,-46" stroke="#5c6168" stroke-width="12" stroke-linecap="round"/>
  <ellipse cx="0" cy="0" rx="62" ry="18" fill="#33363c" ${OL(5)}/></g>`;}
function exerciserSVG(p,sil=false){const f=sil?'#121C4E':SKIN,fd=sil?'#121C4E':SKIN_D,o=sil?'stroke="#121C4E" stroke-width="2"':OL(7);
  const legPath=(id)=>`<path id="${p}_${id}" fill="${id==='legF'?fd:f}" ${o}/>`;
  return `<g id="${p}">${legPath('legF')}<g id="${p}_crankF"></g>${sil?'':bikeSVG(p)}${sil?`<g opacity=".95">${bikeSVG(p).replace(/fill="#[0-9a-fA-F]{6}"/g,'fill="#121C4E"').replace(/stroke="#[0-9a-fA-F]{6}"/g,'stroke="#121C4E"')}</g>`:''}
   <path d="M-40,-20 C-55,-110 -10,-200 60,-230 C110,-250 150,-210 140,-150 C130,-80 80,-10 40,10 C10,20 -30,10 -40,-20 Z" fill="${f}" ${o}/>
   ${sil?'':`<path d="M-20,-30 C-30,-100 0,-170 50,-200" fill="none" stroke="#fbd08a" stroke-width="14" stroke-linecap="round" opacity=".55"/>
    <path d="M64,-58 C84,-50 102,-56 114,-70" fill="none" stroke="${SKIN_D}" stroke-width="6" stroke-linecap="round" opacity=".7"/>
    <path d="M93,-104 C102,-98 102,-87 94,-81" fill="none" stroke="${K}" stroke-width="5" stroke-linecap="round"/><path d="M90,-101 C96,-97 96,-90 91,-86" fill="none" stroke="${SKIN_D}" stroke-width="3" stroke-linecap="round"/>`}
   ${legPath('legN')}<g id="${p}_crankN"></g>
   <path id="${p}_arm" fill="${f}" ${o}/>
   <g id="${p}_head"><circle cx="0" cy="0" r="78" fill="${f}" ${o}/>${sil?'':`<ellipse cx="-30" cy="-34" rx="20" ry="12" fill="#fff" opacity=".35" transform="rotate(-30,-30,-34)"/>
    <g transform="translate(30,-6)">${eye(p+'_eL',15,22,SKIN,4)}</g><g transform="translate(64,-4)">${eye(p+'_eR',12,20,SKIN,4)}</g>${brow2(p+'_bL',6)}${brow2(p+'_bR',6)}${mouth2(p+'_m',50,36,1.4,4)}
    <g id="${p}_sw">${sweatDrop(-40,-50,1.3)}${sweatDrop(80,-60,1.1)}${sweatDrop(-62,10,1)}</g>`}</g></g>`;}
// pose: pedal angle th; head bob
function poseExerciser(p,T,{speed=8.5,look=0,talk=0,mood=-.4,lid=.25,sweat=1,pant=true}={}){
  const th=T*speed,cx=60,cy=172,R=56,ped=[cx+Math.cos(th)*R,cy+Math.sin(th)*R],ped2=[cx-Math.cos(th)*R,cy-Math.sin(th)*R];
  const hip=[10,-20],leg=(pd)=>{const dx=pd[0]-hip[0],dy=pd[1]-hip[1],d=Math.min(Math.hypot(dx,dy),250),a=Math.atan2(dy,dx),L1=130,L2=130,ca=Math.acos(Math.max(-1,Math.min(1,(L1*L1+d*d-L2*L2)/(2*L1*d)))),kn=[hip[0]+Math.cos(a-ca)*L1,hip[1]+Math.sin(a-ca)*L1];
    return limbD([hip,kn,pd],[78,52,40]);};
  $(p+'_legN').setAttribute('d',leg(ped));$(p+'_legF').setAttribute('d',leg(ped2));
  const crank=(pd)=>`<path d="M${cx},${cy} L${pd[0].toFixed(1)},${pd[1].toFixed(1)}" stroke="${K}" stroke-width="16" stroke-linecap="round"/><path d="M${cx},${cy} L${pd[0].toFixed(1)},${pd[1].toFixed(1)}" stroke="#4b5057" stroke-width="8" stroke-linecap="round"/><rect x="${(pd[0]-22).toFixed(1)}" y="${(pd[1]-7).toFixed(1)}" width="44" height="14" rx="5" fill="#2e3136"/>`;
  $(p+'_crankN').innerHTML=crank(ped);$(p+'_crankF').innerHTML=crank(ped2);
  const fw=$(p+'_fw');if(fw)fw.setAttribute('transform',`rotate(${(th*180/Math.PI*1.6)%360},175,190)`);
  const bob=Math.sin(th*2)*3,sh=[95,-205+bob];
  $(p+'_arm').setAttribute('d',limbD([sh,[165,-130+bob*.5],[228,-48]],[46,38,30]));
  $(p+'_head').setAttribute('transform',`translate(${125},${-262+bob*1.5}) rotate(${Math.sin(th)*2})`);
  if($(p+'_eL')){const pT=pant?Math.max(talk,.35+.3*Math.abs(Math.sin(T*6))):talk;
    faceSet(p,{ex:15,ey:22,dx:.6+look,dy:.1,lid,blink:blinkK(T,.4),bx:0,by:-34,bw:26,bA:-12,arch:4,talk:pT,mw:9,mood,T,seed:1});
    setBrow2(p+'_bL',30,-34,24,-14,4);setBrow2(p+'_bR',64,-30,20,-10,3);
    $(p+'_sw').setAttribute('opacity',sweat);$(p+'_sw').setAttribute('transform',`translate(0,${((T*40)%18).toFixed(1)})`);}}
// ---------------- the exerciser's head, close-up (3/4 view, facing right) ----------------
function exHeadSVG(p){return `<g id="${p}">
  <path d="M-330,420 C-300,250 -120,170 40,170 C220,170 360,260 380,420 Z" fill="${SKIN}" ${OL(9)}/><path d="M-280,410 C-240,300 -120,240 0,236" fill="none" stroke="${SKIN_D}" stroke-width="30" stroke-linecap="round" opacity=".45"/>
  <g id="${p}_hd"><circle cx="0" cy="-40" r="250" fill="${SKIN}" ${OL(9)}/><path d="M-200,40 C-160,150 -60,200 60,200" fill="none" stroke="${SKIN_D}" stroke-width="40" stroke-linecap="round" opacity=".35"/>
   <ellipse cx="-110" cy="-190" rx="60" ry="30" fill="#fff" opacity=".35" transform="rotate(-35,-110,-190)"/>
   <g transform="translate(20,-40)">${eye(p+'_eL',58,78,SKIN,7)}</g><g transform="translate(160,-34)">${eye(p+'_eR',50,72,SKIN,7)}</g>${brow2(p+'_bL',14)}${brow2(p+'_bR',14)}
   <path id="${p}_tongue" d="M60,92 C60,170 70,240 110,250 C150,256 160,200 150,92 Z" fill="#e8707e" ${OL(6)} opacity="0"/>
   ${mouth2(p+'_m',95,95,3.2,2.2)}
   <g id="${p}_blush" opacity="0"><ellipse cx="-30" cy="60" rx="40" ry="20" fill="#ef7f6a" opacity=".6"/><ellipse cx="210" cy="60" rx="30" ry="18" fill="#ef7f6a" opacity=".6"/></g>
   <g id="${p}_sw">${sweatDrop(-150,-160,3)}${sweatDrop(230,-200,2.4)}</g></g></g>`;}

// ---------------- Blood: red drop-flame with 3 lobes, stick limbs. origin = feet ----------------
const BLD='#e9443e', BLD_D='#b82a2a';
function bloodSVG(p){const body='M0,-32 C55,-32 92,-70 92,-125 C92,-175 70,-205 62,-240 C78,-262 80,-290 66,-306 C60,-282 46,-270 34,-268 C40,-296 28,-320 8,-330 C12,-300 2,-282 -12,-276 C-22,-298 -40,-306 -56,-302 C-44,-284 -50,-262 -62,-248 C-80,-212 -92,-180 -92,-125 C-92,-70 -55,-32 0,-32 Z';
  return `<g id="${p}"><g id="${p}_legs"><path id="${p}_lL" fill="none" stroke="${K}" stroke-width="18" stroke-linecap="round"/><path id="${p}_lR" fill="none" stroke="${K}" stroke-width="18" stroke-linecap="round"/>
    <path id="${p}_lL2" fill="none" stroke="${BLD_D}" stroke-width="9" stroke-linecap="round"/><path id="${p}_lR2" fill="none" stroke="${BLD_D}" stroke-width="9" stroke-linecap="round"/></g>
   <g id="${p}_bd"><path d="${body}" fill="${RG([[0,'#ff8a7e'],[.45,BLD],[1,'#a81f22']],.35,.35,.85)}" ${OL(7)}/><ellipse cx="-52" cy="-190" rx="13" ry="34" fill="#fff" opacity=".55" transform="rotate(16,-52,-190)"/>
    <g id="${p}_face" transform="translate(0,-170)">${faceSVG(p,{ex:24,ey:32,gap:30,lid:BLD,my:70,msc:1.8,bsw:7,msw:2.8})}
     <g id="${p}_pk" opacity="0"><ellipse rx="17" ry="14" fill="#d22f45" ${OL(5)}/><ellipse rx="7" ry="5" fill="#5a0a14"/><path d="M-9,-7 q5,-3 9,0" stroke="#ff9aa6" stroke-width="3" fill="none" stroke-linecap="round"/></g></g>
    <g id="${p}_xtra"></g></g>
   <path id="${p}_aL" fill="none" stroke="${K}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/><path id="${p}_aR" fill="none" stroke="${K}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>
   <path id="${p}_aL2" fill="none" stroke="${BLD_D}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><path id="${p}_aR2" fill="none" stroke="${BLD_D}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
   <g id="${p}_hands"></g></g>`;}
// arms: 'down','plead','wave','fingers','reach','kiss','walk','drive','shake'
function poseBlood(p,T,{arms='down',walk=0,kneel=0,talk=0,dx=0,dy=0,lid=.05,mood=0,bA=0,arch=8,blink=null,lean=0,hop=0,turn=0,pucker=0,hx=110,hy=-110,shx=160}={}){
  const sw=walk?Math.sin(T*12):0,kn=kneel;
  const lx=-28+sw*14,rx=28-sw*14,lift=walk?Math.max(0,Math.sin(T*12))*10:0,lift2=walk?Math.max(0,-Math.sin(T*12))*10:0;
  const leg=(x0,x1,l)=>kn>0?`M${x0},-40 L${x0-10},${-18*kn} L${x1+(x0<0?-26:30)*kn},${-l}`:`M${x0},-40 L${x1},${-l}`;
  ['lL','lL2'].forEach(i=>$(p+'_'+i).setAttribute('d',leg(-26,lx,lift)));['lR','lR2'].forEach(i=>$(p+'_'+i).setAttribute('d',leg(26,rx,lift2)));
  const by=kn*26+hop,brth=walk?0:Math.sin(T*2.6)*.018;$(p+'_bd').setAttribute('transform',`translate(0,${by}) rotate(${lean+(walk?Math.sin(T*12)*2:Math.sin(T*1.3)*1.2)},0,-60) translate(0,-32) scale(${(1-brth*.6).toFixed(4)},${(1+brth).toFixed(4)}) translate(0,32)`);
  const sh=[[-84,-120+by],[84,-120+by]];let aL,aR,hands='';const T6=Math.sin(T*6);
  const hand=(x,y,r=12)=>`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r}" fill="${BLD}" ${OL(5)}/>`;
  if(arms==='plead'){const w=Math.sin(T*9)*4;aL=[sh[0],[-110,-40+by],[-16,-46+by+w]];aR=[sh[1],[110,-40+by],[16,-46+by+w]];hands=hand(0,-48+by+w,18);}
  else if(arms==='wave'){aL=[sh[0],[-120,-80+by],[-124,-36+by]];const a=T6*25;aR=[sh[1],[150,-170+by],[150+Math.sin(a*Math.PI/180)*60,-250+by]];hands=hand(aL[2][0],aL[2][1])+hand(aR[2][0],aR[2][1],15);}
  else if(arms==='fingers'){aL=[sh[0],[-120,-80+by],[-124,-36+by]];aR=[sh[1],[135,-170+by],[125,-232+by]];
    hands=hand(aL[2][0],aL[2][1])+`<g transform="translate(125,${-238+by})">${[-14,0,14].map((x,i)=>`<path d="M${x},0 L${x*1.6},-40" stroke="${K}" stroke-width="13" stroke-linecap="round"/><path d="M${x},0 L${x*1.6},-40" stroke="${BLD}" stroke-width="6" stroke-linecap="round"/>`).join('')}<circle r="19" fill="${BLD}" ${OL(5)}/></g>`;}
  else if(arms==='reach'){aL=[sh[0],[-120,-80+by],[-124,-36+by]];aR=[sh[1],[160,-110+by],[230,-110+by]];hands=hand(aL[2][0],aL[2][1])+hand(aR[2][0],aR[2][1],15);}
  else if(arms==='shake'){const s=Math.sin(T*16)*10;aL=[sh[0],[-120,-80+by],[-124,-36+by]];aR=[sh[1],[(84+shx)/2+10,-80+by],[shx,-100+by+s]];hands=hand(aL[2][0],aL[2][1])+hand(aR[2][0],aR[2][1],15);}
  else if(arms==='hold'){aR=[sh[1],[hx-6,(sh[1][1]+hy)/2+44],[hx-4,hy+20]];aL=[sh[0],[-10,hy+56],[hx-24,hy-18]];hands=hand(aR[2][0],aR[2][1],14)+hand(aL[2][0],aL[2][1],14);}
  else if(arms==='drive'){aL=[sh[0],[-40,-40+by],[40,-70+by]];aR=[sh[1],[130,-50+by],[90,-70+by]];hands=hand(40,-70+by)+hand(90,-70+by);}
  else if(arms==='none'){aL=null;aR=null;}
  else if(arms==='sigh'){aL=[sh[0],[-120,-60+by],[-110,-20+by]];aR=[sh[1],[120,-60+by],[110,-20+by]];hands=hand(-110,-20+by)+hand(110,-20+by);}
  else {const s=walk?Math.sin(T*12)*30:Math.sin(T*2)*4;aL=[sh[0],[-116+s*.3,-76+by],[-124+s,-34+by]];aR=[sh[1],[116-s*.3,-76+by],[124-s,-34+by]];hands=hand(aL[2][0],aL[2][1])+hand(aR[2][0],aR[2][1]);}
  const pd=a=>`M${a[0][0]},${a[0][1]} Q${a[1][0]},${a[1][1]} ${a[2][0]},${a[2][1]}`;
  if(!aL){['aL','aL2','aR','aR2'].forEach(i=>$(p+'_'+i).setAttribute('d',''));$(p+'_hands').innerHTML='';}
  else{['aL','aL2'].forEach(i=>$(p+'_'+i).setAttribute('d',pd(aL)));['aR','aR2'].forEach(i=>$(p+'_'+i).setAttribute('d',pd(aR)));$(p+'_hands').innerHTML=hands;}
  faceSet(p,{ex:24,ey:32,dx,dy,lid,blink:blink===null?blinkK(T,1.1):blink,bx:30,by:-46,bw:30,bA,arch,talk,mw:13,mood,T,seed:2});
  const fc=$(p+'_face');if(fc)fc.setAttribute('transform',`translate(${(turn*26).toFixed(1)},-170)`);
  const pk=$(p+'_pk');if(pk){const mg=$(p+'_m').parentNode;if(pucker>0){mg.setAttribute('opacity',0);pk.setAttribute('opacity',1);pk.setAttribute('transform',`translate(${(4+pucker*4).toFixed(1)},${(70+pucker*1).toFixed(1)}) scale(${(.85+pucker*.4).toFixed(2)})`);}else{mg.setAttribute('opacity',1);pk.setAttribute('opacity',0);}}}

// ---------------- Lord Abdominal Fat (giant seated blob), origin = floor under him ----------------
const FAT='#F2B84B', FAT_D='#C97A2B', FAT_L='#FFF0C2';
function lordFatSVG(p){const fill=RG([[0,FAT_L],[.35,FAT],[.85,FAT_D],[1,'#a8601e']],.4,.32,.85);
  const roll=(x,y,rx,ry)=>`<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${fill}" ${OL(8)}/>`;
  return `<g id="${p}">
   ${roll(260,-610,150,95)}${roll(300,-520,170,105)}${roll(320,-410,170,110)}
   <path d="M-410,0 C-450,-210 -380,-430 -190,-500 C-60,-540 140,-520 250,-450 C400,-360 440,-150 410,0 Z" fill="${fill}" ${OL(9)}/>
   <path d="M-330,-40 C-360,-200 -300,-360 -170,-420" fill="none" stroke="${FAT_L}" stroke-width="26" stroke-linecap="round" opacity=".5"/>
   <path d="M-260,-140 C-160,-110 -40,-110 60,-150 M-200,-60 C-100,-40 20,-40 110,-70" fill="none" stroke="${FAT_D}" stroke-width="8" stroke-linecap="round" opacity=".6"/>
   <g id="${p}_belly"><path d="M-80,-330 C-10,-300 120,-300 190,-336" fill="none" stroke="${FAT_D}" stroke-width="9" stroke-linecap="round" opacity=".55"/><path d="M-40,-175 C20,-160 110,-160 170,-182" fill="none" stroke="${FAT_D}" stroke-width="8" stroke-linecap="round" opacity=".45"/>
    <ellipse cx="0" cy="-300" rx="70" ry="22" fill="${FAT_L}" opacity=".45"/><path d="M118,-292 c10,6 16,16 18,28 M128,-214 c12,-4 22,-12 28,-22" fill="none" stroke="${FAT_D}" stroke-width="5" stroke-linecap="round" opacity=".5"/></g>
   <g id="${p}_navel" transform="translate(60,-250)"><ellipse rx="40" ry="50" fill="${FAT_D}" opacity=".5"/><ellipse rx="34" ry="44" fill="${FAT_D}" ${OL(7)}/><ellipse id="${p}_navIn" rx="14" ry="22" fill="#5a2c0c"/><path d="M-10,-24 C6,-10 6,12 -6,26" fill="none" stroke="${K}" stroke-width="6" stroke-linecap="round"/></g>
   <g id="${p}_burst" opacity="0" transform="translate(60,-250)">${[0,45,90,135,180,225,270,315].map(a=>`<path d="M${(Math.cos(a*Math.PI/180)*70).toFixed(0)},${(Math.sin(a*Math.PI/180)*70).toFixed(0)} L${(Math.cos(a*Math.PI/180)*120).toFixed(0)},${(Math.sin(a*Math.PI/180)*120).toFixed(0)}" stroke="#fff" stroke-width="12" stroke-linecap="round"/>`).join('')}</g>
   <g id="${p}_head"><path d="M-170,-560 C-210,-700 -130,-830 -20,-830 C100,-830 160,-720 130,-600 C110,-530 -120,-500 -170,-560 Z" fill="${fill}" ${OL(9)}/>
    ${roll(80,-560,90,60)}
    <ellipse cx="-80" cy="-780" rx="40" ry="18" fill="#fff" opacity=".4" transform="rotate(-20,-80,-780)"/>
    <g transform="translate(-30,-700)">${faceSVG(p,{ex:30,ey:36,gap:48,lid:FAT,my:84,msc:3.4,bsw:12,msw:3.2})}</g>
    <path d="M-38,-690 C-40,-660 -30,-640 -14,-636" fill="none" stroke="${FAT_D}" stroke-width="8" stroke-linecap="round"/></g>
   <g id="${p}_arm"></g>
   <g id="${p}_foot" transform="translate(-300,-45)"><path d="M-210,40 C-230,-30 -150,-80 -40,-80 C80,-80 150,-40 150,20 C150,50 -190,60 -210,40 Z" fill="${fill}" ${OL(8)}/>
    <ellipse cx="-200" cy="-8" rx="62" ry="50" fill="${fill}" ${OL(7)}/><ellipse cx="-140" cy="-44" rx="38" ry="34" fill="${fill}" ${OL(6)}/><ellipse cx="-90" cy="-62" rx="32" ry="28" fill="${fill}" ${OL(6)}/>
    <g id="${p}_ring"><ellipse cx="-180" cy="-6" rx="20" ry="52" fill="none" stroke="${K}" stroke-width="22"/><ellipse cx="-180" cy="-6" rx="20" ry="52" fill="none" stroke="#f5c542" stroke-width="13"/><path d="M-188,-40 v60" stroke="#fff3b0" stroke-width="4" opacity=".8"/>
     <circle cx="-196" cy="-58" r="18" fill="#d62828" ${OL(5)}/><circle cx="-201" cy="-63" r="6" fill="#fff" opacity=".8"/></g>
    <g id="${p}_spk" opacity="0">${spark(-250,-110,1.1)}${spark(-130,-130,.8)}${spark(-230,40,.7)}</g></g>
   <g id="${p}_orb" opacity="0"><circle r="58" fill="${RG([[0,'#fff6d6'],[.4,'#ffb43c'],[1,'#d96a10']],.35,.3,.8)}" ${OL(7)}/><ellipse cx="-18" cy="-22" rx="16" ry="10" fill="#fff" opacity=".8"/></g></g>`;}
function poseLordFat(p,T,{talk=0,lid=.5,dx=-.3,dy=.3,mood=-.4,arm='rest',strain=0,blink=null,bA=-8,arch=4,breathe=1,foot=0}={}){
  $(p+'_foot').setAttribute('transform',`translate(-300,-45) rotate(${(foot*20+Math.sin(T*2.1)*foot*1.2).toFixed(2)},150,20)`);
  const br=Math.sin(T*1.6)*breathe;$(p+'_head').setAttribute('transform',`translate(0,${(br*4).toFixed(1)}) rotate(${(talk>.2?Math.sin(T*5)*1.2:0).toFixed(1)},-20,-560)`);
  faceSet(p,{ex:30,ey:36,dx,dy,lid,blink:blink===null?blinkK(T,2.2)*.8:blink,bx:48,by:-56,bw:52,bA,arch,talk,mw:14,mood,T,seed:3});
  let a;const sh=[-200,-470];
  if(arm==='flex'){a=limbD([sh,[-330,-560],[-260,-700]],[110,90,70]);}
  else if(arm==='orb'){a=limbD([sh,[-330,-520],[-300,-640]],[110,90,70]);}
  else a=limbD([sh,[-320,-330],[-250,-200]],[110,90,72]);
  const f=FAT;$(p+'_arm').innerHTML=`<path d="${a}" fill="${f}" ${OL(8)}/>`+(arm==='orb'?`<circle cx="-300" cy="-690" r="42" fill="#7ff9ff" opacity=".55" filter="url(#glow)"/><circle cx="-300" cy="-690" r="22" fill="#e8ffff"/>`:'');
  if(strain){faceSet(p,{ex:30,ey:36,dx:0,dy:0,lid:.75,blink:0,bx:48,by:-50,bw:52,bA:20,arch:2,talk:0,mw:14,mood:-1,T,seed:3});
    $(p+'_m').setAttribute('d','M-14,-4 L14,-4 L14,8 L-14,8 Z');$(p+'_m').setAttribute('fill','#fff');}}

// ---------------- Fatty Acid: chubby golden goo blob with a melted base, origin = ground ----------------
function faSVG(p){const fill=RG([[0,'#fff1b8'],[.4,'#ffcf5a'],[1,'#e0952a']],.38,.3,.8);
  return `<g id="${p}"><g id="${p}_sq"><path d="M-150,0 C-150,-24 -110,-26 -100,-30 C-110,-90 -80,-170 0,-175 C80,-170 110,-90 100,-30 C110,-26 150,-24 150,0 C120,14 70,10 40,16 C20,30 -10,30 -20,16 C-60,14 -120,14 -150,0 Z" fill="${fill}" ${OL(7)}/>
   <ellipse cx="-50" cy="-130" rx="20" ry="12" fill="#fff" opacity=".7" transform="rotate(-30,-50,-130)"/>
   <g transform="translate(0,-105)">${faceSVG(p,{ex:21,ey:28,gap:30,lid:'#ffcf5a',my:52,msc:1.8,bsw:6,msw:2.8})}</g></g>
   <g id="${p}_arm"></g></g>`;}
function poseFA(p,T,{talk=0,dx=0,dy=0,mood=.6,sx=1,sy=1,arm=null,blink=null,lid=0,bA=-4,arch=8,shx=140}={}){
  $(p+'_sq').setAttribute('transform',`scale(${sx.toFixed(3)},${sy.toFixed(3)})`);
  faceSet(p,{ex:21,ey:28,dx,dy,lid,blink:blink===null?blinkK(T,.7):blink,bx:30,by:-40,bw:26,bA,arch,talk,mw:12,mood,T,seed:4});
  const wy=-86+Math.sin(T*16)*10,ad=`M80,-62 Q${((80+shx)/2).toFixed(0)},-84 ${shx},${wy.toFixed(1)}`;
  $(p+'_arm').innerHTML=arm==='shake'?`<path d="${ad}" fill="none" stroke="${K}" stroke-width="20" stroke-linecap="round"/><path d="${ad}" fill="none" stroke="#ffcf5a" stroke-width="10" stroke-linecap="round"/><circle cx="${shx}" cy="${wy.toFixed(1)}" r="15" fill="#ffcf5a" ${OL(5)}/>`:'';}

// ---------------- Muscle: huge striated spindle with a face, origin = centre ----------------
function muscleSVG(p){const sh='M0,-460 C140,-430 220,-260 220,-40 C220,200 140,380 0,460 C-140,380 -220,200 -220,-40 C-220,-260 -140,-430 0,-460 Z';const c='mc'+(GID++);DEFS+=`<clipPath id="${c}"><path d="${sh}"/></clipPath>`;
  let st='';for(let i=-9;i<=9;i++){const x=i*24;st+=`<path d="M${x*.2},-470 C${x*1.2},-250 ${x*1.2},200 ${x*.2},470" fill="none" stroke="${i%2?'#f2827a':'#a8323a'}" stroke-width="${i%2?9:6}" opacity="${i%2?.55:.6}"/>`;}
  return `<g id="${p}"><path d="M-30,-450 L-20,-540 L20,-540 L30,-450 Z M-30,450 L-20,540 L20,540 L30,450 Z" fill="#f2dccb" ${OL(7)}/>
   <g id="${p}_body"><path d="${sh}" fill="${RG([[0,'#ff9f8e'],[.4,'#e0574f'],[.85,'#a8303a'],[1,'#7a1f2c']],.42,.35,.8)}"/><g clip-path="url(#${c})">${st}<ellipse cx="-90" cy="-200" rx="40" ry="140" fill="#fff" opacity=".18"/></g><path d="${sh}" fill="none" ${OL(9)}/>
    <g transform="translate(0,-80)">${faceSVG(p,{ex:52,ey:66,gap:82,lid:'#e0574f',my:170,msc:5,bsw:14,msw:1.8})}</g>
    <path id="${p}_tongue" d="M-28,110 C-30,180 -10,250 30,250 C70,250 70,180 48,110 Z" fill="#ec7090" ${OL(6)} opacity="0"/>
    <ellipse id="${p}_gape" cx="0" cy="130" rx="0" ry="0" fill="#3a0b16" ${OL(8)}/>
    <g id="${p}_cheeks" opacity="0"><ellipse cx="-120" cy="120" rx="70" ry="58" fill="#ef7f86" ${OL(7)}/><ellipse cx="120" cy="120" rx="70" ry="58" fill="#ef7f86" ${OL(7)}/><ellipse cx="-138" cy="100" rx="20" ry="12" fill="#fff" opacity=".45"/><ellipse cx="102" cy="100" rx="20" ry="12" fill="#fff" opacity=".45"/><path d="M-40,130 Q0,118 40,130" fill="none" stroke="${K}" stroke-width="9" stroke-linecap="round"/></g>
    <g id="${p}_pk" opacity="0" transform="translate(0,140)"><ellipse rx="74" ry="64" fill="#c8404f" ${OL(9)}/><ellipse rx="40" ry="32" fill="#3a0b16"/><path d="M-44,-36 q30,-16 60,-6" stroke="#ff9aa6" stroke-width="8" fill="none" stroke-linecap="round"/></g></g></g>`;}
function poseMuscle(p,T,{state='tired',talk=0,gape=0,chew=0,blink=null,pump=0}={}){
  const tired=state==='tired';$(p+'_body').setAttribute('transform',`scale(${(1+pump*.05).toFixed(3)},${(1-pump*.02).toFixed(3)}) translate(0,${(tired?Math.sin(T*1.2)*6:0).toFixed(1)})`);
  if(tired)faceSet(p,{ex:52,ey:66,dx:.1,dy:.45,lid:.55,blink:blink===null?blinkK(T,1.7):blink,bx:82,by:-90,bw:70,bA:-14,arch:4,talk,mw:16,mood:-.8,T,seed:5});
  else if(state==='chew'){faceSet(p,{ex:52,ey:66,dx:0,dy:0,lid:.9,blink:0,bx:82,by:-80,bw:70,bA:6,arch:6,talk:Math.abs(Math.sin(T*14))*.6,mw:16,mood:.3,T,seed:5});}
  else if(state==='closed')faceSet(p,{ex:52,ey:66,lid:1,blink:1,bx:82,by:-84,bw:70,bA:0,arch:8,talk:0,mw:16,mood:.4,T,seed:5});
  else faceSet(p,{ex:52,ey:66,dx:.2,dy:-.1,lid:0,blink:blink===null?blinkK(T,1.7):blink,bx:82,by:-110,bw:76,bA:24,arch:2,talk,mw:18,mood:.9,T,seed:5,small:true});
  $(p+'_tongue').setAttribute('opacity',tired&&talk<.2&&!gape?1:0);$(p+'_tongue').setAttribute('transform',`rotate(${Math.sin(T*2)*4},10,110)`);
  $(p+'_gape').setAttribute('rx',(gape*120).toFixed(1));$(p+'_gape').setAttribute('ry',(gape*110).toFixed(1));
  const hold=state==='hold',spit=state==='spit';if(hold)faceSet(p,{ex:52,ey:66,lid:1,blink:1,bx:82,by:-96,bw:70,bA:-18,arch:2,talk:0,mw:16,mood:0,T,seed:5});
  if(spit)faceSet(p,{ex:52,ey:66,dx:-.5,dy:.3,lid:0,blink:0,bx:82,by:-118,bw:70,bA:20,arch:2,talk:0,mw:16,mood:0,T,seed:5,small:true});
  show(p+'_cheeks',hold?1:0);$(p+'_cheeks').setAttribute('transform',hold?`translate(0,0) scale(${(1+Math.sin(T*18)*.03).toFixed(3)})`:'');
  show(p+'_pk',spit?1:0);$(p+'_pk').setAttribute('transform',`translate(0,140) scale(${spit?(1+Math.sin(T*30)*.05).toFixed(3):1})`);
  $(p+'_m').parentNode.setAttribute('opacity',(gape>.05||hold||spit)?0:1);}

// ---------------- CO2: puffy grey cloud on stick legs, origin = feet ----------------
function co2SVG(p){const cs=[[0,-130,72],[-62,-100,56],[62,-100,56],[-36,-160,52],[42,-164,54],[0,-70,60],[-70,-60,40],[70,-60,40]];
  return `<g id="${p}"><path id="${p}_lg" d="M-26,-40 L-30,0 M26,-40 L30,0" stroke="${K}" stroke-width="16" stroke-linecap="round" fill="none"/><path d="M-26,-40 L-30,0 M26,-40 L30,0" stroke="#7b7d88" stroke-width="7" stroke-linecap="round" fill="none"/>
   <g id="${p}_bd">${cs.map(([x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${K}" stroke="${K}" stroke-width="14"/>`).join('')}${cs.map(([x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r}" fill="#9a9caa"/>`).join('')}
    ${[[-30,-178,30],[30,-182,32],[-70,-120,22]].map(([x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r}" fill="#c9cbd6" opacity=".8"/>`).join('')}
    <g transform="translate(0,-118)">${faceSVG(p,{ex:22,ey:26,gap:28,lid:'#9a9caa',my:46,msc:1.5,bsw:6,msw:2.8})}</g>
    <g id="${p}_arm"></g></g></g>`;}
function poseCO2(p,T,{talk=0,dx=0,dy=0,lid=.42,mood=.2,blink=null,wave=0,walk=0,hop=0,closed=false,shake=0,shx=124}={}){
  const b=$(p+'_bd');b.setAttribute('transform',`translate(0,${(-hop+(walk?-Math.abs(Math.sin(T*10))*8:Math.sin(T*2)*2)).toFixed(1)})`);
  faceSet(p,{ex:22,ey:26,dx,dy,lid:closed?1:lid,blink:closed?1:(blink===null?blinkK(T,2.6):blink),bx:28,by:-34,bw:24,bA:-6,arch:4,talk,mw:11,mood,T,seed:6,pcol:'#c0392b'});
  ['_eL','_eR'].forEach(s=>{const e=$(p+s);if(e)e.querySelector('ellipse').setAttribute('fill','#f3e9a8');});
  const sy=-92+Math.sin(T*16)*9,sd=`M86,-84 Q${((86+shx)/2).toFixed(0)},-76 ${shx},${sy.toFixed(1)}`;
  $(p+'_arm').innerHTML=wave?`<path d="M80,-110 Q130,-150 ${130+Math.sin(T*10)*24},-210" fill="none" stroke="${K}" stroke-width="14" stroke-linecap="round"/><path d="M80,-110 Q130,-150 ${130+Math.sin(T*10)*24},-210" fill="none" stroke="#7b7d88" stroke-width="6" stroke-linecap="round"/>`
    :shake?`<path d="${sd}" fill="none" stroke="${K}" stroke-width="14" stroke-linecap="round"/><path d="${sd}" fill="none" stroke="#7b7d88" stroke-width="6" stroke-linecap="round"/><circle cx="${shx}" cy="${sy.toFixed(1)}" r="13" fill="#9a9caa" ${OL(4)}/>`:'';}

// ---------------- H2O: glossy blue drop with a splash crown, origin = feet ----------------
function h2oSVG(p){const body='M0,-262 C36,-208 96,-150 96,-100 C96,-44 52,-14 0,-14 C-52,-14 -96,-44 -96,-100 C-96,-150 -36,-208 0,-262 Z';
  return `<g id="${p}"><path id="${p}_lg" d="M-26,-22 L-30,0 M26,-22 L30,0" stroke="${K}" stroke-width="14" stroke-linecap="round" fill="none"/><path d="M-26,-22 L-30,0 M26,-22 L30,0" stroke="#3a8fd0" stroke-width="6" stroke-linecap="round" fill="none"/>
   <g id="${p}_bd"><path d="${body}" fill="${RG([[0,'#e6f7ff'],[.35,'#8fd6fb'],[.8,'#4aa8e6'],[1,'#2a78c0']],.38,.4,.8)}" ${OL(7)}/>
    <path d="M-14,-262 C-30,-280 -18,-300 -2,-292 M10,-270 C20,-292 40,-288 34,-272" fill="none" stroke="${K}" stroke-width="7" stroke-linecap="round"/><path d="M-14,-262 C-30,-280 -18,-300 -2,-292 M10,-270 C20,-292 40,-288 34,-272" fill="none" stroke="#8fd6fb" stroke-width="3" stroke-linecap="round"/>
    <ellipse cx="-50" cy="-130" rx="14" ry="36" fill="#fff" opacity=".75" transform="rotate(18,-50,-130)"/>
    <g transform="translate(0,-112)">${faceSVG(p,{ex:23,ey:31,gap:31,lid:'#8fd6fb',my:52,msc:1.6,bsw:6,msw:2.8})}</g>
    <g id="${p}_arm"></g></g></g>`;}
function poseH2O(p,T,{talk=0,dx=0,dy=0,lid=0,mood=.6,blink=null,smirk=0,walk=0,shake=0,closedHappy=false,bA=-6,arch=8,shx=-150}={}){
  $(p+'_bd').setAttribute('transform',`translate(0,${(walk?-Math.abs(Math.sin(T*10))*8:Math.sin(T*2.2)*2).toFixed(1)})`);
  faceSet(p,{ex:23,ey:31,dx,dy,lid:closedHappy?1:lid,blink:closedHappy?1:(blink===null?blinkK(T,.3):blink),bx:31,by:-44,bw:26,bA:smirk?-14:bA,arch:smirk?2:arch,talk,mw:12,mood,T,seed:7,lidTilt:smirk?14:0});
  const hy=-92+Math.sin(T*16)*9,hd=`M-82,-80 Q${((-82+shx)/2).toFixed(0)},-74 ${shx},${hy.toFixed(1)}`;
  $(p+'_arm').innerHTML=shake?`<path d="${hd}" fill="none" stroke="${K}" stroke-width="14" stroke-linecap="round"/><path d="${hd}" fill="none" stroke="#3a8fd0" stroke-width="6" stroke-linecap="round"/><circle cx="${shx}" cy="${hy.toFixed(1)}" r="12" fill="#8fd6fb" ${OL(4)}/>`:'';}

// ---------------- the lung workers: speckled blue-teal pears, origin = feet ----------------
function lungWorkerSVG(p){const body='M0,-300 C70,-300 92,-226 100,-150 C112,-64 96,0 0,0 C-96,0 -112,-64 -100,-150 C-92,-226 -70,-300 0,-300 Z';const r=(()=>{let s=p.length*97+13;return()=>(s=s*16807%2147483647)/2147483647;})();
  let sp='';for(let i=0;i<9;i++){const a=r()*Math.PI*2,rr=Math.sqrt(r())*.85;sp+=`<circle cx="${(Math.cos(a)*rr*90).toFixed(0)}" cy="${(-140+Math.sin(a)*rr*130).toFixed(0)}" r="${(3+r()*5).toFixed(1)}" fill="#3f7fa2" opacity=".35"/>`;}
  return `<g id="${p}"><g id="${p}_bd"><path d="${body}" fill="${RG([[0,'#a8dcef'],[.4,'#5fa8c9'],[1,'#2f6f94']],.38,.3,.8)}" ${OL(7)}/>${sp}<ellipse cx="-50" cy="-220" rx="14" ry="28" fill="#fff" opacity=".5" transform="rotate(20,-50,-220)"/>
   <g transform="translate(0,-210)">${faceSVG(p,{ex:21,ey:26,gap:30,lid:'#5fa8c9',my:58,msc:1.8,bsw:6,msw:2.8})}</g><g id="${p}_arm"></g></g>
   <g id="${p}_feet"><ellipse cx="-44" cy="-4" rx="34" ry="14" fill="#2f6f94" ${OL(5)}/><ellipse cx="44" cy="-4" rx="34" ry="14" fill="#2f6f94" ${OL(5)}/></g></g>`;}
function poseLW(p,T,{talk=0,dx=0,dy=0,mood=.9,laugh=0,remote=false,press=0,walk=0,hug=0,hugL=0}={}){
  const lb=laugh?Math.abs(Math.sin(T*14))*12:0;$(p+'_bd').setAttribute('transform',`translate(0,${(-lb+(walk?-Math.abs(Math.sin(T*10))*8:0)).toFixed(1)}) rotate(${laugh?Math.sin(T*7)*4:0},0,0)`);
  faceSet(p,{ex:21,ey:26,dx,dy,lid:laugh?.6:.15,blink:laugh?0:blinkK(T,1.3),bx:30,by:-38,bw:26,bA:-16,arch:3,talk:laugh?Math.max(talk,.8):talk,mw:13,mood,T,seed:8});
  const sw=walk?Math.sin(T*10)*14:Math.sin(T*2.2)*4,arm=(d,hx,hy)=>`<path d="${d}" fill="none" stroke="${K}" stroke-width="22" stroke-linecap="round"/><path d="${d}" fill="none" stroke="#5fa8c9" stroke-width="12" stroke-linecap="round"/><circle cx="${hx}" cy="${hy}" r="17" fill="#6fb6d6" ${OL(5)}/>`;
  let a='';
  if(remote){// both hands hold a big grey remote in front of the belly; the right thumb presses the red button
    a+=`<g transform="translate(0,-108)"><rect x="-44" y="-60" width="88" height="120" rx="16" fill="#9aa0a8" ${OL(6)}/><rect x="-30" y="12" width="60" height="30" rx="6" fill="#7b818a"/><circle cx="-14" cy="27" r="6" fill="#5b616a"/><circle cx="14" cy="27" r="6" fill="#5b616a"/>
      <ellipse cx="0" cy="${(-22+press*5).toFixed(1)}" rx="28" ry="${(20-press*6).toFixed(1)}" fill="#e02626" ${OL(5)}/><ellipse cx="-8" cy="${(-30+press*5).toFixed(1)}" rx="9" ry="5" fill="#ff9a9a" opacity="${press?0:.8}"/></g>`
     +arm(`M-86,-150 Q-96,-110 -52,-104`,-50,-104)+arm(`M86,-150 Q90,${-150+press*14} ${(30-press*24).toFixed(0)},${(-150+press*14).toFixed(0)}`,(30-press*24).toFixed(0),(-148+press*14).toFixed(0));}
  else if(hug){// right arm around the neighbour's shoulders
    a+=arm(`M-86,-150 Q-120,${-110+sw} -112,${-70+sw}`,-112,(-70+sw).toFixed(0))+arm(`M86,-160 Q170,-200 230,-150`,230,-150);}
  else if(hugL){a+=arm(`M-86,-160 Q-170,-200 -230,-150`,-230,-150)+arm(`M86,-150 Q120,${-110-sw} 112,${-70-sw}`,112,(-70-sw).toFixed(0));}
  else a+=arm(`M-86,-150 Q-120,${-110+sw} -112,${-70+sw}`,-112,(-70+sw).toFixed(0))+arm(`M86,-150 Q120,${-110-sw} 112,${-70-sw}`,112,(-70-sw).toFixed(0));
  $(p+'_arm').innerHTML=a;if(laugh){$(p+'_arm').setAttribute('transform',`translate(0,${(-lb*.3).toFixed(1)})`);}}

// ---------------- the red retro van (side view, facing right), origin = ground centre ----------------
function vanSVG(p){const body='M-350,-60 L-350,-290 C-350,-320 -330,-330 -300,-330 L200,-330 C262,-330 296,-306 316,-266 L352,-170 L352,-64 C352,-44 340,-32 320,-32 L-330,-32 C-345,-32 -350,-45 -350,-60 Z';
  const win=(id,x0,x1,y0,y1,slant=0)=>{const c='vc'+(GID++);const d=`M${x0},${y1} L${x0},${y0+12} Q${x0},${y0} ${x0+12},${y0} L${x1-slant},${y0} L${x1},${y1} Z`;DEFS+=`<clipPath id="${c}"><path d="${d}"/></clipPath>`;
    return `<path d="${d}" fill="#4a0c14"/><g clip-path="url(#${c})"><g id="${p}_${id}"></g><path d="M${x0+20},${y1} L${x0+70},${y0}" stroke="#fff" stroke-width="14" opacity=".12"/></g><path d="${d}" fill="none" ${OL(7)}/>`;};
  const wheel=(x)=>`<g transform="translate(${x},-36)"><circle r="64" fill="#1e1e22" ${OL(6)}/><circle r="34" fill="#b9bec6" ${OL(4)}/><g class="spk">${[0,72,144,216,288].map(a=>`<circle cx="${(Math.cos(a*Math.PI/180)*20).toFixed(1)}" cy="${(Math.sin(a*Math.PI/180)*20).toFixed(1)}" r="5" fill="#6a6f78"/>`).join('')}</g></g>`;
  return `<g id="${p}"><ellipse cx="0" cy="0" rx="380" ry="22" fill="#000" opacity=".22"/>
   <g id="${p}_rack"><path d="M-300,-330 L-300,-352 M220,-330 L220,-352 M-310,-352 H230" stroke="${K}" stroke-width="10" fill="none"/>
    <rect x="-280" y="-430" width="170" height="80" rx="18" fill="#c81d2a" ${OL(6)}/><rect x="-90" y="-450" width="190" height="100" rx="20" fill="#b31523" ${OL(6)}/><rect x="110" y="-410" width="110" height="60" rx="14" fill="#d6283a" ${OL(6)}/>
    <path d="M-195,-432 V-352 M5,-452 V-352 M165,-412 V-352 M-290,-395 C-150,-420 60,-430 230,-385" stroke="#efe0b8" stroke-width="6" fill="none"/></g>
   <path d="${body}" fill="${LG([[0,'#ff5562'],[.45,'#D90429'],[1,'#8a0012']])}" ${OL(8)}/>
   <path d="M-350,-150 H352 V-120 H-350 Z" fill="#f4e3c8" ${OL(5)}/>
   ${win('wR',-320,-140,-300,-180)}${win('wM',-120,90,-300,-180)}${win('wD',110,300,-300,-180,60)}
   <rect x="-118" y="-176" width="206" height="136" rx="10" fill="#2a0508" ${OL(6)}/>
   <g id="${p}_door"><rect x="-118" y="-176" width="206" height="136" rx="10" fill="${LG([[0,'#f04452'],[1,'#a80a1c']])}" ${OL(6)}/><path d="M-118,-150 H88 V-120 H-118 Z" fill="#f4e3c8" ${OL(4)}/><rect x="56" y="-112" width="24" height="10" rx="4" fill="#d9dde2" ${OL(3)}/></g>
   <rect x="330" y="-120" width="24" height="40" rx="8" fill="#ffe27a" ${OL(5)}/><rect x="-366" y="-70" width="40" height="30" rx="6" fill="#9aa0a8" ${OL(5)}/><rect x="330" y="-66" width="34" height="30" rx="6" fill="#9aa0a8" ${OL(5)}/>
   <path d="M-340,-280 C-200,-300 100,-300 200,-320" stroke="#fff" stroke-width="10" fill="none" opacity=".25" stroke-linecap="round"/>
   ${wheel(-215)}${wheel(225)}</g>`;}
function poseVan(p,T,{spin=0,bounce=0,door=0}={}){$(p).querySelectorAll('.spk').forEach(e=>e.setAttribute('transform',`rotate(${(spin*57)%360})`));const d=$(p+'_door');if(d)d.setAttribute('transform',`translate(${(-door*200).toFixed(1)},0)`);}
// small heads that sit in the van windows (local coords: window centre)
function winHeads(p){return {
  wD:`<g transform="translate(178,-140) scale(.55)">${bloodSVG(p+'vb')}</g><g transform="translate(275,-150)"><circle r="44" fill="none" stroke="${K}" stroke-width="14"/><circle r="44" fill="none" stroke="#555" stroke-width="6"/></g>`,
  wM:`<g transform="translate(-15,-150) scale(.55)">${h2oSVG(p+'vh')}</g>`,
  wR:`<g transform="translate(-230,-165) scale(.55)">${co2SVG(p+'vc')}</g>`};}
// lungs sign: a fleshy stone block with blue lungs
function lungSignSVG(){return `<g><rect x="-110" y="-76" width="220" height="152" rx="26" fill="${RG([[0,'#e8a090'],[.6,'#c27464'],[1,'#8a4a40']])}" ${OL(7)}/>
  <path d="M-6,-50 V-6 M-6,-6 C-20,4 -30,10 -40,20 M-6,-6 C8,4 18,10 28,20" stroke="#2f6f9a" stroke-width="9" fill="none" stroke-linecap="round"/>
  <path d="M-22,-12 C-60,-20 -82,20 -74,52 C-68,70 -30,66 -20,40 Z" fill="#5ab4e6" ${OL(5)}/><path d="M10,-12 C48,-20 70,20 62,52 C56,70 18,66 8,40 Z" fill="#5ab4e6" ${OL(5)}/></g>`;}
