// thumbnails: node mk.js   (1280x720, drawings + text + one arrow)
const {chromium}=require('playwright'),fs=require('fs'),D=__dirname+'/';
const u=f=>'data:image/png;base64,'+fs.readFileSync(D+f).toString('base64');
const font='data:font/ttf;base64,'+fs.readFileSync(D+'../f/Poppins-Bold.ttf').toString('base64');
const im=(f,x,y,w,ex='')=>`<img src="${u(f)}" style="left:${x}px;top:${y}px;width:${w}px;${ex}">`;
const tx=(s,x,y,z,r=0,c='#fff')=>`<div style="left:${x}px;top:${y}px;font-size:${z}px;color:${c};transform:rotate(${r}deg);white-space:nowrap;line-height:1.02;text-align:center">${s}</div>`;
const ar=(d,h)=>`<svg width=1280 height=720 viewBox="0 0 1280 720"><g fill=none stroke="#e81c24" stroke-width=24 stroke-linecap=round stroke-linejoin=round><path d="${d}"/><path d="${h}"/></g></svg>`;
const bub=(s,x,y,w,h,z,tail)=>`<svg width=1280 height=720 viewBox="0 0 1280 720"><path d="${tail}" fill=#fff /></svg><div style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:#fff;color:#000;border-radius:34px;font-size:${z}px;line-height:1.08;display:flex;align-items:center;justify-content:center;text-align:center">${s}</div>`;
const T=require('./thumbs.js')({im,tx,ar,bub});
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1280,height:720}});
for(const k in T){await p.setContent(`<style>@font-face{font-family:P;src:url(${font})}*{margin:0}body{background:#000;width:1280px;height:720px;overflow:hidden;position:relative;font-family:P}body>*{position:absolute}svg{left:0;top:0}</style>`+T[k]);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);await p.screenshot({path:D+k+'.png'})}
await b.close()})();
