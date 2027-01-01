// thumbnails: node mk.js (1280x720)
const {chromium}=require('playwright'),fs=require('fs'),D=__dirname+'/';
const u='data:image/jpeg;base64,'+fs.readFileSync(D+'../j/abc2.jpg').toString('base64'),font='data:font/ttf;base64,'+fs.readFileSync(D+'../f/Poppins-Bold.ttf').toString('base64');
const X={a:[90,524],b:[770,1234],c:[1494,1932]};
const fig=(n,cx,y,k)=>{const [x0,x1]=X[n];return`<div style="left:${cx-(x1-x0)*k/2}px;top:${y}px;width:${(x1-x0)*k}px;height:${1114*k}px;background:url(${u}) ${-x0*k}px ${-8*k}px/${2048*k}px auto;mix-blend-mode:lighten;filter:brightness(1.22) contrast(1.08)"></div>`};
const tag=(s,cx,y,k,c,r,z)=>`<div style="left:${cx-115*k}px;top:${y}px;transform-origin:0 0;transform:scale(${k});width:230px;height:300px"><div style="position:absolute;transform:rotate(${r}deg);transform-origin:115px 0;width:230px;height:300px"><svg style="position:absolute;left:0;top:-300px" width=230 height=600><path d="M115 0V340" stroke="#d8d8d0" stroke-width=6 /><path d="M60 304H170L226 360V578Q226 596 208 596H22Q4 596 4 578V360Z" fill="${c}" stroke="#000" stroke-width=9 /><circle cx=115 cy=342 r=15 fill="#000"/></svg><div style="position:absolute;left:0;width:230px;top:${178-z*.62}px;text-align:center;font-size:${z}px;line-height:1.24;color:#000">${s}</div></div></div>`;
const tx=(s,cx,y,z,c='#fff')=>`<div style="left:${cx-640}px;width:1280px;text-align:center;top:${y}px;font-size:${z}px;line-height:1;color:${c};white-space:nowrap;text-shadow:0 0 18px #000,0 0 18px #000,0 0 10px #000">${s}</div>`;
const T={A:fig('b',262,4,1.27)+fig('c',1040,4,1.27)+tag('$9',650,392,1.02,'#22c36b',5,150)+tag('$400',640,40,1.04,'#ff4b4b',-5,78),
B:fig('a',215,20,1.02)+fig('b',640,20,1.02)+fig('c',1068,20,1.02)+tx('$9 <span style="color:#fff">OR</span> <span style="color:#ff4b4b">$400?</span>',640,528,168,'#22c36b')};
const dim=(h,f)=>h.replace('brightness(1.22) contrast(1.08)',f);
const big=(s,cx,y,z,c)=>`<div style="left:${cx-640}px;width:1280px;text-align:center;top:${y}px;font-size:${z}px;line-height:1;color:${c};white-space:nowrap;letter-spacing:-4px;-webkit-text-stroke:26px #000;paint-order:stroke fill">${s}</div>`;
const line='<div style="left:637px;top:0;width:6px;height:720px;background:#fff"></div>';
T.C=dim(fig('b',320,4,1.36),'brightness(.78) contrast(1.05)')+fig('c',960,4,1.36)+line+big('$400',320,478,210,'#ff4b4b')+big('$9',940,478,210,'#22c36b');
T.D=dim(fig('b',320,4,1.36),'brightness(.78) contrast(1.05)')+fig('c',960,4,1.36)+line+big('RICH',320,490,180,'#ff4b4b')+big('BROKE',945,490,180,'#22c36b');
T.E=fig('b',320,4,1.36)+fig('c',960,4,1.36)+line+big('WHICH IS <span style="color:#22c36b">$9?</span>',640,482,186,'#fff');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1280,height:720}});
for(const k of (process.argv[2]||'ABCDE')){await p.setContent(`<style>@font-face{font-family:P;src:url(${font})}*{margin:0}body{background:#000;width:1280px;height:720px;overflow:hidden;position:relative;font-family:P}body>*{position:absolute}</style>`+T[k]);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:D+'Klarp3_thumbnail_'+k+'.jpg',type:'jpeg',quality:94})}
await b.close()})();
