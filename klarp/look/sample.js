const fs=require('fs'),{chromium}=require('playwright');const [,,part,of,dir,only]=process.argv;
const F=fs.readFileSync('/home/user/blocky-shorts/public/fonts/Poppins-Bold.ttf').toString('base64'),I=fs.readFileSync('klarp_ink.png').toString('base64');
const N=330;
const page=`<style>@font-face{font-family:P;src:url(data:font/ttf;base64,${F})}*{box-sizing:border-box}body{margin:0;background:#000;width:1920px;height:1080px;overflow:hidden;font-family:P;color:#fff}
.a{position:absolute}.im{position:absolute;overflow:hidden}.im img{position:absolute;transform-origin:0 0}</style><div id=r></div><script>
const SRC='data:image/png;base64,${I}',G='#22c47a',O='#ff8a3c';
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),es=x=>{x=cl(x);return 1-Math.pow(1-x,3)},bk=x=>{x=cl(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
// crop sx,sy,sw,sh of the 1280x720 drawing, shown at x,y with scale k
const im=(sx,sy,sw,sh,x,y,k,e='')=>'<div class=im style="left:'+x+'px;top:'+y+'px;width:'+sw*k+'px;height:'+sh*k+'px;'+e+'"><img src="'+SRC+'" style="width:1280px;height:720px;transform:scale('+k+') translate('+(-sx)+'px,'+(-sy)+'px)"></div>';
const tx=(s,x,y,z,t,c='#fff',e='')=>t<=0?'':'<div class=a style="left:'+x+'px;top:'+y+'px;font-size:'+z+'px;line-height:1.15;color:'+c+';white-space:nowrap;transform-origin:left center;transform:scale('+(.7+.3*bk(t/.22))+');opacity:'+cl(t/.12)+';'+e+'">'+s+'</div>';
const tag=s=>'<div class=a style="left:60px;top:48px;font-size:30px;padding:12px 26px;border:3px solid '+G+';border-radius:14px;color:'+G+'">'+s+'</div>';
function draw(f){let t=f/30,h='';
 if(t<4){ // he meets her
  const sh=t>1.5&&t<4?Math.sin(t*42)*2.2:0,z=1+.018*t;
  h+='<div class=a style="inset:0;transform-origin:50% 45%;transform:scale('+z+')">'+im(180,0,300,720,270+sh,40,1.42)+im(820,0,270,720,1330+(1-es(t/.45))*620,40,1.42)+'</div>'+tag('ATTEMPT 1');
  if(t>1.1){const p=bk((t-1.1)/.25);h+='<div class=a style="left:745px;top:150px;transform-origin:0 100%;transform:scale('+p+');background:#fff;color:#000;border-radius:34px;padding:26px 38px;font-size:46px;line-height:1.2">You smell...<br>like a person.</div>'}
  h+=tx('...what?',1090,470,60,t-2.6,O);
 }else if(t<7.6){ // inside his head
  const u=t-4,z=2.55+.05*u,w=150,sh=Math.sin(t*40)*2;
  h+=im(185,0,290,300,90+sh,120-10*u,z*1.12,'-webkit-mask-image:linear-gradient(#000 72%,transparent)')+tag('WHY THIS HAPPENS');
  h+=tx('your brain thinks',1010,215,56,u-.25)+tx('IT’S BEING JUDGED',1010,290,74,u-.75,O);
  const v=1-.88*es((u-1.3)/1.5);if(u>1.1){h+=tx('things to say',1010,480,38,u-1.1,'#9a9aa2');h+='<div class=a style="left:1010px;top:545px;width:740px;height:64px;border-radius:16px;background:#26262b"><div style="height:100%;border-radius:16px;width:'+(v*100)+'%;background:'+(v>.5?G:v>.25?O:'#ff4a4a')+'"></div></div>'+tx(Math.round(v*100)+'%',1010,625,84,u-1.1,v>.5?G:v>.25?O:'#ff4a4a')}
 }else{ // the rule
  const u=t-7.6;h+=tag('THE FIX');h+='<div class=a style="left:0;width:1920px;text-align:center;top:150px;font-size:66px;transform:scale('+(.8+.2*bk(u/.25))+');opacity:'+cl(u/.12)+'">TWO RULES</div>';
  [[160,G,'RULE 1','NOTICE','one thing around you both',.45],[1010,O,'RULE 2','THEN ASK','one easy question about it',1.35]].forEach(q=>{const p=u-q[5];if(p>0){const s=.85+.15*bk(p/.25);h+='<div class=a style="left:'+q[0]+'px;top:300px;width:750px;height:430px;border:6px solid '+q[1]+';border-radius:12px;background:#111114;text-align:center;padding-top:44px;transform:scale('+s+');opacity:'+cl(p/.12)+'"><div style="font-size:36px;color:#a9a9b0">'+q[2]+'</div><div style="font-size:104px;color:'+q[1]+';margin:26px 0 30px;line-height:1.1">'+q[3]+'</div><div style="font-size:38px">'+q[4]+'</div></div>'}});
  if(u>2.0)h+='<div class=a style="left:0;width:1920px;text-align:center;top:830px;font-size:54px;opacity:'+cl((u-2)/.15)+'">“This line is so long. <span style="color:'+G+'">What are you getting?</span>”</div>';
 }
 document.getElementById('r').innerHTML=h}
</script>`;
(async()=>{fs.mkdirSync(dir,{recursive:true});const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});await p.setContent(page);await p.evaluate(()=>document.fonts.load('40px P'));
for(const f of only?only.split(',').map(Number):[...Array(N).keys()].filter(f=>f%of==part)){await p.evaluate(async f=>{draw(f);await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})))},f);await p.screenshot({path:dir+'/'+String(f).padStart(4,'0')+'.jpg',type:'jpeg',quality:94})}await b.close()})();
