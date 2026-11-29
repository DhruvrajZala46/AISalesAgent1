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
const skinD='M-40,-40 H1420 C1360,200 1300,520 1260,760 C1240,900 1230,1000 1220,1120 H-40 Z';
const S_SKIN=g('sSkin',img('sSkin_bg','room_blur')+`<path d="${skinD}" fill="${RG([[0,'#ffd08a'],[.5,SKIN],[1,SKIN_D]],.35,.35,.9)}"/><path d="M1420,-40 C1360,200 1300,520 1260,760 C1240,900 1230,1000 1220,1120" fill="none" stroke="${SKIN_D}" stroke-width="70" opacity=".6"/><path d="M1420,-40 C1360,200 1300,520 1260,760 C1240,900 1230,1000 1220,1120" fill="none" ${OL(12)}/>
  <path id="skTrail" fill="none" stroke="#ffe9bf" stroke-width="40" stroke-linecap="round" opacity=".55"/>`+g('skH2O',h2oSVG('hs'))+`<g id="skDrops"></g>`);
const S_FLOOR=g('sFloor',img('sFloor_bg','room_blur')+g('flH2O',h2oSVG('hl'))+`<g id="flSplash"></g><ellipse id="flPud" cx="960" cy="960" rx="0" ry="0" fill="#7fd3f7" opacity=".8" ${OL(4)}/>`);
const S_FAT=g('sFat',img('sFat_bg','fat')+`<g id="fatDoor"></g>`+g('lfW',lordFatSVG('lf'),'translate(1380,1010) scale(1.15)')+g('faW',faSVG('fa'))+g('blW',bloodSVG('bl')));
const S_MUS=g('sMus',img('sMus_bg','muscle')+g('muW',muscleSVG('mu'),'translate(1500,400) scale(1.18)')+g('vmW',vanSVG('vm'),'translate(330,925) scale(.8)')+g('fmW',faSVG('fm'))+g('bmW',bloodSVG('bm'))+g('cmW',co2SVG('cm'))+g('hmW',h2oSVG('hm'))
  +puff('mPf1')+puff('mPf2')+label('lblC','CO₂',0,0)+label('lblH','H₂O',0,0));
const SP_STARS=Array.from({length:60},(_,i)=>{const x=((i*397)%1500)+210,y=((i*241)%560)+300;return `<circle cx="${x}" cy="${y}" r="${2+(i%3)*1.5}" fill="#fff" opacity="${.4+(i%4)*.15}"/>`;}).join('');
const lab=(id,a,b,ca,cb,sz)=>`<g id="${id}" opacity="0"><text text-anchor="middle" style="font-family:LG,sans-serif;font-size:${sz}px;paint-order:stroke;stroke:#1a1030;stroke-width:14px;stroke-linejoin:round" fill="${ca}"><tspan x="0" dy="0">${a}</tspan><tspan x="0" dy="${sz*.95}" fill="${cb}">${b}</tspan></text></g>`;
const S_SPACE=g('sSpace',img('sSpace_bg','muscle_blur')+`<ellipse cx="960" cy="560" rx="900" ry="470" fill="#e0574f" ${OL(12)}/><ellipse cx="960" cy="600" rx="780" ry="380" fill="#141a4a" ${OL(10)}/>
  <g clip-path="url(#spaceC)"><rect x="0" y="0" width="1920" height="1080" fill="#1b2160"/>${SP_STARS}<g id="spaceFA"></g>
   ${lab('lab1','BETA','OXIDATION','#FFD23F','#FFD23F',96)}${lab('lab2','ACETYL','CoA','#4CC9F0','#FF5CA8',96)}${lab('lab3','KREBS','CYCLE','#2EE6D6','#FF3EA5',96)}
   <path d="M260,960 C500,760 1420,760 1660,960 Z" fill="#ec7090" ${OL(9)}/></g>
  <path d="M260,330 C480,250 1440,250 1660,330 L1640,400 C1400,360 520,360 280,400 Z" fill="#fff" ${OL(8)}/>${[0,1,2,3,4,5,6,7].map(i=>`<path d="M${420+i*155},300 V385" stroke="${K}" stroke-width="5"/>`).join('')}`);
const S_BLOOD=g('sBlood',img('sBlood_bg','blood')+`<g id="cellsBack"></g><g id="bubB"></g>`+g('vbW',vanSVG('vb'),'translate(960,820) scale(1.55)')+`<g id="cellsFront"></g>`);
const S_ROAD=g('sRoad',img('sRoad_bg','road')+g('signW',lungSignSVG(),'translate(1600,250)')+g('crW',co2SVG('cr'))+`<g id="bubR"></g>`+g('vrW',vanSVG('vr'))+puff('rPf'));
const S_OFF=g('sOff',img('sOff_bg','office')+g('w2W',lungWorkerSVG('w2'),'translate(1420,830)')+g('coW',co2SVG('co'))+g('w1W',lungWorkerSVG('w1')));
const S_SUC=g('sSuc',img('sSuc_bg','suction')+g('csW',co2SVG('cs'))+`<g id="suLines"></g><g id="peek" opacity="0" transform="translate(1320,228)"><ellipse rx="40" ry="16" fill="#9a9caa"/><circle cx="-14" cy="0" r="9" fill="#f3e9a8" ${OL(3)}/><circle cx="14" cy="0" r="9" fill="#f3e9a8" ${OL(3)}/><circle cx="-14" cy="2" r="4" fill="#c0392b"/><circle cx="14" cy="2" r="4" fill="#c0392b"/></g>`
  +g('s1W',lungWorkerSVG('s1'))+g('s2W',lungWorkerSVG('s2')));
// window heads in the vans
const VH={vm:winHeads('vm'),vb:winHeads('vb'),vr:winHeads('vr')};
const OVER=`<g id="what" opacity="0"><path id="whatStar" fill="#4CC9F0" ${OL(10)}/><path id="whatStar2" fill="#fff"/><text x="0" y="52" text-anchor="middle" style="font-family:LG,sans-serif;font-size:190px;paint-order:stroke;stroke:#141414;stroke-width:26px;stroke-linejoin:round" fill="#fff">WHAT!!?</text></g>
 <g id="hud" opacity="0" transform="translate(70,60)"><text id="hudT" x="0" y="0" style="font-family:LG,sans-serif;font-size:44px;paint-order:stroke;stroke:#141414;stroke-width:10px" fill="#fff">1%</text>
  <rect x="0" y="16" width="250" height="84" rx="12" fill="#1a1a1a" opacity=".35" stroke="#fff" stroke-width="7"/><rect x="252" y="40" width="16" height="36" rx="4" fill="#fff"/><rect id="hudBar" x="12" y="28" width="10" height="60" rx="6" fill="#E63946"/></g>
 <g id="yburst" opacity="0"><path d="M0,1080 L120,860 L200,1000 L330,780 L420,980 L560,820 L640,1010 L800,800 L880,1000 L1020,780 L1100,990 L1240,820 L1330,1000 L1470,790 L1560,990 L1700,840 L1780,1000 L1920,880 L1920,1080 Z" fill="#FFE600" ${OL(8)}/></g>
 <g id="cta" opacity="0" transform="translate(960,330)"><text x="-70" y="40" text-anchor="middle" style="font-family:LG,sans-serif;font-size:128px;paint-order:stroke;stroke:#141414;stroke-width:22px;stroke-linejoin:round" fill="#fff">SUBSCRIBE!</text>
  <path d="M480,-10 H580 V-50 L680,20 L580,90 V50 H480 Z" fill="#FFE600" ${OL(9)}/></g>`;
const ALL=S_ROOM+S_ROOMY+S_ROOMCU+S_SKIN+S_FLOOR+S_FAT+S_MUS+S_SPACE+S_BLOOD+S_ROAD+S_OFF+S_SUC;
DEFS+=`<filter id="glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="22"/></filter><clipPath id="spaceC"><ellipse cx="960" cy="600" rx="775" ry="375"/></clipPath>`;
svg.innerHTML=`<defs>${DEFS}</defs><g id="cam">${ALL}</g>${OVER}`;
for(const v of ['vm','vb','vr'])for(const w of ['wD','wM','wR'])$(v+'_'+w).innerHTML=VH[v][w];
const SETS=['sRoom','sRoomY','sRoomCU','sSkin','sFloor','sFat','sMus','sSpace','sBlood','sRoad','sOff','sSuc'];
// ---------------- the shot list (cut times = the reference's) ----------------
const C=(x,y,z)=>()=>[x,y,z];
const MOVE=(a,b,t0,t1)=>T=>{const k=eio(P(T,t0,t1));return [lerp(a[0],b[0],k),lerp(a[1],b[1],k),lerp(a[2],b[2],k)];};
const SHOTS=[
 [0,'sRoomCU',C(960,540,1)],[1.45,'sRoom',MOVE([900,420,1.6],[960,540,1],1.45,2.0)],[E.info,'sRoomY',C(960,540,1)],[E.wide1,'sRoom',C(960,540,1.05)],
 [E.zoom,'sRoom',MOVE([960,540,1.05],[872,395,9],E.zoom,E.cave)],
 [E.cave,'sFat',C(560,700,1.6)],[E.cWide,'sFat',C(960,540,1)],[E.cBlood,'sFat',C(330,700,2.6),1],[E.cFat,'sFat',C(1330,330,2),1],[E.cBlood2,'sFat',C(330,700,2.6),1],
 [E.cFat2,'sFat',C(1330,330,2),1],[E.tilt,'sFat',MOVE([1330,330,2],[800,860,2.4],E.tilt,E.tilt+1)],[E.cMed,'sFat',C(600,760,1.7)],[E.cFat3,'sFat',C(1330,330,2),1],
 [E.strain,'sFat',C(1340,260,2.6),1],[E.cNavel,'sFat',C(1449,722,4.5),1],[E.cFA,'sFat',C(580,780,1.9)],[E.cShake,'sFat',C(600,780,2.8),1],[E.cWide2,'sFat',C(960,540,1)],
 [E.cBlood3,'sFat',C(680,700,2.6),1],[E.cDoor,'sFat',C(440,640,1.5)],
 [E.room2,'sRoom',C(960,540,1)],[E.room2b,'sRoom',C(900,420,1.5)],
 [E.mDoor,'sMus',C(600,640,1.45)],[E.mWide,'sMus',C(960,540,1)],[E.mCU,'sMus',C(1500,330,2),1],[E.faCU,'sMus',C(700,800,2.6),1],[E.mWide2,'sMus',C(1000,560,1)],
 [E.mChew,'sMus',C(1500,340,2),1],[E.mSpace,'sSpace',C(960,540,1)],[E.mCU2,'sMus',C(1500,340,2),1],[E.pop2,'sMus',C(900,700,1.3)],[E.mHype,'sMus',C(1500,340,2),1],
 [E.h1,'sMus',C(1500,300,2.5),1],[E.h2,'sMus',C(1470,360,2.1),1],[E.h3,'sMus',C(1520,330,2.3),1],[E.mGroup,'sMus',C(760,760,1.7)],[E.h2oCU,'sMus',C(1010,760,2.8),1],
 [E.shake2,'sMus',C(935,780,2.8),1],[E.mWide3,'sMus',C(960,540,1)],
 [E.drive,'sBlood',C(960,540,1)],
 [E.road,'sRoad',C(960,540,1)],[E.winCU,'sRoad',C(520,650,2.4)],[E.hopOut,'sRoad',C(1100,600,1.15)],[E.h2oCU2,'sRoad',C(625,660,3.2)],[E.drvCU,'sRoad',C(850,650,3)],
 [E.h2oCU3,'sRoad',C(625,660,3.2)],[E.roadWide,'sRoad',C(960,540,1)],[E.sign,'sRoad',C(1600,250,3.6)],
 [E.office,'sOff',C(960,560,1.15)],[E.suction,'sSuc',C(930,540,1.35)],[E.laughCam,'sSuc',C(560,640,1.9)],
 [E.exCU,'sRoomCU',C(960,540,1)],[E.co2CU,'sRoomCU',C(960,540,1)],[E.exCU2,'sRoomCU',C(960,540,1)],[E.skin,'sSkin',C(960,540,1)],[E.fall,'sRoomCU',C(960,540,1)],
 [E.floor,'sFloor',C(960,880,2)]];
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
function rSkin(T){const t=T-E.skin;const form=eob(P(T,E.skin+.1,E.skin+.6));
  const path=[[620,170],[760,330],[920,520],[1080,720],[1230,900]],k=eio(P(T,E.skin+1.0,E.fall-.95)),seg=k*(path.length-1),i=Math.min(path.length-2,Math.floor(seg)),f=seg-i;
  let x=lerp(path[i][0],path[i+1][0],f),y=lerp(path[i][1],path[i+1][1],f);const off=P(T,E.fall-.95,E.fall);if(off>0){x=lerp(1230,1400,off);y=lerp(900,1250,off*off);}
  pl('skH2O',x,y+40,form*1.05,form*1.05*(k>0&&k<1?1.06:1),k>0&&k<1?-22:0);poseH2O('hs',T,{talk:speak('h2o',T),mood:.9,dx:.3,dy:.3,closedHappy:speak('h2o',T)<.1&&k>0.2});
  const pts=[];for(let j=0;j<=Math.min(seg,path.length-1);j+=.25){const ii=Math.min(path.length-2,Math.floor(j)),ff=j-ii;pts.push([lerp(path[ii][0],path[ii+1][0],ff),lerp(path[ii][1],path[ii+1][1],ff)]);}
  $('skTrail').setAttribute('d',pts.length>1?smooth(pts):'');let dr='';if(off>0&&off<1){for(let j=0;j<7;j++){const a=-1.2+j*.4,q=off*160;dr+=`<ellipse cx="${(1230+Math.cos(a)*q).toFixed(0)}" cy="${(900+Math.sin(a)*q*.6+q*.4).toFixed(0)}" rx="10" ry="14" fill="#8fd6fb" ${OL(3)}/>`;}}$('skDrops').innerHTML=dr;}
function rFloor(T){const fallK=P(T,E.floor+.2,E.splash);const on=T<E.splash;vis('flH2O',on);
  if(on){pl('flH2O',960,lerp(-200,990,fallK*fallK),1.5,1.5*(1+fallK*.15));poseH2O('hl',T,{closedHappy:true,mood:1,talk:speak('h2o',T)});}
  const sk=P(T,E.splash,E.splash+.6);let s='';if(T>=E.splash&&sk<1){for(let j=0;j<9;j++){const a=Math.PI+(j/8)*Math.PI,q=sk*260;s+=`<ellipse cx="${(960+Math.cos(a)*q).toFixed(0)}" cy="${(980+Math.sin(a)*q*.7+sk*sk*160).toFixed(0)}" rx="16" ry="22" fill="#8fd6fb" ${OL(4)} opacity="${(1-sk).toFixed(2)}"/>`;}}
  $('flSplash').innerHTML=s;$('flPud').setAttribute('rx',T>=E.splash?(eo(P(T,E.splash,E.splash+.3))*130).toFixed(0):0);$('flPud').setAttribute('ry',T>=E.splash?(eo(P(T,E.splash,E.splash+.3))*24).toFixed(0):0);}
// ----- the fat cave -----
function rFat(T){
  const fT=speak('fat',T),bT=speak('blood',T);let arm='rest';if(T>=E.flex&&T<E.orb)arm='flex';if(T>=E.orb&&T<E.cBlood2)arm='orb';
  const look=T>=E.cWide2&&T<E.cDoor?{dx:-.7,dy:.8}:(T>=E.cMed&&T<E.cFat3?{dx:-.6,dy:.9}:{dx:-.4,dy:.4});
  poseLordFat('lf',T,{talk:fT,lid:T>=E.cFat3&&T<E.strain?.9:.5,...look,mood:T>=E.cFat3?.5:-.3,arm,strain:T>=E.strain&&T<E.cNavel?1:0,blink:T>=E.cFat3&&T<E.strain?1:null,bA:T>=E.cFat3?-2:-10});
  show('lf_spk',T>=E.sparkle&&T<E.cMed+5.5?(.6+.4*Math.abs(Math.sin(T*6))):0);$('lf_spk').setAttribute('transform',`scale(${(1+Math.sin(T*8)*.08).toFixed(3)})`);
  // navel strains, then the orb pops out and drops
  const nv=T>=E.strain&&T<E.pop?1+Math.sin(T*30)*.06+P(T,E.strain,E.pop)*.25:1;$('lf_navel').setAttribute('transform',`translate(60,-250) scale(${nv.toFixed(3)})`);
  const ok=P(T,E.pop,E.cFA);show('lf_orb',T>=E.pop&&T<E.cFA?1:0);if(T>=E.pop&&T<E.cFA)$('lf_orb').setAttribute('transform',`translate(${(60+ok*20).toFixed(0)},${(-250+ok*ok*520).toFixed(0)}) scale(${(eob(P(T,E.pop,E.pop+.25))*1.1).toFixed(3)})`);
  // Blood: at the door, pleads, walks to the toe, kneels and kisses, then meets Fatty Acid and leaves
  let bx=330,bs=.78,mir=1,opt={talk:bT,dx:.7,dy:-.5,lid:.05,mood:.2,arms:'down'};
  if(T>=E.cBlood&&T<E.cMed)opt={...opt,dx:.6,dy:-.8,arms:T>=E.cBlood2?'plead':'down',mood:T>=E.cBlood2?-.3:.2,bA:T>=E.cBlood2?-14:0,arch:T>=E.cBlood2?10:8};
  if(T>=E.cMed){const wk=P(T,E.walk,E.kneel);bx=lerp(330,680,eio(wk));opt={...opt,dx:.9,dy:.1,arms:wk>0&&wk<1?'down':'sigh',walk:wk>0&&wk<1?1:0,mood:-.6,lid:.35,bA:12,arch:2};
    if(T<E.walk&&T>=ST['08_blood'])opt.lid=.45;
    if(T>=E.kneel){opt={...opt,kneel:eo(P(T,E.kneel,E.kneel+.25)),arms:'reach',lean:T>=E.kiss&&T<E.kiss+.55?16:6,blink:T>=E.kiss&&T<E.kiss+.55?1:null,walk:0};}
    if(T>=E.kiss+.7){opt.kneel=1-eo(P(T,E.kiss+.7,E.kiss+1.0));opt.arms='down';opt.lean=0;opt.mood=-.3;}}
  if(T>=E.cFA){bx=680;mir=-1;opt={talk:bT,dx:.5,dy:.4,lid:.05,mood:.4,arms:'down'};if(T>=E.cShake&&T<E.cWide2)opt.arms='shake';
    if(T>=E.cBlood3){opt={...opt,arms:'wave',dx:-.4,dy:-.9,mood:.8};mir=1;}
    if(T>=E.cDoor){const wk=P(T,E.doorOpen,E.exit+.6);bx=lerp(680,170,eio(wk));mir=-1;opt={...opt,arms:'down',walk:1,dx:.9,dy:0};}}
  pl('blW',bx,905,bs*mir,bs);poseBlood('bl',T,opt);vis('blW',!(T>=E.exit+.6));
  // Fatty Acid: lands as a puddle, forms, shakes hands, walks out
  const faOn=T>=E.land&&T<E.exit+.7;vis('faW',faOn);
  if(faOn){let fx=520,sx=1,sy=1;const form=P(T,E.form,E.form+.4);if(T<E.form){sx=1.5;sy=.2;}else{sx=lerp(1.5,1,eob(form));sy=lerp(.2,1,eob(form));}
    if(T>=E.cDoor){const wk=P(T,E.doorOpen,E.exit+.6);fx=lerp(520,200,eio(wk));sy*=1+Math.abs(Math.sin(T*10))*.06;}
    pl('faW',fx,905,.9,.9);poseFA('fa',T,{talk:speak('fa',T),dx:.6,dy:-.1,sx,sy,arm:T>=E.cShake&&T<E.cWide2?'shake':null,blink:T<E.form+.3?1:null});}
  // the door closes behind them
  const dk=P(T,E.slam-.25,E.slam);$('fatDoor').innerHTML=T>=E.exit+.5?`<path transform="translate(110,0) scale(${eo(dk).toFixed(3)},1) translate(-110,0)" d="M110,800 L110,430 C110,360 160,320 210,320 C260,320 310,360 310,430 L310,800 Z" fill="#6a3e1e" ${OL(7)}/>`:'';}
// ----- the muscle -----
const HUD=[[0,1,'#E63946'],[E.b4,4,'#9EB25D'],[E.b7,7,'#9EB25D'],[E.b54,54,'#38E54D']];
function rMus(T){const mT=speak('mus',T);let st='tired',gape=0,pump=0;
  if(T>=E.mWide2&&T<E.gulp+.1)gape=eob(P(T,E.mWide2+.2,E.squash+.3))*(T<E.gulp?1:0);
  if(T>=E.mChew&&T<E.mSpace)st='chew';if(T>=E.mCU2&&T<E.mHype)st='closed';if(T>=E.mHype){st='hyped';pump=T>=E.h2&&T<E.mGroup?Math.abs(Math.sin(T*5)):0;}
  poseMuscle('mu',T,{state:st,talk:mT,gape,pump});
  // Fatty Acid comes in through the door, then jumps into the mouth
  const faOn=T>=E.faIn&&T<E.gulp;vis('fmW',faOn);
  if(faOn){let x,y,s=.9,sx=1,sy=1;const hk=eo(P(T,E.faIn,E.faIn+.8));x=lerp(230,700,hk);y=lerp(780,905,hk)-Math.sin(hk*Math.PI)*120;
    if(T>=E.squash&&T<E.jump){const q=P(T,E.squash,E.jump);sx=1+q*.3;sy=1-q*.35;}
    if(T>=E.jump){const j=P(T,E.jump,E.gulp);x=lerp(700,1500,j);y=lerp(905,600,j)-Math.sin(j*Math.PI)*420;s=lerp(.9,.35,j);sx=.85;sy=1.2;}
    pl('fmW',x,y,s,s);poseFA('fm',T,{talk:speak('fa',T),dx:T>=E.mWide?.8:.4,dy:-.2,sx,sy});}
  // Blood drops in from above
  const bOn=T>=E.bloodIn&&T<E.drive;vis('bmW',bOn);
  if(bOn){const k=P(T,E.bloodIn,E.bloodIn+.35);let bx=lerp(380,520,k),by=lerp(300,905,k*k);let opt={talk:speak('blood',T),dx:.8,dy:-.3,arms:'down'};
    if(T>=E.toVan){const w=P(T,E.toVan,E.drive-.3);bx=lerp(520,260,w);opt={...opt,walk:w<1?1:0,dx:-.9};}
    pl('bmW',bx,by,.72,.72);poseBlood('bm',T,opt);if(T>=E.toVan&&P(T,E.toVan,E.drive-.3)>=1)vis('bmW',false);}
  // CO2 and H2O pop out after the "burp"
  const pOn=T>=E.pop2&&T<E.drive;vis('cmW',pOn);vis('hmW',pOn);
  if(pOn){const k=eob(P(T,E.pop2,E.pop2+.3));let cx=860,hx=1010;const w=P(T,E.toVan+.6,E.drive-.1);if(w>0){cx=lerp(860,300,w);hx=lerp(1010,330,w);}
    if(T>=E.shake2&&T<E.mWide3){cx=880;hx=990;}
    pl('cmW',cx,905,.78*k,.78*k);pl('hmW',hx,905,.74*k,.74*k);
    poseCO2('cm',T,{talk:speak('co2',T),dx:T>=E.h2oCU?.7:-.3,dy:0,walk:w>0&&w<1?1:0,wave:false});poseH2O('hm',T,{talk:speak('h2o',T),dx:-.6,dy:0,walk:w>0&&w<1?1:0,shake:T>=E.shake2&&T<E.mWide3});
    if(w>=1){vis('cmW',false);vis('hmW',false);}}
  [['mPf1',860],['mPf2',1010]].forEach(([id,x])=>{const q=P(T,E.pop2,E.pop2+.45);show(id,T>=E.pop2&&q<1?1-q:0);$(id).setAttribute('transform',`translate(${x},860) scale(${(.6+q*1.2).toFixed(2)})`);});
  [['lblC',E.lblCO2,860,620,E.h2oCU],['lblH',E.lblH2O,1010,640,E.shake2]].forEach(([id,t0,x,y,t1])=>{const on=T>=t0&&T<t1;show(id,on?1:0);if(on)$(id).setAttribute('transform',`translate(${x},${y+Math.sin(T*3)*5}) scale(${eob(P(T,t0,t0+.3)).toFixed(3)})`);});
  vis('vmW',T>=E.mWide3);poseVan('vm',T,{});}
function rSpace(T){[['lab1',E.lab1,620,500],['lab2',E.lab2,1300,470],['lab3',E.lab3,980,760]].forEach(([id,t0,x,y],i)=>{const on=T>=t0;show(id,on?1:0);
  if(on)$(id).setAttribute('transform',`translate(${(x+Math.sin(T*1.6+i)*30).toFixed(0)},${(y+Math.sin(T*2.4+i*2)*24).toFixed(0)}) rotate(${(Math.sin(T*2+i)*6).toFixed(1)}) scale(${(eob(P(T,t0,t0+.3))*.9).toFixed(3)})`);});
  const k=P(T,E.mSpace,E.mCU2);$('spaceFA').innerHTML=`<g transform="translate(${lerp(960,980,k)},${lerp(450,820,k)}) rotate(${T*120%360}) scale(${lerp(.5,.15,k)})"><circle r="120" fill="#ffcf5a" ${OL(10)}/></g>`;}
// ----- the bloodstream ride -----
function cells(T,back){let s='';for(let i=0;i<(back?16:7);i++){const sp=back?(220+((i*53)%140)):(900+((i*97)%400)),sc=back?(.5+((i*31)%40)/100):(1.4+((i*17)%60)/100);
  const x=((2600+((i*733)%2400))-T*sp)%2400-240,y=back?(((i*331)%1000)+40):(((i*211)%300)+(i%2?60:860));
  s+=`<g transform="translate(${x.toFixed(0)},${y}) rotate(${(i*47+T*20*(i%2?1:-1))%360}) scale(${sc.toFixed(2)})" ${back?'':'filter="url(#glow)" opacity=".85"'}><ellipse rx="70" ry="42" fill="#c8262f" ${OL(5)}/><ellipse rx="40" ry="22" fill="#8c121c"/></g>`;}return s;}
function bubbles(T,x0,y0,dir=-1,n=10,rate=1){let s='';for(let i=0;i<n;i++){const q=((T*1.6*rate+i/n)%1);s+=`<circle cx="${(x0+dir*q*360+Math.sin(T*5+i)*14).toFixed(0)}" cy="${(y0-q*60+Math.sin(i*3)*30).toFixed(0)}" r="${(8+q*14).toFixed(1)}" fill="#fff" fill-opacity=".25" stroke="#fff" stroke-width="3" opacity="${(1-q).toFixed(2)}"/>`;}return s;}
function rBlood(T){$('cellsBack').innerHTML=cells(T,true);$('cellsFront').innerHTML=cells(T,false);pl('vbW',960,820+Math.sin(T*7)*6,1.55,1.55,Math.sin(T*3.5)*1.2);poseVan('vb',T,{spin:T*9});
  $('bubB').innerHTML=bubbles(T,960-560,820-80,-1,14,1.2);winPose('vb',T);}
function winPose(v,T,{co2=true,fingers=false,h2oSmirk=false}={}){poseBlood(v+'vb',T,{talk:speak('blood',T),dx:.6,dy:0,arms:fingers?'fingers':'drive'});poseH2O(v+'vh',T,{talk:speak('h2o',T),dx:.5,dy:0,smirk:h2oSmirk});
  vis(v+'vc',co2);if(co2)poseCO2(v+'vc',T,{talk:speak('co2',T),dx:.4,dy:0,lid:.4});}
// ----- the road to the lungs -----
function rRoad(T){let vx=640,sp=0,rot=0;if(T<E.arrive){const k=eo(P(T,E.road,E.arrive));vx=lerp(-500,640,k);sp=(1-k)*9;rot=T>E.arrive-.5?Math.sin(T*30)*1.5:0;}
  if(T>=E.leave){const k=P(T,E.leave,E.sign);vx=lerp(640,2700,k*k);sp=k*12+2;}
  pl('vrW',vx,905,1,1,rot);poseVan('vr',T,{spin:T*sp*2});const co2In=T<E.hop;winPose('vr',T,{co2:co2In,fingers:T>=E.fingers&&T<E.h2oCU3,h2oSmirk:T>=E.h2oCU3});
  $('bubR').innerHTML=(T>=E.arrive-.6&&T<E.arrive+.6)||(T>=E.leave&&T<E.sign)?bubbles(T,vx-380,860,-1,12,1.4):'';
  const cOn=T>=E.hop&&T<E.walk2+2.4;vis('crW',cOn);if(cOn){const h=P(T,E.hop,E.hop+.45),w=P(T,E.walk2,E.walk2+2.2);
    const x=w>0?lerp(980,1590,w):lerp(900,980,h),y=w>0?lerp(905,830,w):905-Math.sin(h*Math.PI)*120;pl('crW',x,y,lerp(.78,.55,w),lerp(.78,.55,w));
    poseCO2('cr',T,{talk:speak('co2',T),walk:w>0&&w<1?1:0,dx:w>0?.8:-.6,dy:0,wave:T>=ST['26_co2']+2.6&&w===0});$('crW').setAttribute('opacity',(1-P(T,E.walk2+1.9,E.walk2+2.3)).toFixed(2));}
  const pk=P(T,E.hop,E.hop+.5);show('rPf',T>=E.hop&&pk<1?1-pk:0);$('rPf').setAttribute('transform',`translate(930,880) scale(${(.6+pk*1.2).toFixed(2)})`);}
// ----- the lungs -----
function rOff(T){const w=P(T,E.escort,E.suction);pl('w1W',lerp(760,1100,w),830);pl('coW',lerp(930,1260,w),830,.8,.8);
  poseLW('w1',T,{talk:speak('lw',T),hug:1,walk:w>0&&w<1?1:0,dx:.7,dy:.2});poseCO2('co',T,{talk:speak('co2',T),walk:w>0&&w<1?1:0,dx:-.6,dy:-.2,lid:.4});poseLW('w2',T,{dx:-.6,dy:.1});}
function rSuc(T){const a=P(T,E.suction,E.onPlat-.4),hp=P(T,E.onPlat-.4,E.onPlat),back=P(T,E.onPlat,E.onPlat+1.0);
  let cx=lerp(520,1150,a),cy=850;if(hp>0){cx=lerp(1150,1320,hp);cy=lerp(850,832,hp)-Math.sin(hp*Math.PI)*110;}
  const sk=P(T,E.suck,E.suck+.45);let sx=.8,sy=.8;if(sk>0){cy=lerp(832,230,sk*sk);sx=.8*(1-sk*.5);sy=.8*(1+sk*.9);}
  vis('csW',sk<1);pl('csW',cx,cy,sx*1.25,sy*1.25);poseCO2('cs',T,{talk:speak('co2',T),walk:a>0&&a<1?1:0,closed:T>=E.count&&T<E.suck,dx:-.5,dy:0,lid:.4,mood:sk>0?-1:.2});
  $('suLines').innerHTML=sk>0&&sk<1?Array.from({length:7},(_,i)=>`<path d="M${1240+i*26},${(900-((T*900+i*90)%600)).toFixed(0)} v120" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".7"/>`).join(''):'';
  show('peek',T>=E.peek&&T<E.peek+.45?1:0);
  const w1x=T<E.onPlat?cx-220:lerp(980,470,eio(back)),huddle=T>=120.0;pl('s1W',huddle?470:w1x,860,1.3,1.3);pl('s2W',huddle?640:640,860,1.3,1.3);
  const laugh=T>=ST['34_lw']-.1;poseLW('s1',T,{talk:speak('lw',T),walk:(a>0&&a<1)||(back>0&&back<1)?1:0,dx:.7,dy:0,remote:huddle,press:T>=E.button&&T<E.button+.25?1:0,laugh:laugh?1:0});
  poseLW('s2',T,{dx:huddle?.9:.6,dy:-.1,laugh:laugh?1:0});}
// ---------------- overlays ----------------
function starPath(n,R,r,cx,cy,jit=0,T=0){let d='';for(let i=0;i<n*2;i++){const a=i/(n*2)*Math.PI*2,rr=(i%2?r:R)*(1+jit*Math.sin(i*7.3+T*30)*.06);d+=`${i?'L':'M'}${(cx+Math.cos(a)*rr*1.45).toFixed(0)},${(cy+Math.sin(a)*rr).toFixed(0)}`;}return d+'Z';}
function overlays(T,sh){const wOn=T>=E.what&&T<E.wide1;show('what',wOn?1:0);
  if(wOn){$('whatStar').setAttribute('d',starPath(14,330,210,0,0,1,T));$('whatStar2').setAttribute('d',starPath(14,270,190,0,0,1,T+1));const k=eob(P(T,E.what,E.what+.25));
    $('what').setAttribute('transform',`translate(${760+Math.sin(T*60)*6},${520+Math.cos(T*53)*6}) rotate(-6) scale(${k.toFixed(3)})`);}
  const hudOn=sh[1]==='sMus'&&((T>=E.mCU&&T<E.faCU)||(T>=E.mHype&&T<E.mGroup));show('hud',hudOn?1:0);
  if(hudOn){let pc=1,col='#E63946';for(const [t,p,c] of HUD)if(T>=t){pc=p;col=c;}$('hudT').textContent=pc+'%';$('hudBar').setAttribute('width',Math.max(10,226*pc/100).toFixed(0));$('hudBar').setAttribute('fill',col);}
  const yb=T>=E.mHype&&T<E.b4+.1;show('yburst',yb?1:0);if(yb)$('yburst').setAttribute('transform',`translate(0,${(1-eob(P(T,E.mHype,E.mHype+.2)))*300})`);
  const cOn=T>=E.cta;show('cta',cOn?1:0);if(cOn)$('cta').setAttribute('transform',`translate(${960+Math.sin(T*3)*4},330) scale(${eob(P(T,E.cta,E.cta+.35)).toFixed(3)})`);}
const RENDER={sRoom:rRoom,sRoomY:rRoomY,sRoomCU:rRoomCU,sSkin:rSkin,sFloor:rFloor,sFat:rFat,sMus:rMus,sSpace:rSpace,sBlood:rBlood,sRoad:rRoad,sOff:rOff,sSuc:rSuc};
window.render=function(T){const sh=shotAt(T),set=sh[1];let [cx,cy,z]=sh[2](T);cx=Math.max(960/z,Math.min(1920-960/z,cx));cy=Math.max(540/z,Math.min(1080-540/z,cy));
  for(const s of SETS)vis(s,s===set);
  if(BLURNAME[set]){$(set+'_bg').setAttribute('href',`plates/${BLURNAME[set]}${sh[3]?'_blur':''}.png`);}
  $(set).setAttribute('transform',`translate(960,540) scale(${z.toFixed(4)}) translate(${(-cx).toFixed(2)},${(-cy).toFixed(2)})`);
  RENDER[set](T);overlays(T,sh);};
window.render(0);
