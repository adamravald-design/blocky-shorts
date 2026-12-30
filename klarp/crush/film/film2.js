// draws the opening: node film2.js <part> <of> <dir> [frames]
const fs=require('fs'),{chromium}=require('playwright');const [,,part,of,dir,only]=process.argv;
const b64=f=>fs.readFileSync(f).toString('base64'),T=JSON.parse(fs.readFileSync('time.json')),N=Math.round(T.total*30);
const IM={girl:'i_girl.png',obj:'i_obj.png',meet:'i_meet2.png',sofa:'i_sofa.png',face:'i_face.png'};
const page=`<style>@font-face{font-family:P;src:url(data:font/ttf;base64,${b64('f/Poppins-Bold.ttf')})}*{box-sizing:border-box}body{margin:0;background:#000;width:1920px;height:1080px;overflow:hidden;font-family:P;color:#fff}
.a{position:absolute}.im{position:absolute;overflow:hidden;background-repeat:no-repeat;transform-origin:50% 50%}
${Object.entries(IM).map(([k,f])=>'.'+k+'{background-image:url(data:image/png;base64,'+b64(f)+')}').join('\n')}</style><div id=r></div><script>
const T=${JSON.stringify(T)},W=T.w,G='#1fbf6b',O='#ff8a3c',R='#ff4a4a';
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),es=x=>1-Math.pow(1-cl(x),3),io=x=>{x=cl(x);return x*x*(3-2*x)},bk=x=>{x=cl(x);const c=1.6;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
// piece of a 2048 px drawing: source box, place of its top left, scale, extra css
const im=(n,x0,y0,x1,y1,x,y,k,tr='',e='')=>'<div class="im '+n+'" style="left:0;top:0;width:'+(x1-x0)+'px;height:'+(y1-y0)+'px;background-position:'+(-x0)+'px '+(-y0)+'px;transform-origin:0 0;transform:translate('+x+'px,'+y+'px) scale('+k+') '+tr+';'+e+'"></div>';
const tx=(s,x,y,z,t,c='#fff',e='',al='left')=>t<=0?'':'<div class=a style="'+(al=='c'?'left:0;width:1920px;text-align:center;transform-origin:50% 50%':'left:'+x+'px;transform-origin:0 50%')+';top:'+y+'px;font-size:'+z+'px;line-height:1.15;color:'+c+';white-space:nowrap;transform:scale('+(.72+.28*bk(t/.2))+');opacity:'+cl(t/.09)+';'+e+'">'+s+'</div>';
const tag=(s,t)=>'<div class=a style="left:60px;top:48px;font-size:30px;padding:12px 26px;border:3px solid '+G+';border-radius:14px;color:'+G+';opacity:'+cl(t/.15)+'">'+s+'</div>';
const bub=(s,x,y,z,t,o='0 100%')=>t<=0?'':'<div class=a style="left:'+x+'px;top:'+y+'px;transform-origin:'+o+';transform:scale('+bk(t/.22)+');background:#fff;color:#000;border-radius:38px;padding:26px 40px;font-size:'+z+'px;line-height:1.2;white-space:nowrap">'+s+'<svg class=a style="'+(o[0]=='0'?'left:46px':'right:46px')+';top:calc(100% - 3px)" width=46 height=40><path d="'+(o[0]=='0'?'M4 0H44L0 38Z':'M2 0H42L46 38Z')+'" fill="#fff"/></svg></div>';
const mask='-webkit-mask-image:linear-gradient(#000 78%,transparent 99%)';
// Klarp's three faces, lined up on the middle of the head
const FX=[[0,680,333],[684,1364,1048],[1366,2048,1707]];
const face=(i,cx,y,k,rx=0,ry=0)=>{const f=FX[i];return im('face',f[0],90,f[1],1110,cx-(f[2]-f[0])*k+rx,y+ry,k,'')};
const jit=(t,a,f=13)=>[Math.sin(t*f*6.1)*a,Math.cos(t*f*4.7)*a*.6];
function ring(cx,cy,r,left,n,c){const L=2*Math.PI*r;let s='<svg class=a style="left:'+(cx-r-40)+'px;top:'+(cy-r-40)+'px" width='+(2*r+80)+' height='+(2*r+80)+'><g transform="translate('+(r+40)+','+(r+40)+')">';
 for(let i=0;i<60;i++){const q=i%5==0;s+='<line x1=0 y1='+(-r+(q?46:34))+' x2=0 y2='+(-r+22)+' stroke="#fff" stroke-width='+(q?6:2.4)+' opacity='+(q?.95:.5)+' transform="rotate('+i*6+')"/>'}
 s+='<circle r='+r+' fill=none stroke="#2b2b30" stroke-width=18 /><circle r='+r+' fill=none stroke="'+c+'" stroke-width=18 stroke-linecap=round stroke-dasharray="'+L*left+' '+L+'" transform="rotate(-90) scale(1,1)"/></g></svg>';return s}
function draw(f){const t=f/30;let h='';const on=(a,b)=>t>=a&&t<b;
 if(t<T.clock+2.5){ // she walks up to you and says it
  const p=.35+.65*es(t/1.8),st=1-p,bob=Math.abs(Math.sin(t*Math.PI*1.9))*16*io(st*2.2),z=(.80+.14*p)*(1+.006*Math.max(0,t-2)),y=90*st+bob;
  const cl2=t<T.five[0]-.08;
  h+=im('girl',1020,0,1880,1152,1920-(860*z)-20+240*st,1080-1152*z+y+40*(1-p),z);
  h+=tx('YOUR CRUSH',150,420,110,(t-W.crush+.05)*(t<T.hike[0]-.1?1:0),G);
  if(t>T.hike[0]-.05&&t<T.five[0]-.08)h+=bub('I went hiking<br>this weekend!',250,300,76,t-T.hike[0]+.05,'100% 100%');
  if(!cl2&&t<T.clock){h+=tx('5 SECONDS',150,330,150,t-W.five+.12,G)+tx('What do you say?',156,520,80,t-T.say[0]+.05)}
 }else if(t<T.got[0]-.12){ // closer, she waits
  const u=t-T.clock-2.5,k=1.42+.04*u; h+=im('girl',1030,0,1880,860,830-30*u,-30-14*u,k)}
 if(on(T.clock,T.got[0]-.12)){const u=t-T.clock,left=cl(1-u/5),n=Math.max(0,Math.ceil(5-u)),c=left>.6?G:left>.3?O:R,q=(u%1),s=1+.10*Math.pow(1-cl(q/.25),2);
  h+=ring(500,500,270,left,60,c)+'<div class=a style="left:200px;width:600px;top:350px;text-align:center;font-size:260px;line-height:300px;color:'+(n?'#fff':R)+';transform:scale('+s+')">'+n+'</div>'+tx('WHAT DO YOU SAY?',0,870,56,9,'#fff','width:1000px;text-align:center;transform-origin:50% 50%')}
 if(on(T.got[0]-.12,T.almost[0]-.1)){ // hold on to it
  h+=tx('GOT IT?',0,t<T.hold[0]-.05?440:170,t<T.hold[0]-.05?190:96,t-T.got[0]+.2,'#fff','','c');
  if(t>T.hold[0]-.05){const u=t-T.hold[0]+.05,s=.9+.1*bk(u/.25),A='my answer: “',B='...';const n=Math.floor(cl((t-W.comments+.55)/.9)*15),ty=('my answer is...').slice(0,n);
   h+='<div class=a style="left:310px;top:400px;width:1300px;height:300px;border:5px solid #fff;border-radius:26px;background:#111114;transform:scale('+s+');opacity:'+cl(u/.1)+'"><div class=a style="left:44px;top:50px;width:110px;height:110px;border-radius:60px;background:'+G+';text-align:center;font-size:62px;line-height:112px">?</div><div class=a style="left:200px;top:48px;font-size:34px;color:#9a9aa2">You</div><div class=a style="left:200px;top:96px;font-size:58px;white-space:nowrap">'+ty+'<span style="display:inline-block;width:5px;height:56px;margin-left:8px;vertical-align:-8px;background:'+(Math.floor(t*2.2)%2?'#fff':'transparent')+'"></span></div><div class=a style="right:44px;bottom:38px;font-size:36px;padding:14px 38px;border-radius:40px;background:'+(t>W.comments+.45?G:'#33333a')+'">Comment</div></div>';
   h+=tx('before you hear the rest',0,790,54,t-W.comments-.5,G,'','c')}}
 if(on(T.almost[0]-.1,T.end[0]-.2)){ // three groups
  const lab=[['KILLS IT',R],['STEALS IT',O],['MAKES PEOPLE<br>LIKE YOU MORE',G]],st=[T.kills[0]+.12,T.steals[0]+.18,T.likes[0]+.5];
  h+=tx('3 KINDS OF ANSWERS',0,86,76,t-W.three+.75,'#fff','','c');
  const Q=['hey','um...','so...','haha','well...','hmm','hi','ehh','yo','okay','uh','right','oh','wait','yeah'];
  for(let i=0;i<15;i++){const a=t-(T.almost[0]-.2+i*.12),g=io((t-(W.three-1.0+(i%3)*.16+(i%5)*.03))/.42);if(a<=0||g>=1)continue;
   const c=i%5,q=Math.floor(i/5),o=[[3,1],[0,0],[4,2],[1,1],[2,0],[2,2],[4,0],[0,1],[3,2],[1,0],[0,2],[3,0],[2,1],[1,2],[4,1]][i],x0=250+o[0]*355+((i*37)%50-25),y0=330+o[1]*230+((i*53)%60-30)+Math.sin(t*2+i)*8,x1=380+(i%3)*580,y1=580,sc=bk(a/.22)*(1-.75*g);
   h+='<div class=a style="left:'+(x0+(x1-x0)*g)+'px;top:'+(y0+(y1-y0)*g-60*Math.sin(Math.PI*g))+'px;transform:translate(-50%,-50%) scale('+sc+');background:#fff;color:#000;border-radius:30px;padding:16px 34px;font-size:54px;line-height:1.25;white-space:nowrap">'+Q[i]+'<svg class=a style="left:34px;top:calc(100% - 3px)" width=34 height=28><path d="M3 0H33L0 27Z" fill="#fff"/></svg></div>'}
  for(let i=0;i<3;i++){const u=t-(W.three-.55+i*.16);if(u<=0)continue;const x=120+i*580,o=t-st[i],act=o>0,fl=cl(o/.22),sx=act?Math.abs(Math.cos(Math.PI*fl)):1,show=fl>.5,now=act&&(i==2||t<st[i+1]);
   h+='<div class=a style="left:'+x+'px;top:'+(260+70*(1-bk(u/.25)))+'px;width:520px;height:640px;border:6px solid '+(show?lab[i][1]:'#77777f')+';border-radius:22px;background:#000;overflow:hidden;opacity:'+cl(u/.1)*(show&&!now?.45:1)+';transform:scaleX('+Math.max(.02,sx)+') scale('+(now?1.03:1)+')">';
   if(!show)h+='<div class=a style="left:0;width:508px;top:150px;text-align:center;font-size:260px;line-height:300px;color:#77777f">?</div>';
   else{const v=o-.11; if(i==0)h+=im('obj',90,40,820,532,14,96-150*Math.pow(1-cl(v/.16),2),.66);
    if(i==1)h+=im('obj',1236,34,2040,442,34+330*(1-es(v/.24)),110,.62);
    if(i==2){const s=.72*bk(v/.28)*(1+.03*Math.sin(v*9)*cl(1.4-v));h+=im('obj',160,646,732,1034,254-286*s,235-194*s,s)}
    h+='<div class=a style="left:0;width:508px;top:'+(i==2?452:484)+'px;text-align:center;font-size:'+(i==2?46:62)+'px;line-height:1.2;color:'+lab[i][1]+'">'+lab[i][0]+'</div>'}
   h+='</div>'}}
 if(on(T.end[0]-.2,T.this[0]-.1)){ // the sealed result
  const u=t-T.end[0]+.2,s=1.12+.02*u,y=70+520*(1-es(u/.35)),r=-2*(1-es(u/.4))+Math.sin(cl((t-W.which)/.35)*Math.PI*4)*1.6*cl(1-(t-W.which)/.35);
  h+=im('obj',1236,646,1862,1056,960-313*s,y+130,s,'rotate('+r+'deg)')+tx('YOUR RESULT',0,740,110,t-W.end+.05,G,'','c')+tx('at the end of this video',0,880,52,t-W.which+.1,'#fff','','c')}
 if(on(T.this[0]-.1,T.talk[0]-.08)){const u=t-T.this[0]+.1,k=1.25+.02*u;h+=face(0,1380+260*(1-es(u/.35)),8-8*u,k)+tx('THIS IS',170,360,66,t-T.this[0]+.02)+tx('KLARP',160,430,230,t-W.klarp+.06,G)}
 if(on(T.talk[0]-.08,T.put[0]-.08)){const u=t-T.talk[0]+.08,z=.9375*(1+.012*u),j=Math.abs(Math.sin(u*Math.PI*4.2))*5*cl(2.6-u*.8),sec=Math.round(14400*io((u-.35)/(T.talk[1]-T.talk[0]-.6))),pad=x=>String(x).padStart(2,'0');
  h+=im('sofa',0,0,2048,1152,960-1024*z,1080-1152*z+4-j,z)+'<div class=a style="left:1330px;top:42px;width:520px;text-align:right;font-size:92px;font-variant-numeric:tabular-nums;color:'+(sec>=14400?G:'#fff')+'">'+Math.floor(sec/3600)+':'+pad(Math.floor(sec/60)%60)+':'+pad(sec%60)+'</div>'+tx('topic: absolutely nothing',90,66,50,t-W.nothing+.05,G)}
 if(on(T.put[0]-.08,T.smell[0]-.2)){ // she steps in, his face falls apart
  const u=t-T.put[0]+.08,i=t<W.happens-.05?0:t<W.happens+.33?1:2,s=es((t-W.her+.12)/.45),j=i==2?jit(t,3.2):[0,0],k=1.22+.02*u+(i==2?.03:0);
  h+=im('girl',1020,0,1880,1152,1090+860*(1-s),1080-1152*.94,.94)+face(i,470,14-6*u-(i==2?14:0),k,j[0],j[1])}
 if(on(T.smell[0]-.2,T.drain-.02)){const u=t-T.smell[0]+.2,j=jit(t,1.5),z=.9375*(1+.004*u),y=1080-1152*z-4;
  h+=im('meet',120,0,700,1152,960-1024*z+120*z+90+j[0],y,z)+im('meet',1390,0,1830,1152,960-1024*z+1390*z-20,y,z);
  if(t<W.you-.08)h+=bub('Hey!',800,150,72,t-T.smell[0]-.05);
  else{const s2=t>W.person-.06;h+=bub('You smell...'+(s2?'<br>like a person.':'<br><span style="opacity:0">like a person.</span>'),760,120,60,t-W.you+.08)}
  h+=tag('ATTEMPT 1',u)+tx('...what?',930,560,84,t-T.what[0]+.03,O)}
 if(t>=T.drain-.02){const u=t-T.drain,j=jit(t,2.6),v=1-.88*io((u-.5)/1.35),c=v>.55?G:v>.28?O:R;
  h+=face(2,500,6-6*u,1.24+.015*u,j[0],j[1])+tx('THINGS TO SAY',1060,330,64,u-.05)+'<div class=a style="left:1060px;top:440px;width:720px;height:84px;border:5px solid #fff;border-radius:22px;padding:9px;opacity:'+cl(u/.12)+'"><div style="height:100%;border-radius:10px;width:'+v*100+'%;background:'+c+'"></div></div>'+tx(Math.round(v*100)+'%',1060,560,150,u-.05,c)}
 document.getElementById('r').innerHTML=h}
</script>`;
(async()=>{fs.mkdirSync(dir,{recursive:true});const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log('ERR',e.message));await p.setContent(page);await p.evaluate(async()=>{await document.fonts.load('40px P');for(const n of ['girl','obj','meet','sofa','face']){const d=document.createElement('div');d.className='im '+n;d.style='width:9px;height:9px;left:-20px';document.body.appendChild(d);const i=new Image();i.src=getComputedStyle(d).backgroundImage.slice(5,-2);await i.decode()}});
for(const f of only?only.split(',').map(Number):[...Array(N).keys()].filter(f=>f%of==part)){await p.evaluate(f=>draw(f),f);await p.screenshot({path:dir+'/'+String(f).padStart(4,'0')+'.jpg',type:'jpeg',quality:95})}await b.close();console.log('done',N)})();
