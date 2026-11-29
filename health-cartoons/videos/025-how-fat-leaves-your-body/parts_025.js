// =============== 025: "How fat actually leaves your body" - 16:9, shots at the reference's cut times ===============
const E=D.ev, ST=D.start, END=D.end;
//__VISEME__
const svg=$('S');
const img=(id,n)=>`<image id="${id}" href="plates/${n}.png" x="0" y="0" width="1920" height="1080" preserveAspectRatio="none"/>`;
const g=(id,inner,t='')=>`<g id="${id}" ${t?`transform="${t}"`:''}>${inner}</g>`;
const label=(id,txt,x,y)=>`<g id="${id}" opacity="0" transform="translate(${x},${y})"><rect x="-86" y="-50" width="172" height="92" rx="26" fill="#fff" ${OL(6)}/><path d="M-14,40 L0,64 L16,40" fill="#fff" ${OL(6)}/><path d="M-12,38 H14" stroke="#fff" stroke-width="8"/><text x="0" y="22" text-anchor="middle" style="font-family:LG,sans-serif;font-size:58px" fill="#22223a">${txt}</text></g>`;
const puff=(id)=>`<g id="${id}" opacity="0">${[[0,0,46],[-44,10,32],[44,8,34],[-20,-34,30],[26,-30,28]].map(([x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r}" fill="#fff" ${OL(5)}/>`).join('')}${[[0,0,46],[-44,10,32],[44,8,34],[-20,-34,30],[26,-30,28]].map(([x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r-3}" fill="#fff"/>`).join('')}</g>`;
// ---------------- sets ----------------
const S_ROOM=g('sRoom',img('sRoom_bg','room')+g('exA',exerciserSVG('xa'),'translate(820,500) scale(1.05)'));
const S_ROOMY=g('sRoomY',img('sRoomY_bg','roomY')+g('exY',exerciserSVG('xy',true),'translate(820,500) scale(1.05)')+`
  <g id="glow" opacity="0"><circle cx="872" cy="395" r="150" fill="#ff9a2e" opacity=".55" filter="url(#glow)"/><path d="M872,300 L895,372 L968,395 L895,418 L872,490 L849,418 L776,395 L849,372 Z" fill="#ffd76a"/><circle cx="872" cy="395" r="40" fill="#fff6cf"/></g>
  <path id="arrow" d="M900,380 C1010,330 1120,250 1215,175" fill="none" stroke="#2a1a0a" stroke-width="44" stroke-linecap="round" opacity="0"/><path id="arrow2" d="M900,380 C1010,330 1120,250 1215,175" fill="none" stroke="#FFE600" stroke-width="30" stroke-linecap="round" opacity="0"/>
  <path id="arrowH" d="M1180,140 L1275,140 L1240,230 Z" fill="#FFE600" ${OL(6)} opacity="0"/>
  <g id="icCloud" opacity="0" transform="translate(1340,140)">${[[0,0,48],[-46,14,34],[46,12,36],[-20,-30,32],[26,-28,30]].map(([x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r}" fill="#8a8f98" ${OL(5)}/>`).join('')}${[[0,0,45],[-46,14,31],[46,12,33],[-20,-30,29],[26,-28,27]].map(([x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r}" fill="#9ea3ac"/>`).join('')}</g>
  <g id="icDrop" opacity="0" transform="translate(1480,250)"><path d="M0,-70 C24,-36 52,-6 52,24 C52,56 28,74 0,74 C-28,74 -52,56 -52,24 C-52,-6 -24,-36 0,-70 Z" fill="#4cc9f0" ${OL(6)}/><ellipse cx="-20" cy="10" rx="9" ry="20" fill="#fff" opacity=".7"/></g>`);
const S_ROOMCU=g('sRoomCU',img('sRoomCU_bg','room_blur')+g('exH',exHeadSVG('xh'),'translate(800,560) scale(1.32)')+g('cuCO2',co2SVG('cc'))+g('cuPuff',puff('cuPf'))+g('cuH2O',h2oSVG('hf')));
// the sweat-drop shot: a side close-up of the rider's shoulder and bent arm (head and ear top-left, hand on the grey handlebar right),
// so the viewer reads "his arm" at once. The drop slides down the upper arm and drips off the elbow.
const ARM_SK=RG([[0,'#ffd08a'],[.45,SKIN],[1,SKIN_D]],.35,.3,.9);
const S_SKIN=g('sSkin',img('sSkin_bg','room_blur')+`<g id="armW">
  <path d="M-60,-60 H470 C560,120 600,330 560,560 C520,800 470,960 430,1140 H-60 Z" fill="${RG([[0,'#ffcf86'],[.6,SKIN],[1,SKIN_D]],.3,.3,1)}" ${OL(12)}/>
  <path d="M60,520 C120,700 160,860 170,1100" fill="none" stroke="${SKIN_D}" stroke-width="40" stroke-linecap="round" opacity=".35"/>
  <path d="${limbD([[1000,880],[1460,790],[1960,700]],[250,215,190])}" fill="${ARM_SK}" ${OL(12)}/>
  <path d="M1060,800 C1300,730 1600,690 1900,640" fill="none" stroke="#ffe0a8" stroke-width="22" stroke-linecap="round" opacity=".55"/>
  <g transform="translate(1860,705)"><rect x="-40" y="-150" width="120" height="300" rx="40" fill="#5c6168" ${OL(10)}/><rect x="-28" y="-140" width="40" height="280" rx="18" fill="#8d949c"/>
   <path d="M-70,-90 C-20,-120 40,-110 60,-80 L60,90 C30,120 -30,120 -70,90 Z" fill="${SKIN}" ${OL(10)}/>${[-60,-15,30,75].map(y=>`<path d="M-10,${y} C20,${y-6} 46,${y} 60,${y+12}" fill="none" stroke="${SKIN_D}" stroke-width="7" stroke-linecap="round"/>`).join('')}</g>
  <path d="${limbD([[700,190],[850,530],[1000,880]],[470,350,270])}" fill="${ARM_SK}" ${OL(12)}/>
  <circle cx="690" cy="200" r="236" fill="${ARM_SK}"/><path d="M470,120 C520,0 640,-40 760,-30 C900,-10 950,120 930,260" fill="none" ${OL(12)}/>
  <path d="M560,240 C620,170 700,150 790,170" fill="none" stroke="#ffe0a8" stroke-width="26" stroke-linecap="round" opacity=".6"/>
  <path d="M560,420 C640,470 760,470 860,420" fill="none" stroke="${SKIN_D}" stroke-width="12" stroke-linecap="round" opacity=".55"/>
  <path d="M620,330 C680,520 760,700 860,860" fill="none" stroke="#ffe0a8" stroke-width="46" stroke-linecap="round" opacity=".2"/>
  <path d="M1040,820 C1080,860 1090,900 1080,940" fill="none" stroke="${SKIN_D}" stroke-width="12" stroke-linecap="round" opacity=".7"/>
  <circle cx="230" cy="-150" r="330" fill="${RG([[0,'#ffd08a'],[.5,SKIN],[1,SKIN_D]],.3,.3,.9)}" ${OL(12)}/>
  <path d="M400,40 C470,10 500,90 470,140 C450,170 410,160 404,130" fill="${SKIN}" ${OL(9)}/><path d="M430,70 C455,70 460,110 440,126" fill="none" stroke="${SKIN_D}" stroke-width="7" stroke-linecap="round"/>
  ${sweatDrop(300,90,2.2)}${sweatDrop(150,160,1.8)}${sweatDrop(520,330,1.6)}</g>
  <path id="skTrail" fill="none" stroke="#fff4dc" stroke-width="34" stroke-linecap="round" opacity=".6"/>`+g('skH2O',h2oSVG('hs'))+`<g id="skDrops"></g>`);
const S_FLOOR=g('sFloor',img('sFloor_bg','floor')+`<g id="flPudW" opacity="0" transform="translate(960,992)"><ellipse id="flPud" rx="1" ry="1" fill="${RG([[0,'#d9f3ff'],[.5,'#8fd6fb'],[1,'#4aa8e6']],.4,.4,.8)}" ${OL(5)}/>
   <g id="flFace" opacity="0"><path d="M-46,-4 q14,-14 28,0 M18,-4 q14,-14 28,0" fill="none" stroke="${K}" stroke-width="6" stroke-linecap="round"/><path d="M-20,8 q20,18 40,0" fill="#e2707a" ${OL(5)}/></g></g>`+g('flH2O',h2oSVG('hl'))+`<g id="flSplash"></g>`);
const HEART='M0,16 C-34,-6 -28,-38 -9,-34 C-3,-33 0,-27 0,-23 C0,-27 3,-33 9,-34 C28,-38 34,-6 0,16 Z';
const ORB=`<circle r="58" fill="${RG([[0,'#fff6d6'],[.4,'#ffb43c'],[1,'#d96a10']],.35,.3,.8)}" ${OL(7)}/><ellipse cx="-18" cy="-22" rx="16" ry="10" fill="#fff" opacity=".8"/>`;
const S_FAT=g('sFat',img('sFat_bg','fat')+`<g id="fatDoor"></g>`+g('lfW',lordFatSVG('lf'),'translate(1380,1010) scale(1.15)')+g('faW',faSVG('fa'))+g('blW',bloodSVG('bl'))
  +`<g id="lfFootW" transform="translate(1380,1010) scale(1.15)"></g><g id="faOrb" opacity="0">${ORB}</g><g id="kissArms"></g>
  <g id="kissFx" opacity="0"><path d="${HEART}" transform="scale(2.2)" fill="#ff4d6d" ${OL(3)}/><path d="${HEART}" transform="translate(-58,30) scale(1.1)" fill="#ff8fa3" ${OL(3)}/>
   <text x="70" y="-30" text-anchor="middle" style="font-family:LG,sans-serif;font-size:64px;paint-order:stroke;stroke:#141414;stroke-width:12px;stroke-linejoin:round" fill="#fff">MWAH!</text></g>`);
const ARCH=(x0,x1,y0,y1)=>{const cx=(x0+x1)/2,r=(x1-x0)/2;return `M${x0},${y1} L${x0},${y0+r} C${x0},${y0+r*.3} ${cx-r*.55},${y0} ${cx},${y0} C${cx+r*.55},${y0} ${x1},${y0+r*.3} ${x1},${y0+r} L${x1},${y1} Z`;};
const MDOOR=`<g id="musDoorW"><path d="${ARCH(56,364,226,812)}" fill="#4a1020"/><path d="${ARCH(56,364,226,812)}" fill="none" stroke="#c95a6a" stroke-width="30"/><path d="${ARCH(56,364,226,812)}" fill="none" stroke="${K}" stroke-width="7"/>
  ${[0,1,2,3,4,5,6].map(i=>`<path d="M${70+i*2},${300+i*70} q-20,30 0,60" stroke="#e07a88" stroke-width="7" fill="none" opacity=".55" stroke-linecap="round"/><path d="M${350-i*2},${300+i*70} q20,30 0,60" stroke="#e07a88" stroke-width="7" fill="none" opacity=".55" stroke-linecap="round"/>`).join('')}
  <path d="${ARCH(92,328,262,812)}" fill="#1a0408"/><ellipse id="musGlow" cx="210" cy="640" rx="70" ry="150" fill="#ff8a6a" opacity="0" filter="url(#glow)"/>
  <g id="musLeaf"><path d="${ARCH(92,328,262,812)}" fill="${LG([[0,'#a8384c'],[1,'#5e1a2e']],1,0)}" ${OL(7)}/>
   ${[-3,-2,-1,0,1,2,3].map(i=>`<path d="M${210+i*30},${300+Math.abs(i)*14} C${210+i*34},500 ${210+i*34},650 ${210+i*30},800" stroke="#7a2238" stroke-width="7" fill="none" opacity=".7"/>`).join('')}
   <circle cx="210" cy="440" r="70" fill="${RG([[0,'#ffe39a'],[.5,'#d9a441'],[1,'#8a5a1a']],.35,.3,.8)}" ${OL(7)}/><circle cx="210" cy="440" r="47" fill="${RG([[0,'#5a3040'],[1,'#1e0a10']],.4,.35,.8)}" ${OL(5)}/>
   <path d="M184,416 q16,-14 34,-8" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" opacity=".55"/>${[0,1,2,3,4,5,6,7].map(i=>`<circle cx="${(210+Math.cos(i*Math.PI/4)*59).toFixed(1)}" cy="${(440+Math.sin(i*Math.PI/4)*59).toFixed(1)}" r="5" fill="#6a4a1a"/>`).join('')}
   <rect x="290" y="560" width="22" height="70" rx="10" fill="#d9a441" ${OL(4)}/></g></g>`;
const S_MUS=g('sMus',img('sMus_bg','muscle')+g('muW',muscleSVG('mu'),'translate(1500,400) scale(1.18)')+g('vmW',vanSVG('vm'),'translate(330,925) scale(.8)')+`<g id="fmClip">`+g('fmW',faSVG('fm'))+`</g>`+g('bmW',bloodSVG('bm'))+g('cmW',co2SVG('cm'))+g('hmW',h2oSVG('hm'))
  +`<g id="spitFx"></g>`+puff('mPf1')+puff('mPf2')+label('lblC','CO₂',0,0)+label('lblH','H₂O',0,0));
const SP_STARS=Array.from({length:60},(_,i)=>{const x=((i*397)%1500)+210,y=((i*241)%560)+300;return `<circle cx="${x}" cy="${y}" r="${2+(i%3)*1.5}" fill="#fff" opacity="${.4+(i%4)*.15}"/>`;}).join('');
const lab=(id,a,b,ca,cb,sz)=>`<g id="${id}" opacity="0"><text text-anchor="middle" style="font-family:LG,sans-serif;font-size:${sz}px;paint-order:stroke;stroke:#1a1030;stroke-width:14px;stroke-linejoin:round" fill="${ca}"><tspan x="0" dy="0">${a}</tspan><tspan x="0" dy="${sz*.95}" fill="${cb}">${b}</tspan></text></g>`;
const S_SPACE=g('sSpace',img('sSpace_bg','muscle_blur')+`<ellipse cx="960" cy="560" rx="900" ry="470" fill="#e0574f" ${OL(12)}/><ellipse cx="960" cy="600" rx="780" ry="380" fill="#141a4a" ${OL(10)}/>
  <g clip-path="url(#spaceC)"><rect x="0" y="0" width="1920" height="1080" fill="#1b2160"/>${SP_STARS}<path d="M300,1010 C560,850 1360,850 1620,1010 Z" fill="#ec7090" ${OL(9)}/><path d="M960,880 V990" stroke="#c4506e" stroke-width="8" stroke-linecap="round"/><g id="spaceFA"></g>
   ${lab('lab1','BETA','OXIDATION','#FFD23F','#FFD23F',96)}${lab('lab2','ACETYL','CoA','#4CC9F0','#FF5CA8',96)}${lab('lab3','KREBS','CYCLE','#2EE6D6','#FF3EA5',96)}</g>
  <path d="M260,330 C480,250 1440,250 1660,330 L1640,400 C1400,360 520,360 280,400 Z" fill="#fff" ${OL(8)}/>${[0,1,2,3,4,5,6,7].map(i=>`<path d="M${420+i*155},300 V385" stroke="${K}" stroke-width="5"/>`).join('')}`);
const S_BLOOD=g('sBlood',img('sBlood_bg','blood')+`<g id="cellsBack"></g><g id="bubB"></g>`+g('vbW',vanSVG('vb'),'translate(960,820) scale(1.55)')+`<g id="cellsFront"></g>`);
const S_ROAD=g('sRoad',img('sRoad_bg','road')+g('signW',lungSignSVG(),'translate(1355,118) scale(.72)')+`<g id="bubR"></g>`+g('vrW',vanSVG('vr'))+g('crW',co2SVG('cr')));
const S_OFF=g('sOff',img('sOff_bg','office')+g('w2W',lungWorkerSVG('w2'),'translate(1420,830)')+g('coW',co2SVG('co'))+g('w1W',lungWorkerSVG('w1')));
const S_SUC=g('sSuc',img('sSuc_bg','suction')+`<g id="suLines"></g><g id="csClip">`+g('csW',co2SVG('cs'))+`</g>`
  +g('s1W',lungWorkerSVG('s1'))+g('s2W',lungWorkerSVG('s2'))+`<g id="pressFx" opacity="0">${[0,45,90,135,180,225,270,315].map(d=>`<path d="M${(Math.cos(d*Math.PI/180)*44).toFixed(0)},${(Math.sin(d*Math.PI/180)*44).toFixed(0)} L${(Math.cos(d*Math.PI/180)*70).toFixed(0)},${(Math.sin(d*Math.PI/180)*70).toFixed(0)}" stroke="#fff" stroke-width="8" stroke-linecap="round"/>`).join('')}</g>`);
// window heads in the vans
const VH={vm:winHeads('vm'),vb:winHeads('vb'),vr:winHeads('vr')};
const OVER=`<g id="what" opacity="0"><path id="whatStar" fill="#4CC9F0" ${OL(10)}/><path id="whatStar2" fill="#fff"/><text x="0" y="52" text-anchor="middle" style="font-family:LG,sans-serif;font-size:190px;paint-order:stroke;stroke:#141414;stroke-width:26px;stroke-linejoin:round" fill="#fff">WHAT!!?</text></g>
 <g id="hud" opacity="0" transform="translate(70,60)"><text id="hudT" x="0" y="0" style="font-family:LG,sans-serif;font-size:44px;paint-order:stroke;stroke:#141414;stroke-width:10px" fill="#fff">1%</text>
  <rect x="0" y="16" width="250" height="84" rx="12" fill="#1a1a1a" opacity=".35" stroke="#fff" stroke-width="7"/><rect x="252" y="40" width="16" height="36" rx="4" fill="#fff"/><rect id="hudBar" x="12" y="28" width="10" height="60" rx="6" fill="#E63946"/></g>
 <g id="cta" opacity="0" transform="translate(960,330)"><text x="-70" y="40" text-anchor="middle" style="font-family:LG,sans-serif;font-size:128px;paint-order:stroke;stroke:#141414;stroke-width:22px;stroke-linejoin:round" fill="#fff">SUBSCRIBE!</text>
  <path d="M480,-10 H580 V-50 L680,20 L580,90 V50 H480 Z" fill="#FFE600" ${OL(9)}/></g>`;
const ALL=S_ROOM+S_ROOMY+S_ROOMCU+S_SKIN+S_FLOOR+S_FAT+S_MUS+S_SPACE+S_BLOOD+S_ROAD+S_OFF+S_SUC;
DEFS+=`<filter id="glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="22"/></filter><clipPath id="spaceC"><ellipse cx="960" cy="600" rx="775" ry="375"/></clipPath>
 <clipPath id="funnelIn" clipPathUnits="userSpaceOnUse"><rect x="-2000" y="600" width="6000" height="3000"/><ellipse cx="1272" cy="580" rx="84" ry="72"/></clipPath>
 <clipPath id="mouthIn" clipPathUnits="userSpaceOnUse"><rect x="-2000" y="-2000" width="6000" height="2553"/><ellipse cx="1500" cy="553" rx="140" ry="128"/></clipPath>`;
svg.innerHTML=`<defs>${DEFS}</defs><g id="cam">${ALL}</g>${OVER}`;
$('lfFootW').appendChild($('lf_foot'));   // the toe and ring sit in FRONT of Blood, so he can kneel behind the toe and kiss the ring
for(const v of ['vm','vb','vr'])for(const w of ['wD','wM','wR'])$(v+'_'+w).innerHTML=VH[v][w];
const SETS=['sRoom','sRoomY','sRoomCU','sSkin','sFloor','sFat','sMus','sSpace','sBlood','sRoad','sOff','sSuc'];
// ---------------- the shot list (cut times = the reference's) ----------------
const C=(x,y,z)=>()=>[x,y,z];
// v2 beat times that live only in the picture
const KX=794,W0=31.9,W1=33.85,LAND=E.cFA+.3,FORM=E.cFA+.55,FAX=470,BLX=720;
const MOVE=(a,b,t0,t1)=>T=>{const k=eio(P(T,t0,t1));return [lerp(a[0],b[0],k),lerp(a[1],b[1],k),lerp(a[2],b[2],k)];};
const SHOTS=[
 [0,'sRoomCU',C(960,540,1)],[1.45,'sRoom',MOVE([900,420,1.6],[960,540,1],1.45,2.0)],[E.info,'sRoomY',C(960,540,1)],[E.wide1,'sRoom',C(960,540,1.05)],
 [E.zoom,'sRoom',MOVE([960,540,1.05],[923,402,10],E.zoom,E.cave)],
 [E.cave,'sFat',C(560,700,1.6)],[E.cWide,'sFat',C(960,540,1)],[E.cBlood,'sFat',C(330,700,2.6),1],[E.cFat,'sFat',C(1330,330,2),1],[E.cBlood2,'sFat',C(330,700,2.6),1],
 [E.cFat2,'sFat',C(1330,330,2),1],[E.tilt,'sFat',MOVE([1330,330,2],[835,860,2.4],E.tilt,E.tilt+1)],[E.cMed,'sFat',C(600,760,1.7)],[E.kiss-.35,'sFat',C(830,820,2.7)],[E.cFat3,'sFat',C(1330,330,2),1],
 [E.strain,'sFat',C(1340,260,2.6),1],[E.cNavel,'sFat',C(1449,722,4.2),1],[E.cFA,'sFat',C(590,760,1.9)],[E.cShake,'sFat',C(595,790,2.8),1],[E.cWide2,'sFat',C(960,540,1)],
 [E.cBlood3,'sFat',C(680,700,2.6),1],[E.cDoor,'sFat',C(440,640,1.5)],
 [E.room2,'sRoom',C(960,540,1)],[E.room2b,'sRoom',C(900,420,1.5)],
 [E.mDoor,'sMus',C(720,640,1.45)],[E.mWide,'sMus',C(960,540,1)],[E.mCU,'sMus',C(1500,330,2),1],[E.faCU,'sMus',C(700,800,2.6),1],[E.mWide2,'sMus',C(1000,560,1)],
 [E.mChew,'sMus',C(1500,340,2),1],[E.mSpace,'sSpace',C(960,540,1)],[E.mCU2,'sMus',C(1500,340,2),1],[E.pop2,'sMus',C(1010,580,1.12)],[E.mHype,'sMus',C(1500,340,2),1],
 [E.h1,'sMus',C(1500,300,2.5),1],[E.h2,'sMus',C(1470,360,2.1),1],[E.h3,'sMus',C(1520,330,2.3),1],[E.mGroup,'sMus',C(760,760,1.7)],[E.h2oCU,'sMus',C(1010,760,2.8),1],
 [E.shake2,'sMus',C(945,790,2.8),1],[E.mWide3,'sMus',C(960,540,1)],
 [E.drive,'sBlood',C(960,540,1)],
 [E.road,'sRoad',C(960,540,1)],[E.winCU,'sRoad',C(520,650,2.4)],[E.hopOut,'sRoad',C(1100,600,1.15)],[E.h2oCU2,'sRoad',C(625,660,3.2)],[E.drvCU,'sRoad',C(850,650,3)],
 [E.h2oCU3,'sRoad',C(625,660,3.2)],[E.roadWide,'sRoad',C(960,540,1)],[E.sign,'sRoad',C(1355,150,3.4)],
 [E.office,'sOff',C(960,560,1.15)],[E.suction,'sSuc',C(930,620,1.2)],[E.laughCam,'sSuc',C(590,820,2.3)],
 [E.exCU,'sRoomCU',C(960,540,1)],[E.co2CU,'sRoomCU',C(960,540,1)],[E.exCU2,'sRoomCU',C(960,540,1)],[E.skin,'sSkin',C(960,540,1)],[E.fall,'sRoomCU',C(960,540,1)],
 [E.floor,'sFloor',C(960,790,1.4)]];
function shotAt(T){let s=SHOTS[0];for(const x of SHOTS)if(T>=x[0])s=x;return s;}
const BLURNAME={sRoom:'room',sFat:'fat',sMus:'muscle',sRoad:'road'};
const pl=(id,x,y,sx=1,sy=sx,r=0)=>{const e=$(id);if(e)e.setAttribute('transform',`translate(${x.toFixed(1)},${y.toFixed(1)}) rotate(${r.toFixed(1)}) scale(${sx.toFixed(3)},${sy.toFixed(3)})`);};
const vis=(id,on)=>{const e=$(id);if(e)e.setAttribute('display',on?'inline':'none');};
// ---------------- per-set acting ----------------
function rRoom(T){poseExerciser('xa',T,{speed:T>E.room2?9:8.5,look:T>E.zoom?-.2:0});}
function rRoomY(T){poseExerciser('xy',T,{speed:8});
  const gk=eob(P(T,E.glow,E.glow+.3));$('glow').setAttribute('opacity',T>=E.glow?1:0);$('glow').setAttribute('transform',`translate(872,395) scale(${(gk*(1+Math.sin(T*9)*.06)).toFixed(3)}) translate(-872,-395)`);
  const ak=eo(P(T,E.arrow,E.arrow+.45)),len=460;['arrow','arrow2'].forEach(i=>{const e=$(i);e.setAttribute('opacity',T>=E.arrow?1:0);e.setAttribute('stroke-dasharray',`${len*ak} ${len}`);});$('arrowH').setAttribute('opacity',ak>.95?1:0);
  [['icCloud',E.cloud,1340,140],['icDrop',E.drop,1480,250]].forEach(([id,t0,x,y])=>{const k=eob(P(T,t0,t0+.3));$(id).setAttribute('opacity',T>=t0?1:0);$(id).setAttribute('transform',`translate(${x},${y+Math.sin(T*3)*6}) scale(${k.toFixed(3)})`);});}
function rRoomCU(T){
  const exOn=T<E.co2CU||(T>=E.exCU2&&T<E.skin)||T<2;vis('exH',exOn);vis('cuCO2',false);vis('cuPuff',false);vis('cuH2O',false);
  if(exOn){const happy=T>=E.exCU2,pantT=speak('ex',T),exh=T>=E.exhale-.15&&T<E.exhale+.9,talk=happy?speak('ex',T):0;
    const pT=happy?talk:Math.max(pantT,.45+.35*Math.abs(Math.sin(T*6.5)));
    faceSet('xh',{ex:58,ey:78,dx:happy?.2:(T>=E.exhale+.4?.8:.15),dy:happy?-.2:(T>=E.exhale+.4?-.7:.25),lid:happy?.35:.3,blink:blinkK(T,.4),bx:0,by:-120,bw:70,bA:happy?-6:-16,arch:happy?10:4,talk:exh?1:pT,mw:16,mood:happy?.9:-.3,T,seed:2});
    setBrow2('xh_bL',20,-140,70,happy?-4:-16,happy?12:4);setBrow2('xh_bR',160,-132,60,happy?4:-10,happy?10:3);
    $('xh_tongue').setAttribute('opacity',exh?1:0);show('xh_blush',happy?1:0);$('xh_sw').setAttribute('opacity',happy?.4:1);$('xh_sw').setAttribute('transform',`translate(0,${((T*50)%30).toFixed(1)})`);
    $('xh_hd').setAttribute('transform',`translate(0,${(Math.sin(T*(happy?1.4:6.5))*(happy?3:7)).toFixed(1)}) rotate(${(happy?Math.sin(T*1.2)*2:Math.sin(T*3.2)*2).toFixed(1)})`);
    // the exhaled CO2 floats out of the mouth and up to the right
    if(T>=E.exhale&&T<E.co2CU){vis('cuCO2',true);vis('cuPuff',true);const k=eo(P(T,E.exhale,E.exhale+2.2));
      pl('cuCO2',lerp(960,1500,k),lerp(720,330,k)+Math.sin(T*2)*10,lerp(.15,.7,k));poseCO2('cc',T,{lid:.5,mood:.6,talk:speak('co2',T),dx:-.5,dy:.3});
      pl('cuPuff',lerp(960,1080,k),lerp(700,620,k),lerp(.4,1.4,k));show('cuPf',Math.max(0,1-k*1.6));}}
  if(T>=E.co2CU&&T<E.exCU2){vis('cuCO2',true);pl('cuCO2',960+Math.sin(T*.8)*30,820-(T-E.co2CU)*18+Math.sin(T*2)*12,2.3);poseCO2('cc',T,{talk:speak('co2',T),lid:.35,mood:.9,wave:T>ST['36_co2']+1.6,dx:0,dy:.1});}
  if(T>=E.fall){vis('cuH2O',true);const k=P(T,E.fall,E.floor);pl('cuH2O',960,lerp(250,1250,k*k),1.4,1.4,Math.sin(T*6)*6);poseH2O('hf',T,{talk:speak('h2o',T),closedHappy:true,mood:1});}}
function rSkin(T){const form=eob(P(T,E.skin+.1,E.skin+.6));
  // the drop forms on the upper arm, slides down it to the elbow and drips off the elbow
  const path=[[720,380],[800,560],[880,730],[950,880],[992,1004]],k=eio(P(T,E.skin+1.2,E.fall-.7)),seg=k*(path.length-1),i=Math.min(path.length-2,Math.floor(seg)),f=seg-i;
  let x=lerp(path[i][0],path[i+1][0],f),y=lerp(path[i][1],path[i+1][1],f),st=1;const hang=P(T,E.fall-.7,E.fall-.35),off=P(T,E.fall-.35,E.fall);
  if(hang>0&&off<=0){st=1+Math.sin(hang*Math.PI)*.18;}                                   // hangs from the elbow and stretches
  if(off>0){x=lerp(992,1010,off);y=lerp(1004,1320,off*off);}
  pl('skH2O',x,y,form*1.0,form*1.0*(k>0&&k<1?1.06:st),k>0&&k<1?-24:0);poseH2O('hs',T,{talk:speak('h2o',T),mood:.9,dx:.3,dy:.3,closedHappy:speak('h2o',T)<.1&&k>0.2});
  const pts=[];for(let j=0;j<=Math.min(seg,path.length-1);j+=.25){const ii=Math.min(path.length-2,Math.floor(j)),ff=j-ii;pts.push([lerp(path[ii][0],path[ii+1][0],ff),lerp(path[ii][1],path[ii+1][1],ff)-40]);}
  $('skTrail').setAttribute('d',pts.length>1?smooth(pts):'');$('skDrops').innerHTML='';}
function rFloor(T){const fallK=P(T,E.floor+.2,E.splash);const on=T<E.splash;vis('flH2O',on);
  if(on){pl('flH2O',960,lerp(-200,992,fallK*fallK),1.5,1.5*(1+fallK*.18));poseH2O('hl',T,{closedHappy:true,mood:1,talk:speak('h2o',T)});}
  // a crown splash with droplets, then a little puddle that smiles
  const sk=P(T,E.splash,E.splash+.65);let sp='';
  if(T>=E.splash&&sk<1){const R=70+eo(sk)*150,H=Math.sin(Math.min(1,sk*1.6)*Math.PI)*150;
    for(let j=0;j<11;j++){const a=Math.PI+(j/10)*Math.PI,x=960+Math.cos(a)*R,yb=992+Math.sin(a)*R*.22,h=H*(.55+.45*((j*7)%3)/2),tilt=Math.cos(a)*28;
      sp+=`<path transform="translate(${x.toFixed(0)},${yb.toFixed(0)}) rotate(${tilt.toFixed(0)})" d="M-14,0 C-12,${(-h*.5).toFixed(0)} -4,${(-h*.9).toFixed(0)} 0,${(-h).toFixed(0)} C4,${(-h*.9).toFixed(0)} 12,${(-h*.5).toFixed(0)} 14,0 Z" fill="#8fd6fb" ${OL(4)}/>`;}
    for(let j=0;j<8;j++){const a=-Math.PI*(.12+.76*(j/7)),v=420+(j%3)*120,t=sk*.65,dx=Math.cos(a)*v*t,dy=Math.sin(a)*v*t+900*t*t;
      sp+=`<ellipse cx="${(960+dx).toFixed(0)}" cy="${(980+dy).toFixed(0)}" rx="13" ry="17" fill="#bfe8fb" ${OL(4)} opacity="${(1-sk*.6).toFixed(2)}"/>`;}
    for(let j=0;j<11;j++){const a=(j/10)*Math.PI,x=960+Math.cos(a)*R,yb=992+Math.sin(a)*R*.22;sp+=`<ellipse cx="${x.toFixed(0)}" cy="${yb.toFixed(0)}" rx="22" ry="12" fill="#8fd6fb" ${OL(4)}/>`;}}
  $('flSplash').innerHTML=sp;const pu=eo(P(T,E.splash+.05,E.splash+.45));show('flPudW',T>=E.splash?1:0);$('flPud').setAttribute('rx',(pu*150+1).toFixed(0));$('flPud').setAttribute('ry',(pu*30+1).toFixed(0));
  show('flFace',T>=E.splash+.5?1:0);$('flFace').setAttribute('transform',`translate(0,${(-4+Math.sin(T*4)*2).toFixed(1)}) scale(${eob(P(T,E.splash+.5,E.splash+.75)).toFixed(3)})`);}
// ----- the fat cave -----
// where the toe ring is in the set (Lord Fat's foot turns about the heel by foot*20 degrees)
function ringW(foot){const a=foot*20*Math.PI/180,vx=-330,vy=-26,x=150+vx*Math.cos(a)-vy*Math.sin(a),y=20+vx*Math.sin(a)+vy*Math.cos(a);return [1380+1.15*(x-300),1010+1.15*(y-45)];}
function rFat(T){
  const fT=speak('fat',T),bT=speak('blood',T);let arm='rest';if(T>=E.flex&&T<E.orb)arm='flex';if(T>=E.orb&&T<E.cBlood2)arm='orb';
  const look=T>=E.cWide2&&T<E.cDoor?{dx:-.7,dy:.8}:(T>=E.cMed&&T<E.cFat3?{dx:-.6,dy:.9}:{dx:-.4,dy:.4});
  const foot=.23*eo(P(T,E.tilt,E.tilt+.6))*(1-eo(P(T,E.kiss+1.3,E.kiss+1.9)));
  poseLordFat('lf',T,{talk:fT,lid:T>=E.cFat3&&T<E.strain?.9:.5,...look,mood:T>=E.cFat3?.5:-.3,arm,strain:T>=E.strain&&T<E.cNavel+.6?1:0,blink:T>=E.cFat3&&T<E.strain?1:null,bA:T>=E.cFat3?-2:-10,foot});
  show('lf_spk',T>=E.sparkle&&T<E.kiss+1.2?(.6+.4*Math.abs(Math.sin(T*6))):0);$('lf_spk').setAttribute('transform',`scale(${(1+Math.sin(T*8)*.08).toFixed(3)})`);
  // navel: strains and stretches, then the orb squeezes out (pop), flies at the camera and drops
  const st=T>=E.strain&&T<E.pop?P(T,E.strain,E.pop):0,nv=1+st*.3+(st?Math.sin(T*34)*.07:0)+(T>=E.pop&&T<E.pop+.3?(1-P(T,E.pop,E.pop+.3))*.35:0);
  $('lf_navel').setAttribute('transform',`translate(60,-250) scale(${(nv*(1+Math.sin(T*40)*.02*st)).toFixed(3)},${nv.toFixed(3)})`);
  const open=T>=E.strain&&T<E.pop+.35?Math.min(1,st*1.3+(T>=E.pop?1-P(T,E.pop+.1,E.pop+.35):0)):0;$('lf_navIn').setAttribute('rx',(14+open*16).toFixed(1));$('lf_navIn').setAttribute('ry',(22+open*18).toFixed(1));
  const bk=P(T,E.pop,E.pop+.3);show('lf_burst',T>=E.pop&&bk<1?1-bk:0);$('lf_burst').setAttribute('transform',`translate(60,-250) scale(${(.8+bk*.7).toFixed(3)})`);
  const e1=P(T,E.pop,E.pop+.22),e2=P(T,E.pop+.3,E.cFA);show('lf_orb',T>=E.pop&&T<E.cFA?1:0);
  if(T>=E.pop&&T<E.cFA){const sc=eob(e1)*(1+e2*.7),sq=(1-e1)*.35;$('lf_orb').setAttribute('transform',`translate(${(60-e2*40).toFixed(0)},${(-250+e1*20+e2*e2*620).toFixed(0)}) scale(${(sc*(1+sq)).toFixed(3)},${(sc*(1-sq)).toFixed(3)})`);}
  // Blood: door -> pleads -> walks to the toe -> kneels behind it, holds the ring and kisses it -> steps back
  let bx=330,bs=.78,mir=1,opt={talk:bT,dx:.7,dy:-.5,lid:.05,mood:.2,arms:'down'},kissArms='';
  if(T>=E.cBlood&&T<E.cMed)opt={...opt,dx:.6,dy:-.8,arms:T>=E.cBlood2?'plead':'down',mood:T>=E.cBlood2?-.3:.2,bA:T>=E.cBlood2?-14:0,arch:T>=E.cBlood2?10:8};
  const [rx,ry]=ringW(foot);
  if(T>=E.cMed&&T<E.cFA){const wk=P(T,W0,W1);bx=lerp(330,KX,eio(wk));opt={...opt,dx:.9,dy:.1,arms:wk>0&&wk<1?'down':'sigh',walk:wk>0&&wk<1?1:0,mood:-.6,lid:.35,bA:12,arch:2};
    if(T<W0&&T>=ST['08_blood'])opt.lid=.45;
    if(T>=E.kneel&&T<E.kiss+.95){const kn=.5*eo(P(T,E.kneel,E.kneel+.3)),lk=eo(P(T,E.kiss-.32,E.kiss-.05)),on=T>=E.kiss-.12&&T<E.kiss+.7;
      opt={...opt,kneel:kn,arms:'none',lean:3+lk*10,pucker:on?1:0,blink:on?1:null,walk:0,dx:.3,dy:1,mood:-.2,bA:on?-10:8,arch:on?10:4,lid:on?1:.3};
      // the arms reach over the toe and hold the ring (drawn in front of the foot)
      const by=kn*26,sh=[[bx-bs*84,905+bs*(-120+by)],[bx+bs*84,905+bs*(-120+by)]],hL=[rx-26,ry-6],hR=[rx+24,ry+6];
      const arm=(a,h)=>{const d=`M${a[0].toFixed(0)},${a[1].toFixed(0)} Q${((a[0]+h[0])/2).toFixed(0)},${(Math.max(a[1],h[1])+12).toFixed(0)} ${h[0].toFixed(0)},${h[1].toFixed(0)}`;return `<path d="${d}" fill="none" stroke="${K}" stroke-width="14" stroke-linecap="round"/><path d="${d}" fill="none" stroke="${BLD_D}" stroke-width="7" stroke-linecap="round"/><circle cx="${h[0].toFixed(0)}" cy="${h[1].toFixed(0)}" r="11" fill="${BLD}" ${OL(4)}/>`;};
      kissArms=arm(sh[0],hL)+arm(sh[1],hR);}
    if(T>=E.kiss+.95){const up=eo(P(T,E.kiss+.95,E.kiss+1.2));opt={...opt,kneel:.5*(1-up),arms:'down',lean:0,pucker:0,mood:-.3,blink:null,dx:-.5,dy:.2,bA:14,arch:2};
      const bb=P(T,E.kiss+1.25,E.kiss+1.85);bx=lerp(KX,BLX,eio(bb));opt.walk=bb>0&&bb<1?1:0;}}
  $('kissArms').innerHTML=kissArms;
  const kf=P(T,E.kiss,E.kiss+1.1);show('kissFx',T>=E.kiss&&kf<1?Math.min(1,(1-kf)*3):0);if(T>=E.kiss)$('kissFx').setAttribute('transform',`translate(${(rx+120).toFixed(0)},${(ry-190-kf*60).toFixed(0)}) scale(${(eob(P(T,E.kiss,E.kiss+.25))*.9).toFixed(3)})`);
  if(T>=E.cFA){bx=BLX;mir=-1;opt={talk:bT,dx:.5,dy:.4,lid:.05,mood:.4,arms:'down'};if(T>=E.cShake&&T<E.cWide2)opt={...opt,arms:'shake',shx:(BLX-595)/bs,dy:.6};
    if(T<LAND+.15)opt={...opt,dx:.4,dy:-.6+P(T,E.cFA,LAND)*1.4,mood:-.1};
    if(T>=E.cBlood3){opt={...opt,arms:'wave',dx:-.4,dy:-.9,mood:.8};mir=1;}
    if(T>=E.cDoor){const wk=P(T,E.doorOpen,E.exit+.6);bx=lerp(BLX,345,eio(wk));mir=-1;opt={...opt,arms:'down',walk:1,dx:.9,dy:0};}}
  const bIn=P(T,E.exit+.45,E.exit+.75);pl('blW',bx,905-bIn*18,bs*mir*(1-bIn*.25),bs*(1-bIn*.25));$('blW').setAttribute('opacity',(1-bIn).toFixed(2));poseBlood('bl',T,opt);vis('blW',!(T>=E.exit+.75));
  // the orb drops into the wide shot and splats, then forms Fatty Acid
  const fo=T>=E.cFA&&T<LAND;show('faOrb',fo?1:0);if(fo){const q=P(T,E.cFA,LAND);pl('faOrb',FAX,lerp(430,862,q*q),1.05,1.05*(1+q*.15));}
  const faOn=T>=LAND&&T<E.exit+.85;vis('faW',faOn);
  if(faOn){let fx=FAX,sx=1,sy=1;const form=P(T,FORM,FORM+.4);if(T<FORM){const sp=eob(P(T,LAND,LAND+.12));sx=lerp(.6,1.55,sp);sy=lerp(.6,.2,sp);}else{sx=lerp(1.55,1,eob(form));sy=lerp(.2,1,eob(form));}
    if(T>=E.cDoor){const wk=P(T,E.doorOpen,E.exit+.6);fx=lerp(FAX,345,eio(wk));sy*=1+Math.abs(Math.sin(T*10))*.06;}
    const fIn=P(T,E.exit+.55,E.exit+.85);pl('faW',fx,905-fIn*16,.9*(1-fIn*.25),.9*(1-fIn*.25));$('faW').setAttribute('opacity',(1-fIn).toFixed(2));poseFA('fa',T,{talk:speak('fa',T),dx:.6,dy:-.1,sx,sy,arm:T>=E.cShake&&T<E.cWide2?'shake':null,shx:(595-FAX)/.9,blink:T<FORM+.3?1:null});}
  // the plate's door swings open (dark doorway + the leaf turned toward us), both go in, it shuts at the slam
  const dOpen=eo(P(T,E.doorOpen-.2,E.doorOpen+.1))*(1-eo(P(T,E.slam-.18,E.slam)));
  $('fatDoor').innerHTML=dOpen>.01?`<path d="M256,906 L254,420 Q256,406 270,406 L420,410 Q440,412 440,450 L440,902 Z" fill="#2a1406" opacity="${Math.min(1,dOpen*1.5).toFixed(2)}"/>
    <path d="M440,904 L440,414 L${(440+86*dOpen).toFixed(0)},${(414-34*dOpen).toFixed(0)} L${(440+86*dOpen).toFixed(0)},${(904+52*dOpen).toFixed(0)} Z" fill="#f0d29a" stroke="#8a5a22" stroke-width="5" stroke-linejoin="round"/>`:'';}
// ----- the muscle -----
const HUD=[[0,1,'#E63946'],[E.b4,4,'#9EB25D'],[E.b7,7,'#9EB25D'],[E.b54,54,'#38E54D']];
const MOUTH=[1500,553],VAN_DOOR=318;
// boarding: each one walks to the van's side door, hops in, and only THEN shows up in a window
const BOARD={bm:[E.toVan,E.toVan+.8],cm:[E.toVan+.3,E.toVan+1.4],hm:[E.toVan+.5,E.toVan+1.75]};
const boarded=(k,T)=>T>=BOARD[k][1]+.2;
function walkBoard(k,T,x0,sc,y0=905){const [t0,t1]=BOARD[k];const w=P(T,t0,t1),h=P(T,t1,t1+.2);let x=lerp(x0,VAN_DOOR,eio(w)),y=y0,s=sc,op=1;
  if(h>0){y=y0-Math.sin(h*Math.PI*.8)*55-h*20;s=sc*(1-h*.25);op=1-P(T,t1+.1,t1+.2);}return {x,y,s,op,walking:w>0&&w<1};}
function rMus(T){const mT=speak('mus',T);let st='tired',gape=0,pump=0;
  if(T>=E.mWide2&&T<E.gulp+.25)gape=eob(P(T,E.mWide2+.2,E.squash+.3))*(1-P(T,E.gulp+.08,E.gulp+.25));
  if(T>=E.gulp+.1&&T<E.mChew)st='hold';if(T>=E.mChew&&T<E.mSpace)st='chew';if(T>=E.mCU2&&T<E.pop2)st='hold';if(T>=E.pop2&&T<E.pop2+.5)st='spit';if(T>=E.pop2+.5&&T<E.mHype)st='closed';
  if(T>=E.mHype){st='hyped';pump=T>=E.h2&&T<E.mGroup?Math.abs(Math.sin(T*5)):0;}
  poseMuscle('mu',T,{state:st,talk:mT,gape,pump});
  // the porthole door swings open; Fatty Acid and Blood come in TOGETHER
  const faOn=T>=E.faIn&&T<E.gulp+.25;vis('fmW',faOn);$('fmClip').setAttribute('clip-path',T>=E.jump+.3?'url(#mouthIn)':'');
  if(faOn){let x,y,s,sx=1,sy=1;const hk=eo(P(T,E.faIn,E.faIn+.9));x=lerp(730,700,hk);y=lerp(878,905,hk)-Math.sin(hk*Math.PI)*130;s=lerp(.45,.9,hk);
    if(T>=E.squash&&T<E.jump){const q=P(T,E.squash,E.jump);sx=1+q*.3;sy=1-q*.35;}
    if(T>=E.jump){const j=P(T,E.jump,E.gulp),k=eio(j);x=lerp(700,MOUTH[0],k);y=lerp(905,MOUTH[1]+50,j)-Math.sin(j*Math.PI)*400;s=lerp(.9,.55,j);sx=.88;sy=1.15;
      if(T>=E.gulp){const d=P(T,E.gulp,E.gulp+.22);x=MOUTH[0];y=MOUTH[1]+50+d*170;s=.55*(1-d*.3);}}
    pl('fmW',x,y,s,s,T>=E.jump?Math.sin(P(T,E.jump,E.gulp)*Math.PI)*-25:0);poseFA('fm',T,{talk:speak('fa',T),dx:T>=E.jump?.6:(T>=E.mWide?.8:.4),dy:T>=E.jump?.4:-.2,sx,sy,mood:T>=E.jump?1:.6});}
  // Blood walks in right behind Fatty Acid, stays, then boards the van first (he drives)
  const bIn=E.faIn+.3,bOn=T>=bIn&&!(T>=BOARD.bm[1]+.2);vis('bmW',bOn);
  if(bOn){const k=P(T,bIn,bIn+1.3);let bx=lerp(690,520,eio(k)),by=lerp(878,905,eio(k)),sc=lerp(.4,.72,eio(k)),op=1;let opt={talk:speak('blood',T),dx:.8,dy:-.3,arms:'down',walk:k>0&&k<1?1:0};
    if(T>=E.mWide2&&T<E.mChew)opt={...opt,dx:.9,dy:-.5,mood:-.2,arms:T>=E.jump&&T<E.gulp+.4?'plead':'down'};
    if(T>=E.pop2&&T<E.mGroup)opt={...opt,dx:.9,dy:-.2,mood:.6};
    if(T>=BOARD.bm[0]){const w=walkBoard('bm',T,520,.72);bx=w.x;by=w.y;sc=w.s;op=w.op;opt={...opt,walk:w.walking?1:0,dx:-.9,arms:'down'};}
    pl('bmW',bx,by,sc*(T>=BOARD.bm[0]?-1:1),sc);$('bmW').setAttribute('opacity',op.toFixed(2));poseBlood('bm',T,opt);}
  // CO2 and H2O are SPAT out of the Muscle's mouth and land on the floor
  const fly=(t0,x1,s1,spin)=>{const q=P(T,t0,t0+.45),e=eo(q);return {x:lerp(MOUTH[0]-60,x1,e),y:lerp(MOUTH[1]+30,905,q*q)-Math.sin(q*Math.PI)*140,s:lerp(.3,s1,e),r:(1-e)*spin,landed:q>=1};};
  const pOn=T>=E.pop2+.05&&!(T>=BOARD.hm[1]+.2&&T>=BOARD.cm[1]+.2);vis('cmW',pOn&&!(T>=BOARD.cm[1]+.2));vis('hmW',pOn&&!(T>=BOARD.hm[1]+.2));
  if(pOn){const c=fly(E.pop2+.05,860,.78,-540),h=fly(E.pop2+.14,1010,.74,420);let cx=c.x,hx=h.x,cy=c.y,hy=h.y,cs=c.s,hs=h.s,cop=1,hop=1;
    if(T>=E.shake2&&T<E.mWide3){cx=850;hx=1030;}
    if(T>=BOARD.cm[0]){const w=walkBoard('cm',T,860,.78);cx=w.x;cy=w.y;cs=w.s;cop=w.op;}
    if(T>=BOARD.hm[0]){const w=walkBoard('hm',T,1010,.74);hx=w.x;hy=w.y;hs=w.s;hop=w.op;}
    pl('cmW',cx,cy,cs,cs,c.landed?0:c.r);pl('hmW',hx,hy,hs,hs,h.landed?0:h.r);$('cmW').setAttribute('opacity',cop.toFixed(2));$('hmW').setAttribute('opacity',hop.toFixed(2));
    const shk=T>=E.shake2&&T<E.mWide3,cW=T>=BOARD.cm[0]&&T<BOARD.cm[1],hW=T>=BOARD.hm[0]&&T<BOARD.hm[1];
    poseCO2('cm',T,{talk:speak('co2',T),dx:T>=E.h2oCU?.7:-.3,dy:c.landed?0:-.5,walk:cW?1:0,shake:shk?1:0,shx:(947-850)/.78,mood:c.landed?.2:-.6});
    poseH2O('hm',T,{talk:speak('h2o',T),dx:-.6,dy:h.landed?0:-.5,walk:hW?1:0,shake:shk,shx:(947-1030)/.74,mood:h.landed?.6:-.4});}
  // spit spray streaks + small landing dust
  const sp=P(T,E.pop2,E.pop2+.4);$('spitFx').innerHTML=T>=E.pop2&&sp<1?Array.from({length:6},(_,i)=>{const a=(200+i*7)*Math.PI/180,r0=60+sp*260,r1=r0+70+i*10;return `<path d="M${(MOUTH[0]+Math.cos(a)*r0).toFixed(0)},${(MOUTH[1]+30-Math.sin(a)*r0*.6).toFixed(0)} L${(MOUTH[0]+Math.cos(a)*r1).toFixed(0)},${(MOUTH[1]+30-Math.sin(a)*r1*.6).toFixed(0)}" stroke="#fff" stroke-width="${10-i}" stroke-linecap="round" opacity="${(1-sp).toFixed(2)}"/>`;}).join(''):'';
  [['mPf1',860,E.pop2+.5],['mPf2',1010,E.pop2+.59]].forEach(([id,x,t0])=>{const q=P(T,t0,t0+.4);show(id,T>=t0&&q<1?(1-q)*.8:0);$(id).setAttribute('transform',`translate(${x},900) scale(${(.3+q*.6).toFixed(2)},${(.2+q*.3).toFixed(2)})`);});
  [['lblC',E.lblCO2,860,620,E.h2oCU],['lblH',E.lblH2O,1010,640,E.shake2]].forEach(([id,t0,x,y,t1])=>{const on=T>=t0&&T<t1;show(id,on?1:0);if(on)$(id).setAttribute('transform',`translate(${x},${y+Math.sin(T*3)*5}) scale(${eob(P(T,t0,t0+.3)).toFixed(3)})`);});
  vis('vmW',T>=E.mWide3);const dv=eo(P(T,E.toVan-.15,E.toVan+.2))*(1-eo(P(T,BOARD.hm[1]+.25,BOARD.hm[1]+.45)));poseVan('vm',T,{door:dv});
  winPose('vm',T,{blood:boarded('bm',T),co2:boarded('cm',T),h2o:boarded('hm',T)});}
function rSpace(T){[['lab1',E.lab1,600,520],['lab2',E.lab2,1320,500],['lab3',E.lab3,960,650]].forEach(([id,t0,x,y],i)=>{const on=T>=t0;show(id,on?1:0);
  if(on)$(id).setAttribute('transform',`translate(${(x+Math.sin(T*1.6+i)*14).toFixed(0)},${(y+Math.sin(T*2.4+i*2)*10).toFixed(0)}) rotate(${(Math.sin(T*2+i)*4).toFixed(1)}) scale(${(eob(P(T,t0,t0+.3))*.9).toFixed(3)})`);});
  const k=P(T,E.mSpace,E.mCU2);$('spaceFA').innerHTML=`<g transform="translate(${lerp(960,1000,k).toFixed(0)},${lerp(420,780,k).toFixed(0)}) rotate(${(T*120%360).toFixed(0)}) scale(${lerp(.5,.12,k).toFixed(3)})"><circle r="120" fill="#ffcf5a" ${OL(10)}/><circle cx="-40" cy="-30" r="16" fill="#fff"/><circle cx="40" cy="-30" r="16" fill="#fff"/></g>`;}
// ----- the bloodstream ride -----
function cells(T,back){let s='';for(let i=0;i<(back?16:7);i++){const sp=back?(220+((i*53)%140)):(900+((i*97)%400)),sc=back?(.5+((i*31)%40)/100):(1.4+((i*17)%60)/100);
  const x=((2600+((i*733)%2400))-T*sp)%2400-240,y=back?(((i*331)%1000)+40):(((i*211)%300)+(i%2?60:860));
  s+=`<g transform="translate(${x.toFixed(0)},${y}) rotate(${(i*47+T*20*(i%2?1:-1))%360}) scale(${sc.toFixed(2)})" ${back?'':'filter="url(#glow)" opacity=".85"'}><ellipse rx="70" ry="42" fill="#c8262f" ${OL(5)}/><ellipse rx="40" ry="22" fill="#8c121c"/></g>`;}return s;}
function bubbles(T,x0,y0,dir=-1,n=10,rate=1){let s='';for(let i=0;i<n;i++){const q=((T*1.6*rate+i/n)%1);s+=`<circle cx="${(x0+dir*q*360+Math.sin(T*5+i)*14).toFixed(0)}" cy="${(y0-q*60+Math.sin(i*3)*30).toFixed(0)}" r="${(8+q*14).toFixed(1)}" fill="#fff" fill-opacity=".25" stroke="#fff" stroke-width="3" opacity="${(1-q).toFixed(2)}"/>`;}return s;}
function rBlood(T){$('cellsBack').innerHTML=cells(T,true);$('cellsFront').innerHTML=cells(T,false);pl('vbW',960,820+Math.sin(T*7)*6,1.55,1.55,Math.sin(T*3.5)*1.2);poseVan('vb',T,{spin:T*9});
  $('bubB').innerHTML=bubbles(T,960-560,820-80,-1,14,1.2);winPose('vb',T);}
function winPose(v,T,{co2=true,h2o=true,blood=true,fingers=false,h2oSmirk=false}={}){vis(v+'vb',blood);vis(v+'vh',h2o);vis(v+'vc',co2);
  if(blood)poseBlood(v+'vb',T,{talk:speak('blood',T),dx:.6,dy:0,arms:fingers?'fingers':'drive'});if(h2o)poseH2O(v+'vh',T,{talk:speak('h2o',T),dx:.5,dy:0,smirk:h2oSmirk});
  if(co2)poseCO2(v+'vc',T,{talk:speak('co2',T),dx:.4,dy:0,lid:.4});}
// ----- the road to the lungs -----
function rRoad(T){let vx=640,sp=0,rot=0;if(T<E.arrive){const k=eo(P(T,E.road,E.arrive));vx=lerp(-500,640,k);sp=(1-k)*9;rot=T>E.arrive-.5?Math.sin(T*30)*1.5:0;}
  if(T>=E.leave){const k=P(T,E.leave,E.sign);vx=lerp(640,2700,k*k);sp=k*12+2;}
  const dv=eo(P(T,E.hopOut-.35,E.hopOut-.05))*(1-eo(P(T,E.hop+.6,E.hop+.85)));
  pl('vrW',vx,905,1,1,rot);poseVan('vr',T,{spin:T*sp*2,door:dv});winPose('vr',T,{co2:T<E.hopOut-.05,fingers:T>=E.fingers&&T<E.h2oCU3,h2oSmirk:T>=E.h2oCU3});
  $('bubR').innerHTML=(T>=E.arrive-.6&&T<E.arrive+.6)||(T>=E.leave&&T<E.sign)?bubbles(T,vx-380,860,-1,12,1.4):'';
  const cOn=T>=E.hopOut-.05&&T<E.walk2+2.4;vis('crW',cOn);
  if(cOn){const DX=vx-15,a=P(T,E.hopOut-.05,E.hop),h=P(T,E.hop,E.hop+.45),w=P(T,E.walk2,E.walk2+2.2);let x,y,sc;
    if(T<E.hop){x=DX;y=lerp(890,866,eo(a));sc=.7;}                                    // steps into the open side doorway
    else if(w<=0){x=lerp(DX,DX+110,h);y=lerp(866,905,h)-Math.sin(h*Math.PI)*90;sc=lerp(.7,.78,h);} // hops down to the road
    else{const e=eio(w);x=lerp(DX+110,1355,e);y=lerp(905,512,e);sc=lerp(.78,.3,e);}   // walks up the road into the tunnel
    pl('crW',x,y,sc,sc);poseCO2('cr',T,{talk:speak('co2',T),walk:w>0&&w<1?1:0,dx:w>0?.8:(T<E.hop?.6:-.6),dy:0,wave:T>=ST['26_co2']+2.6&&w===0&&T>=E.hop+.45});
    $('crW').setAttribute('opacity',(1-P(T,E.walk2+1.9,E.walk2+2.3)).toFixed(2));}}
// ----- the lungs -----
function rOff(T){const w=P(T,E.escort,E.suction);pl('w1W',lerp(760,1100,w),830);pl('coW',lerp(930,1260,w),830,.8,.8);
  poseLW('w1',T,{talk:speak('lw',T),hug:1,walk:w>0&&w<1?1:0,dx:.7,dy:.2});poseCO2('co',T,{talk:speak('co2',T),walk:w>0&&w<1?1:0,dx:-.6,dy:-.2,lid:.4});poseLW('w2',T,{dx:-.6,dy:.1});}
const PLAT=[1275,760],FUN=[1272,578],CS=.48,LW=.55;
function rSuc(T){const a=P(T,E.suction,E.onPlat-.4),hp=P(T,E.onPlat-.4,E.onPlat),back=P(T,E.onPlat,E.onPlat+1.0);
  let cx=lerp(560,1080,a),cy=930,sc=CS*1.1;if(hp>0){cx=lerp(1080,PLAT[0],hp);cy=lerp(930,PLAT[1],hp)-Math.sin(hp*Math.PI)*110;sc=lerp(CS*1.1,CS,hp);}else if(T>=E.onPlat){cx=PLAT[0];cy=PLAT[1];sc=CS;}
  const sk=P(T,E.suck,E.suck+.85),pre=P(T,E.button+.04,E.suck);let sx=sc,sy=sc,op=1,rot=0;
  if(pre>0&&sk<=0){sx=sc*(1+pre*.12);sy=sc*(1-pre*.12);}
  if(sk>0){const e=sk*sk;cy=lerp(PLAT[1],FUN[1]-40,e);cx=FUN[0]+Math.sin(T*40)*8*(1-sk);sx=sc*(1-sk*.45);sy=sc*(1+sk*.7);rot=Math.sin(T*28)*10*(1-sk);op=1-P(T,E.suck+.75,E.suck+.85);}
  $('csClip').setAttribute('clip-path',sk>0?'url(#funnelIn)':'');
  vis('csW',op>.01);pl('csW',cx,cy,sx,sy,rot);$('csW').setAttribute('opacity',op.toFixed(2));
  poseCO2('cs',T,{talk:speak('co2',T),walk:a>0&&a<1?1:0,closed:T>=E.count&&T<E.button+.05,dx:-.5,dy:sk>0?-.9:0,lid:sk>0?0:.4,mood:sk>0?-1:.2});
  const sl=T>=E.button+.08&&sk<1;$('suLines').innerHTML=sl?Array.from({length:7},(_,i)=>{const x=FUN[0]-70+i*23,y=(PLAT[1]-((T*700+i*67)%200));return `<path d="M${x},${y.toFixed(0)} v${40+(i%3)*14}" stroke="#fff" stroke-width="${4+(i%2)*2}" stroke-linecap="round" opacity=".8"/>`;}).join(''):'';
  // the workers: one walks CO2 over and comes back; then they huddle, the second holds the remote and presses the red button
  const huddle=T>=120.0,w1x=T<E.onPlat?cx-170:lerp(980,520,eio(back));pl('s1W',huddle?520:w1x,935,LW,LW);pl('s2W',640,935,LW,LW);
  const laugh=T>=ST['34_lw']-.1,press=T>=E.button&&T<E.button+.28?1:0;
  poseLW('s1',T,{talk:speak('lw',T),walk:(a>0&&a<1)||(back>0&&back<1)?1:0,dx:huddle?.9:.7,dy:huddle?.2:0,hug:T<E.onPlat||huddle?1:0,laugh:laugh?1:0});
  poseLW('s2',T,{dx:huddle?(T>=E.button?.9:.2):.6,dy:huddle&&T<E.button?.8:-.1,laugh:laugh?1:0,remote:huddle,press});
  const pk=P(T,E.button,E.button+.3);show('pressFx',T>=E.button&&pk<1?1-pk:0);$('pressFx').setAttribute('transform',`translate(640,${(935-LW*130).toFixed(0)}) scale(${((.7+pk*.8)*LW).toFixed(2)})`);}
// ---------------- overlays ----------------
function starPath(n,R,r,cx,cy,jit=0,T=0){let d='';for(let i=0;i<n*2;i++){const a=i/(n*2)*Math.PI*2,rr=(i%2?r:R)*(1+jit*Math.sin(i*7.3+T*30)*.06);d+=`${i?'L':'M'}${(cx+Math.cos(a)*rr*1.45).toFixed(0)},${(cy+Math.sin(a)*rr).toFixed(0)}`;}return d+'Z';}
function overlays(T,sh){const wOn=T>=E.what&&T<E.wide1;show('what',wOn?1:0);
  if(wOn){$('whatStar').setAttribute('d',starPath(14,330,210,0,0,1,T));$('whatStar2').setAttribute('d',starPath(14,270,190,0,0,1,T+1));const k=eob(P(T,E.what,E.what+.25));
    $('what').setAttribute('transform',`translate(${760+Math.sin(T*60)*6},${520+Math.cos(T*53)*6}) rotate(-6) scale(${k.toFixed(3)})`);}
  const hudOn=sh[1]==='sMus'&&((T>=E.mCU&&T<E.faCU)||(T>=E.mHype&&T<E.mGroup));show('hud',hudOn?1:0);
  if(hudOn){let pc=1,col='#E63946';for(const [t,p,c] of HUD)if(T>=t){pc=p;col=c;}$('hudT').textContent=pc+'%';$('hudBar').setAttribute('width',Math.max(10,226*pc/100).toFixed(0));$('hudBar').setAttribute('fill',col);}
  const cOn=T>=E.cta;show('cta',cOn?1:0);if(cOn)$('cta').setAttribute('transform',`translate(${960+Math.sin(T*3)*4},330) scale(${eob(P(T,E.cta,E.cta+.35)).toFixed(3)})`);}
const RENDER={sRoom:rRoom,sRoomY:rRoomY,sRoomCU:rRoomCU,sSkin:rSkin,sFloor:rFloor,sFat:rFat,sMus:rMus,sSpace:rSpace,sBlood:rBlood,sRoad:rRoad,sOff:rOff,sSuc:rSuc};
window.render=function(T){const sh=shotAt(T),set=sh[1];let [cx,cy,z]=sh[2](T);
  const age=T-sh[0];z*=1+.035*Math.min(1,age/5);cx+=Math.sin(T*.61+sh[0])*7/z;cy+=Math.cos(T*.47+sh[0])*5/z;
  if(set==='sFat'&&T>=E.strain&&T<E.pop+.12){cx+=Math.sin(T*97)*5/z*4;cy+=Math.cos(T*83)*4/z*4;}
  if(set==='sMus'&&T>=E.pop2&&T<E.pop2+.25){cx+=Math.sin(T*90)*6/z*3;}
  cx=Math.max(960/z,Math.min(1920-960/z,cx));cy=Math.max(540/z,Math.min(1080-540/z,cy));
  for(const s of SETS)vis(s,s===set);
  if(BLURNAME[set]){$(set+'_bg').setAttribute('href',`plates/${BLURNAME[set]}${sh[3]?'_blur':''}.png`);}
  $(set).setAttribute('transform',`translate(960,540) scale(${z.toFixed(4)}) translate(${(-cx).toFixed(2)},${(-cy).toFixed(2)})`);
  RENDER[set](T);overlays(T,sh);};
window.render(0);
