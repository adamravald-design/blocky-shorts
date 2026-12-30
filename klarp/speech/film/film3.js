// draws everything after the opening: node film3.js <part> <of> <dir> [frames | A-B]
const fs=require('fs'),{chromium}=require('playwright');const [,,part,of,dir,only]=process.argv;
const T=JSON.parse(fs.readFileSync('time_full.json')),F0=Math.round(T.open*30),N=Math.round(T.total*30),IM=fs.readdirSync('j').map(f=>f.slice(0,-4));
const html=`<meta charset=utf8><style>@font-face{font-family:P;src:url(f/Poppins-Bold.ttf)}*{box-sizing:border-box}body{margin:0;background:#000;width:1920px;height:1080px;overflow:hidden;font-family:P;color:#fff}.a{position:absolute}.im{position:absolute;background-repeat:no-repeat}
${IM.map(n=>'.'+n+'{background-image:url(j/'+n+'.jpg)}').join('\n')}</style><div id=r></div><script>const T=${JSON.stringify(T)};</script><script src=page.js></script>`;
(async()=>{fs.mkdirSync(dir,{recursive:true});const hf='film3_'+process.pid+'.html';fs.writeFileSync(hf,html);const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+process.cwd()+'/'+hf);await p.evaluate(async IM=>{await document.fonts.load('40px P');window.keep=[];for(const n of IM){const i=new Image();i.src='j/'+n+'.jpg';await i.decode();keep.push(i)}},IM);
let L;if(only=='shots')L=(await p.evaluate(()=>S.map((s,i)=>[s[0],i+1<S.length?S[i+1][0]:T.total])));if(only=='shots'){console.log(JSON.stringify(L));await b.close();fs.unlinkSync(hf);return}
if(only&&only.includes('-')){const [x,y]=only.split('-').map(Number);L=[];for(let f=x;f<y;f++)L.push(f)}else if(only)L=only.split(',').map(Number);else{L=[];for(let f=F0;f<N;f++)L.push(f)}
if(!only||only.includes('-'))L=L.filter(f=>f%of==part);
for(const f of L){await p.evaluate(f=>draw(f),f);await p.screenshot({path:dir+'/'+String(f).padStart(5,'0')+'.jpg',type:'jpeg',quality:95})}await b.close();fs.unlinkSync(hf);console.log('done',L.length,N)})();
