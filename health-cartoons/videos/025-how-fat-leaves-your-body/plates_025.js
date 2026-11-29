// =============== 025 background plates (1920x1080 world), drawn in code and baked to PNG by make_plates.js ===============
// "3D clay" look: layered spheres and ribs with radial gradients, soft shadows, back layers blurred for depth.
const PINK='#2a1a14';
function rng(seed){let s=seed%2147483647;if(s<=0)s+=2147483646;return()=>(s=s*16807%2147483647)/2147483647;}
const rg=(id,stops,cx=.35,cy=.3,r=.75)=>`<radialGradient id="${id}" cx="${cx}" cy="${cy}" r="${r}">${stops.map(([o,c,a])=>`<stop offset="${o}" stop-color="${c}"${a!==undefined?` stop-opacity="${a}"`:''}/>`).join('')}</radialGradient>`;
const lg=(id,stops,x2=0,y2=1)=>`<linearGradient id="${id}" x1="0" y1="0" x2="${x2}" y2="${y2}">${stops.map(([o,c,a])=>`<stop offset="${o}" stop-color="${c}"${a!==undefined?` stop-opacity="${a}"`:''}/>`).join('')}</linearGradient>`;
const blurF=(id,s)=>`<filter id="${id}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="${s}"/></filter>`;
const shadowF=`<filter id="ds" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur in="SourceAlpha" stdDeviation="14"/><feOffset dx="10" dy="16"/><feComponentTransfer><feFuncA type="linear" slope=".45"/></feComponentTransfer><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>`;
// a field of glossy spheres (fat cells, lumps, cushions)
function spheres(r,n,x0,x1,y0,y1,rmin,rmax,grad,sy=1,blur=''){let s='';for(let i=0;i<n;i++){const x=x0+r()*(x1-x0),y=y0+r()*(y1-y0),rr=rmin+r()*(rmax-rmin);
  s+=`<ellipse cx="${x.toFixed(0)}" cy="${y.toFixed(0)}" rx="${rr.toFixed(0)}" ry="${(rr*sy).toFixed(0)}" fill="url(#${grad})"/>`;}return blur?`<g filter="url(#${blur})">${s}</g>`:s;}

// ---------- the room (pastel blue wall, venetian blinds, wooden floor) ----------
function plateRoom(){
  const r=rng(7);let blinds='';
  const win=(x,y,w,h)=>{let s=`<rect x="${x-14}" y="${y-14}" width="${w+28}" height="${h+28}" fill="#efe9de" stroke="#cfc6b6" stroke-width="4"/><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#f6f1e6"/>`;
    for(let yy=y+6;yy<y+h;yy+=22)s+=`<rect x="${x+4}" y="${yy}" width="${w-8}" height="16" rx="3" fill="url(#gSlat)"/><path d="M${x+4},${yy+16} H${x+w-4}" stroke="#c9bda6" stroke-width="2"/>`;
    s+=`<path d="M${x+w*.3},${y} V${y+h} M${x+w*.7},${y} V${y+h}" stroke="#d6ccb8" stroke-width="3"/>`;return s;};
  const plank=[];for(let i=-6;i<=14;i++){const xb=i*160;plank.push(`<path d="M${960+(xb-960)*.55},800 L${xb},1080" stroke="#8f6138" stroke-width="3" opacity=".55"/>`);}
  const seams=[860,935,1020].map(y=>`<path d="M0,${y} H1920" stroke="#9a6a3f" stroke-width="2" opacity=".35"/>`).join('');
  const dumb=(x,y,s)=>`<g transform="translate(${x},${y}) scale(${s})"><rect x="-70" y="-10" width="140" height="20" rx="8" fill="#55585e"/><rect x="-90" y="-34" width="34" height="68" rx="12" fill="#2f3237"/><rect x="56" y="-34" width="34" height="68" rx="12" fill="#2f3237"/><rect x="-86" y="-30" width="10" height="56" rx="5" fill="#4b4f56"/></g>`;
  return `<defs>${lg('gWall',[[0,'#c6dde7'],[.7,'#b7d3df'],[1,'#a5c3d1']])}${lg('gSlat',[[0,'#f3ece0'],[.6,'#e8dfd1'],[1,'#d4c8b4']])}${lg('gFloor',[[0,'#9a6a40'],[.35,'#b88355'],[1,'#c99263']])}
    ${rg('gLight',[[0,'#fffaf0',.55],[1,'#fffaf0',0]],.5,.5,.5)}${rg('gVig',[[0,'#000',0],[.7,'#000',0],[1,'#1a2a3a',.35]],.5,.45,.75)}${lg('gCurt',[[0,'#5d6f7d'],[.5,'#7a8d9b'],[1,'#56687a']],1,0)}${rg('gBall',[[0,'#c9ced6'],[.6,'#8a919b'],[1,'#5d636c']])}</defs>
   <rect width="1920" height="1080" fill="url(#gWall)"/>
   ${win(300,90,520,640)}${win(1100,90,520,640)}
   <ellipse cx="560" cy="420" rx="520" ry="360" fill="url(#gLight)"/><ellipse cx="1360" cy="420" rx="520" ry="360" fill="url(#gLight)"/>
   <path d="M120,40 C150,300 110,560 160,800 L260,800 C230,560 270,300 250,40 Z" fill="url(#gCurt)"/><path d="M150,60 C170,300 140,560 180,790 M210,60 C230,300 200,560 230,790" stroke="#4a5b68" stroke-width="5" fill="none" opacity=".6"/>
   <rect x="0" y="30" width="1920" height="12" fill="#8a9aa6"/>
   <rect x="0" y="790" width="1920" height="22" fill="#eef1f3"/><rect x="0" y="808" width="1920" height="6" fill="#c5ccd2"/>
   <path d="M0,812 H1920 V1080 H0 Z" fill="url(#gFloor)"/>${plank.join('')}${seams}
   <g opacity=".9"><rect x="40" y="610" width="230" height="190" rx="10" fill="#3d4046"/><rect x="52" y="622" width="206" height="12" fill="#56595f"/>${dumb(100,690,.55)}${dumb(210,690,.55)}${dumb(100,760,.55)}${dumb(210,760,.55)}</g>
   <ellipse cx="1760" cy="805" rx="120" ry="18" fill="#000" opacity=".18"/><circle cx="1760" cy="700" r="110" fill="url(#gBall)"/>
   <rect width="1920" height="1080" fill="url(#gVig)"/>`;}
function plateRoomYellow(){return plateRoom()+`<rect width="1920" height="1080" fill="#e8a826" style="mix-blend-mode:multiply" opacity=".78"/><rect width="1920" height="1080" fill="#ffd36b" style="mix-blend-mode:screen" opacity=".22"/>`;}

// ---------- the fat cave ----------
function plateFat(){const r=rng(11);
  return `<defs>${rg('gFatA',[[0,'#fff3cf'],[.35,'#f7c867'],[.8,'#d99038'],[1,'#b56a22']])}${rg('gFatB',[[0,'#f6d48c'],[.4,'#e3a447'],[1,'#9b5a1e']])}${rg('gFatC',[[0,'#e9b25a'],[.5,'#c47c2c'],[1,'#7e4416']])}
   ${blurF('b6',6)}${blurF('b3',3)}${rg('gFatVig',[[0,'#000',0],[.65,'#000',0],[1,'#4a2508',.55]],.55,.45,.8)}${lg('gDoorIn',[[0,'#2b1408'],[1,'#4a2410']])}${rg('gPort',[[0,'#7b5a3a'],[.7,'#5b3c22'],[1,'#3a2412']])}${shadowF}</defs>
   <rect width="1920" height="1080" fill="#b46a26"/>
   ${spheres(r,70,-100,2020,-100,700,90,190,'gFatC',1,'b6')}
   ${spheres(r,60,-100,2020,-50,760,70,150,'gFatB',.95,'b3')}
   ${spheres(r,46,-80,2000,0,820,55,120,'gFatA',.92)}
   <g filter="url(#ds)"><path d="M1460,820 C1450,640 1540,520 1660,500 C1790,480 1900,560 1930,640 L1930,830 Z" fill="#9a5a22"/>${spheres(rng(5),26,1480,1900,520,820,40,80,'gFatC',.8)}</g>
   <g filter="url(#ds)"><path d="M70,800 L70,420 C70,330 140,280 210,280 C280,280 350,330 350,420 L350,800 Z" fill="#5a3418" stroke="${PINK}" stroke-width="8"/>
    <path d="M110,800 L110,430 C110,360 160,320 210,320 C260,320 310,360 310,430 L310,800 Z" fill="url(#gDoorIn)"/>
    <circle cx="210" cy="470" r="78" fill="#3a2412" stroke="${PINK}" stroke-width="7"/><circle cx="210" cy="470" r="62" fill="url(#gPort)" stroke="#8a6a4a" stroke-width="6"/><circle cx="210" cy="470" r="44" fill="#1c0f08"/><path d="M182,446 q16,-14 34,-10" stroke="#9a8a7a" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>
    ${[0,45,90,135,180,225,270,315].map(a=>`<circle cx="${(210+Math.cos(a*Math.PI/180)*70).toFixed(0)}" cy="${(470+Math.sin(a*Math.PI/180)*70).toFixed(0)}" r="6" fill="#b49470"/>`).join('')}</g>
   ${spheres(rng(23),40,-120,2040,830,1180,70,150,'gFatA',.55)}
   ${spheres(rng(29),26,-120,2040,900,1200,90,170,'gFatB',.5)}
   <rect width="1920" height="1080" fill="url(#gFatVig)"/>`;}

// ---------- the muscle chamber ----------
function plateMuscle(){const r=rng(31);
  const fiber=(x,y,w,h,rot,c1,c2)=>{let s=`<g transform="translate(${x},${y}) rotate(${rot})"><ellipse rx="${w}" ry="${h}" fill="${c1}"/>`;for(let i=-5;i<=5;i++)s+=`<path d="M${i*w/6},${-h*.95} C${i*w/5},${-h*.3} ${i*w/5},${h*.3} ${i*w/6},${h*.95}" stroke="${c2}" stroke-width="${w/16}" fill="none" opacity=".55"/>`;
    return s+`<ellipse cx="${-w*.35}" cy="${-h*.4}" rx="${w*.18}" ry="${h*.35}" fill="#fff" opacity=".12"/></g>`;};
  return `<defs>${rg('gMusBg',[[0,'#7a2438'],[.6,'#4a1424'],[1,'#240a1c']],.6,.4,.85)}${rg('gPad',[[0,'#f0a0a8'],[.45,'#c95a6a'],[1,'#7e2a40']])}${rg('gPad2',[[0,'#d98088'],[.5,'#a8425a'],[1,'#5e1a30']])}
   ${blurF('b8',8)}${blurF('b4',4)}${rg('gMVig',[[0,'#000',0],[.6,'#000',0],[1,'#1c0626',.7]],.55,.45,.8)}${rg('gPort2',[[0,'#6a5a5a'],[.7,'#3a2e30'],[1,'#1e1618']])}${shadowF}</defs>
   <rect width="1920" height="1080" fill="url(#gMusBg)"/>
   <g filter="url(#b8)">${fiber(300,200,260,520,-24,'#5e1a2e','#8b2635')}${fiber(820,80,300,560,8,'#62202f','#8b2635')}${fiber(1300,160,280,540,20,'#5a1a2c','#8b2635')}${fiber(1760,260,260,520,-10,'#5e1a2e','#8b2635')}</g>
   <g filter="url(#b4)">${fiber(560,320,170,380,-38,'#7a2238','#a83448')}${fiber(1080,300,180,400,30,'#7a2238','#a83448')}</g>
   <g filter="url(#ds)"><rect x="60" y="300" width="300" height="470" rx="40" fill="#3a1820" stroke="${PINK}" stroke-width="8"/><rect x="92" y="332" width="236" height="406" rx="26" fill="#22090f"/>
    <circle cx="210" cy="470" r="76" fill="url(#gPort2)" stroke="${PINK}" stroke-width="7"/><circle cx="210" cy="470" r="48" fill="#0f0508"/><path d="M184,446 q14,-12 30,-8" stroke="#8a7a7a" stroke-width="6" fill="none" stroke-linecap="round" opacity=".6"/>
    <rect x="120" y="580" width="180" height="120" rx="14" fill="#4a2a2e" stroke="${PINK}" stroke-width="5"/><circle cx="160" cy="640" r="22" fill="#2a1418"/><circle cx="260" cy="640" r="22" fill="#2a1418"/></g>
   ${spheres(r,30,-100,2020,820,1000,110,200,'gPad2',.42)}
   ${spheres(r,26,-100,2020,880,1150,120,220,'gPad',.45)}
   <rect width="1920" height="1080" fill="url(#gMVig)"/>`;}

// ---------- the bloodstream (cells are animated on top) ----------
function plateBlood(){const r=rng(41);let cells='';for(let i=0;i<40;i++){const x=r()*1920,y=r()*1080,s=.5+r()*.8;cells+=`<g transform="translate(${x.toFixed(0)},${y.toFixed(0)}) rotate(${(r()*180).toFixed(0)}) scale(${s.toFixed(2)})"><ellipse rx="60" ry="36" fill="#b8222e"/><ellipse rx="34" ry="18" fill="#8a141e"/></g>`;}
  return `<defs>${rg('gBl',[[0,'#c8323c'],[.55,'#9e1b24'],[1,'#4e0a12']],.5,.5,.8)}${blurF('b10',10)}</defs><rect width="1920" height="1080" fill="url(#gBl)"/><g filter="url(#b10)" opacity=".7">${cells}</g>
   ${[220,420,640,860].map((y,i)=>`<path d="M0,${y} C480,${y-40} 1440,${y+40} 1920,${y}" stroke="#e05a5a" stroke-width="${18-i*3}" fill="none" opacity=".12"/>`).join('')}`;}

// ---------- the road to the lungs (coral flesh, tunnel arch) ----------
function plateLungRoad(){const r=rng(53);
  return `<defs>${rg('gCor',[[0,'#f3a48a'],[.45,'#e07a5f'],[1,'#a24a3c']])}${rg('gCor2',[[0,'#e58d74'],[.5,'#c85a48'],[1,'#7e3030']])}${rg('gCorBg',[[0,'#e07a5f'],[.7,'#b0503f'],[1,'#5c3b6b']],.45,.4,.9)}
   ${blurF('b5',5)}${rg('gTun',[[0,'#1a0606'],[.75,'#3a0e10'],[1,'#6a2420']],.5,.6,.6)}${rg('gLVig',[[0,'#000',0],[.65,'#000',0],[1,'#3a1f4a',.6]],.5,.45,.8)}${shadowF}</defs>
   <rect width="1920" height="1080" fill="url(#gCorBg)"/>
   ${spheres(r,90,-100,2020,-100,820,50,120,'gCor2',.9,'b5')}
   ${spheres(r,70,-100,2020,-60,800,40,90,'gCor',.85)}
   <g filter="url(#ds)"><path d="M1380,830 L1380,520 C1380,380 1480,300 1600,300 C1720,300 1820,380 1820,520 L1820,830 Z" fill="#a4463a" stroke="${PINK}" stroke-width="8"/>
    ${[0,1,2,3].map(i=>`<path d="M${1400+i*12},830 L${1400+i*12},${525+i*6} C${1400+i*12},${400+i*10} ${1490+i*6},${322+i*10} ${1600},${322+i*10} C${1710-i*6},${322+i*10} ${1800-i*12},${400+i*10} ${1800-i*12},${525+i*6} L${1800-i*12},830" fill="none" stroke="#c46a56" stroke-width="10" opacity=".7"/>`).join('')}
    <path d="M1460,830 L1460,540 C1460,440 1530,390 1600,390 C1670,390 1740,440 1740,540 L1740,830 Z" fill="url(#gTun)"/></g>
   <g filter="url(#ds)"><circle cx="300" cy="170" r="92" fill="#8a4a44" stroke="${PINK}" stroke-width="7"/><circle cx="300" cy="170" r="66" fill="#3a1416"/>${[0,60,120].map(a=>`<path d="M300,170 L${(300+Math.cos(a*Math.PI/180)*62).toFixed(0)},${(170+Math.sin(a*Math.PI/180)*62).toFixed(0)} M300,170 L${(300-Math.cos(a*Math.PI/180)*62).toFixed(0)},${(170-Math.sin(a*Math.PI/180)*62).toFixed(0)}" stroke="#8a4a44" stroke-width="14"/>`).join('')}<circle cx="300" cy="170" r="14" fill="#8a4a44"/></g>
   <path d="M0,820 C300,800 700,840 1000,815 C1300,795 1650,830 1920,812 L1920,1080 L0,1080 Z" fill="#c8705a"/>
   ${spheres(rng(57),60,-100,2020,840,1150,40,110,'gCor',.45)}
   <rect width="1920" height="1080" fill="url(#gLVig)"/>`;}

// ---------- the lungs' control office ----------
function plateLungOffice(){const r=rng(61);
  const desk=(x,y)=>`<g filter="url(#ds)"><rect x="${x-170}" y="${y}" width="340" height="40" rx="8" fill="#5d4a6a" stroke="${PINK}" stroke-width="5"/><rect x="${x-150}" y="${y+40}" width="300" height="150" fill="#4a3a58" stroke="${PINK}" stroke-width="5"/>
    <rect x="${x-90}" y="${y-150}" width="180" height="130" rx="10" fill="#8a8f98" stroke="${PINK}" stroke-width="5"/><rect x="${x-76}" y="${y-136}" width="152" height="100" rx="6" fill="#2a2e36"/><rect x="${x-14}" y="${y-20}" width="28" height="22" fill="#6a6f78"/><rect x="${x-70}" y="${y-8}" width="140" height="14" rx="5" fill="#6a6f78"/></g>`;
  return `<defs>${rg('gOf',[[0,'#c88ab0'],[.5,'#9a5a8a'],[1,'#4e2a5a']],.5,.4,.85)}${rg('gOfL',[[0,'#d79ab8'],[.5,'#b46a9a'],[1,'#6a3a6a']])}${blurF('b5',5)}${shadowF}${rg('gOVig',[[0,'#000',0],[.65,'#000',0],[1,'#2a1438',.6]],.5,.45,.8)}</defs>
   <rect width="1920" height="1080" fill="url(#gOf)"/>${spheres(r,70,-100,2020,-100,780,50,110,'gOfL',.9,'b5')}
   ${[420,960,1500].map(x=>`<g filter="url(#ds)"><rect x="${x-110}" y="40" width="220" height="110" rx="10" fill="#5c4a6a" stroke="${PINK}" stroke-width="5"/>${[0,1,2,3,4].map(i=>`<rect x="${x-96}" y="${54+i*18}" width="192" height="10" rx="4" fill="#3a2e44"/>`).join('')}</g>`).join('')}
   <path d="M0,800 H1920 V1080 H0 Z" fill="#b97aa0"/><path d="M0,800 H1920" stroke="#7a4a6a" stroke-width="6"/>
   <path d="M-20,930 C300,900 500,980 820,940 C1100,905 1300,960 1940,920" stroke="#9a6a8a" stroke-width="44" fill="none" stroke-linecap="round"/><path d="M-20,930 C300,900 500,980 820,940 C1100,905 1300,960 1940,920" stroke="#c995b4" stroke-width="18" fill="none" stroke-linecap="round" opacity=".7"/>
   ${desk(620,640)}${desk(1340,640)}
   <rect width="1920" height="1080" fill="url(#gOVig)"/>`;}

// ---------- the suction room (funnel + platform) ----------
function plateSuction(){const r=rng(71);
  return `<defs>${rg('gSu',[[0,'#b07ab8'],[.55,'#7a4a8a'],[1,'#3a1f4a']],.6,.35,.85)}${rg('gSuL',[[0,'#c48ac0'],[.5,'#9a5a9a'],[1,'#5a2e66']])}${lg('gFun',[[0,'#f6a080'],[.5,'#e07a5f'],[1,'#a84a3a']],1,0)}${rg('gPlat',[[0,'#b8b4bc'],[.6,'#8a8690'],[1,'#5a5660']],.4,.3,.8)}
   ${blurF('b5',5)}${shadowF}${rg('gSVig',[[0,'#000',0],[.6,'#000',0],[1,'#1f0f2a',.65]],.5,.45,.8)}</defs>
   <rect width="1920" height="1080" fill="url(#gSu)"/>${spheres(r,80,-100,2020,-100,800,50,120,'gSuL',.9,'b5')}
   ${[0,1,2,3,4,5,6].map(i=>`<path d="M${-60+i*320},0 C${40+i*320},300 ${-40+i*320},600 ${40+i*320},800" stroke="#6a3a7a" stroke-width="30" fill="none" opacity=".35"/>`).join('')}
   <path d="M0,790 H1920 V1080 H0 Z" fill="#a66aa0"/>${spheres(rng(73),50,-100,2020,820,1150,50,120,'gSuL',.4)}
   <g filter="url(#ds)"><rect x="1280" y="-20" width="80" height="110" fill="#c46a56" stroke="${PINK}" stroke-width="6"/><path d="M1320,80 C1240,90 1150,140 1120,220 L1520,220 C1490,140 1400,90 1320,80 Z" fill="url(#gFun)" stroke="${PINK}" stroke-width="7"/>
    <ellipse cx="1320" cy="220" rx="200" ry="30" fill="#5a1e1e" stroke="${PINK}" stroke-width="6"/><path d="M1150,190 C1200,160 1260,150 1300,150" stroke="#fbc7b0" stroke-width="10" fill="none" stroke-linecap="round" opacity=".6"/></g>
   <g filter="url(#ds)"><ellipse cx="1320" cy="860" rx="190" ry="44" fill="#4a4650"/><path d="M1130,830 V858 A190,44 0 0 0 1510,858 V830 Z" fill="#6a6670" stroke="${PINK}" stroke-width="6"/><ellipse cx="1320" cy="830" rx="190" ry="44" fill="url(#gPlat)" stroke="${PINK}" stroke-width="6"/></g>
   <rect width="1920" height="1080" fill="url(#gSVig)"/>`;}
const PLATES={room:plateRoom,roomY:plateRoomYellow,fat:plateFat,muscle:plateMuscle,blood:plateBlood,road:plateLungRoad,office:plateLungOffice,suction:plateSuction};
if(typeof module!=='undefined')module.exports={PLATES};
