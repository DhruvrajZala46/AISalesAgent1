// Bake the code-drawn plates (plates_025.js) to PNG at 2x (3840x2160), plus a blurred copy for close-ups. Usage: node make_plates.js [name ...]
const {chromium}=require('playwright');const fs=require('fs');const {PLATES}=require('./plates_025.js');
(async()=>{fs.mkdirSync('plates',{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:2});
const names=process.argv.slice(2).length?process.argv.slice(2):Object.keys(PLATES);
for(const n of names){for(const blur of [0,1]){
  await p.setContent(`<html><body style="margin:0;background:#000;overflow:hidden"><svg width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg" style="display:block;${blur?'filter:blur(22px);transform:scale(1.04)':''}">${PLATES[n]()}</svg></body></html>`);
  await p.waitForTimeout(200);await p.screenshot({path:`plates/${n}${blur?'_blur':''}.png`});console.log(n,blur);}}
await b.close();})();
