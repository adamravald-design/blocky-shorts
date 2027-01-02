// ---------- film 5: table, hearts, sweat, candle light
const TB=(z,x,y,o={})=>cam('table',z,x,y,o),TL=(z,x,y,o={})=>cam('tlaugh',z,x,y,o);
const CC='#d9d9d4';
// heart numbers: they slide to the new value after each moment
const KBP=[[0,118],[K.fork[0]+.1,131],[K.count[0]+.3,138],[a('n3',9)-.05,149],[a('n5',21)+.1,97],[a('n7',5)-.1,160],[K.not80[1],151],[a('n8',6),142],[K.carry[0],133],[K.sing[0]-.2,139],[K.all[0],112],[K.arm2[0],92],[K.hall[0],84],[K.breath[0]+.4,76],[K.both[0]+.2,68]];
const THB=[[0,131],[K.figured[1]-.5,124],[K.breath[0]+.2,112],[K.both[0]+.2,88]];
const num=(A,t)=>{let i=A.length-1;while(i>0&&A[i][0]>t)i--;return i?mx(A[i-1][1],A[i][1],io((t-A[i][0])/1.1)):A[0][1]};
const PHS=[KBP,THB].map(A=>{const p=[0];for(let f=0;f<T.total*30+90;f++)p.push(p[f]+num(A,f/30)/60/30);return p});
const phs=(k,t)=>{const x=cl(t*30+1,0,PHS[k].length-2),i=Math.floor(x);return mx(PHS[k][i],PHS[k][i+1],x-i)};
const ecg=p=>{p=((p%1)+1)%1;const g=(m,s,h)=>h*Math.exp(-((p-m)*(p-m))/(2*s*s));return g(.18,.035,.14)+g(.285,.011,-.16)+g(.32,.016,1)+g(.36,.013,-.32)+g(.56,.05,.22)};
const ecgp=(k,t,x,y,W,H,c,q)=>{let d='';const n=90;for(let i=0;i<=n;i++){const v=i/n;d+=(i?'L':'M')+(x+W*v).toFixed(1)+' '+(y-H*ecg(phs(k,t-1.7*(1-v)))).toFixed(1)}return'<path d="'+d+'" fill=none stroke="'+c+'" stroke-width='+q+' stroke-linejoin=round stroke-linecap=round />'};
const pulse=(k,t)=>{const p=((phs(k,t)%1)+1)%1;return Math.exp(-Math.pow((p-.34)/.07,2))};
// one row: who, line, number. qm = still a question mark (0..1 the card turns)
const row=(k,t,y,c,name,val)=>'<div class=a style="left:16px;top:'+(y+14)+'px;font-size:23px;line-height:30px;color:'+c+'">'+name+'</div><svg class=a style="left:0;top:'+y+'px" width=340 height=58>'+ecgp(k,t,102,40,128,28,c,3.4)+'</svg><div class=a style="left:240px;top:'+(y+6)+'px;width:88px;text-align:center;font-size:40px;line-height:46px;color:'+c+';transform:scale('+(1+.10*pulse(k,t)).toFixed(3)+')">'+val+'</div>';
// rows: 1 = Klarp, 2 = Theo, 3 = both. q = how far Theo's question mark has turned
const vit=(x,y,s,rows,t,u=9,q=0)=>{if(u<=0)return'';const H=rows==3?124:66,fl=q>0&&q<1?Math.max(.04,Math.abs(Math.cos(Math.PI*q))):1;return'<div class=a style="left:'+x+'px;top:'+y+'px;width:340px;height:'+H+'px;transform-origin:0 0;transform:scale('+(s*(.8+.2*bk(u/.25))).toFixed(4)+');opacity:'+cl(u/.1)+';background:rgba(0,0,0,.86);border:3px solid #4a4a52;border-radius:16px">'+(rows&1?row(0,t,2,G,'KLARP',Math.round(num(KBP,t))):'')+(rows&2?row(1,t,rows==3?60:2,'#f4f4f0','THEO','<span style="display:inline-block;transform:scaleX('+fl+')">'+(q>.5?Math.round(num(THB,t)):'?')+'</span>'):'')+'</div>'};
const sweat=(x,y,t,i=0,s=1)=>{const v=((t*.62+i*.37)%1+1)%1;return'<svg class=a style="left:'+(x-14*s)+'px;top:'+(y+90*v*v*s)+'px;opacity:'+(Math.sin(Math.PI*v)*.95).toFixed(3)+'" width='+28*s+' height='+42*s+' viewBox="0 0 28 42"><path d="M14 2C14 2 3 18 3 27A11 11 0 0 0 25 27C25 18 14 2 14 2Z" fill="#fff" stroke="#000" stroke-width=2.5 /></svg>'};
const gl=(x,y,r,t,o=.34)=>{const f=.82+.10*Math.sin(t*11.3)+.08*Math.sin(t*17.9+1);return'<div class=a style="left:'+(x-r)+'px;top:'+(y-r)+'px;width:'+2*r+'px;height:'+2*r+'px;background:radial-gradient(circle,rgba(255,214,150,'+(o*f).toFixed(3)+') 0%,transparent 68%);mix-blend-mode:screen"></div>'};
const stampx=(s,cx,cy,z,rot,t,c)=>t<=0?'':'<div class=a style="left:'+(cx-700)+'px;width:1400px;top:'+(cy-z)+'px;text-align:center;transform:rotate('+rot+'deg) scale('+mx(1.9,1,es(t/.16))+');opacity:'+cl(t/.06)+'"><span style="display:inline-block;border:10px solid '+c+';border-radius:22px;padding:14px 40px;font-size:'+z+'px;line-height:1.15;color:'+c+';background:rgba(0,0,0,.78);white-space:nowrap">'+s+'</span></div>';
const bb1=(cx,cy,k,t,s='1x')=>t<=0?'':'<svg class=a style="left:'+(cx-150*k)+'px;top:'+(cy-120*k)+'px;transform:scale('+bk(t/.22)+')" width='+300*k+' height='+250*k+' viewBox="0 0 300 250"><path d="M40 8H260Q292 8 292 40V150Q292 182 260 182H120L66 240V182H40Q8 182 8 150V40Q8 8 40 8Z" fill="#fff"/><text x=150 y=132 text-anchor=middle font-family=P font-size=104 fill="#000">'+s+'</text></svg>';
const MV=[['SAY IT<br>ONCE',v=>bb1(205,210,.95,v)],['TURN THE<br>CAMERA',v=>ctr('camf',205,210,.64)],['BE THE<br>HOST',v=>ctr('glas',205,205,.92)],['LET IT BE<br>AWKWARD',v=>ctr('cake',205,205,.66)]];
const four=(t,ts,hl)=>[0,1,2,3].map(i=>{const v=t-ts[i],on=hl!=null&&hl(i);return card(80+i*446,240,420,610,v,on?G:'#77777f',MV[i][1](9)+ct(MV[i][0],418,62,on?G:'#fff'),1,on?1.03:1)}).join('');
// Klarp with sweat running; x = middle
const KS=(x,t,k=1.34,o={})=>fg('k0',x,1110,k,o)+sweat(x-118*k,470-330*(k-1.34),t,0,1.1)+sweat(x+70*k,420-330*(k-1.34),t,1.6,.9);
const fly2=(n,x0,y0,x1,y1,p,k,r)=>ctr(n,mx(x0,x1,p),mx(y0,y1,p)-160*Math.sin(Math.PI*p),k,{rot:r});
const floorl=(y,c='#55555c')=>line(140,y,1780,y,c,6);
// what a film camera sees: corners and a red dot
const vf=(x,y,W,H,t,c='#fff')=>{const L=60,q=8,p=(X,Y,dx,dy)=>'<path d="M'+X+' '+(Y+dy*L)+'V'+Y+'H'+(X+dx*L)+'" fill=none stroke="'+c+'" stroke-width='+q+' stroke-linecap=round stroke-linejoin=round />';return t<=0?'':svg(p(x,y,1,1)+p(x+W,y,-1,1)+p(x,y+H,1,-1)+p(x+W,y+H,-1,-1)+'<circle cx='+(x+46)+' cy='+(y+46)+' r=15 fill="'+R+'" opacity='+(Math.floor(t*1.6)%2?.25:1)+'/>',cl(t/.1))};
const note=(x,y,k,r,c,o)=>'<svg class=a style="left:'+(x-40*k)+'px;top:'+(y-60*k)+'px;opacity:'+o.toFixed(3)+';transform:rotate('+r.toFixed(1)+'deg)" width='+80*k+' height='+120*k+' viewBox="0 0 80 120"><ellipse cx=26 cy=96 rx=22 ry=15 fill="'+c+'" transform="rotate(-22 26 96)"/><path d="M45 92V16Q62 30 66 50" fill=none stroke="'+c+'" stroke-width=8 stroke-linecap=round /></svg>';
// notes that float up. bad = crooked
const notes=(t,t0,n,x0,x1,y0,bad,c='#fff',t1=1e9)=>{let s='';for(let i=0;i<n*40;i++){const v=t-t0-i/n;if(v<0)break;if(v>2.2||t0+i/n>t1)continue;s+=note(mx(x0,x1,(i*.382)%1)+40*Math.sin(v*3+i),y0-250*v,.8+.35*((i*.618)%1),(bad?(i%2?38:-42):8*Math.sin(i))+14*Math.sin(v*4+i),c,Math.min(1,v*5,(2.2-v)*2))}return s};
const turn=(t,t0,d=.27)=>{const p=io((t-t0)/d);return p};
const numc=(n,t)=>{const q=es(t/.3);return ring2(960,540,230*q+1,9,'#fff')+big(n,230,t+.02,'#fff')};
const ticket=(s,x,y,t,c=G)=>tick(x,y+2,96,c,t)+tx(s,x+125,y,84,t,c,'line-height:1.1');
// water glass: p = how full
const water=(cx,cy,k,p)=>{const y0=cy+118*k,y1=cy-150*k,y=mx(y0,y1,p),w=Y=>mx(88,112,(y0-Y)/(y0-y1))*k;return svg('<path d="M'+(cx-w(y0))+' '+y0+'L'+(cx-w(y))+' '+y+'H'+(cx+w(y))+'L'+(cx+w(y0))+' '+y0+'Z" fill="rgba(150,178,190,.55)"/><ellipse cx='+cx+' cy='+y+' rx='+w(y)+' ry='+12*k+' fill="rgba(205,225,232,.7)"/>',p>0?1:0)+ltn(ctr('glas',cx,cy,k))};
const phone=(x,y,k,msg,n,t)=>'<div class=a style="left:'+x+'px;top:'+y+'px;width:420px;height:760px;transform-origin:0 0;transform:scale('+k+');border:12px solid #d9d9d4;border-radius:56px;background:#101014"><div class=a style="left:150px;top:20px;width:120px;height:18px;border-radius:9px;background:#3a3a42"></div><div class=a style="left:34px;top:250px;width:330px;padding:26px 10px;border-radius:34px;text-align:center;background:'+(n%1<.5?'#ffffff':'#b9b9b2')+';color:#000;font-size:54px;line-height:1.15">'+msg+'</div></div>';
const stopS=(x,y,r,s,z,c,sx=1)=>{let d='';for(let i=0;i<8;i++){const A=(22.5+45*i)*Math.PI/180;d+=(i?'L':'M')+(r*Math.cos(A)).toFixed(1)+' '+(r*Math.sin(A)).toFixed(1)}return'<div class=a style="left:'+(x-r-20)+'px;top:'+(y-r-20)+'px;width:'+(2*r+40)+'px;height:'+(2*r+40)+'px;transform:scaleX('+sx+')"><svg class=a style="left:0;top:0" width='+(2*r+40)+' height='+(2*r+40)+' viewBox="'+(-r-20)+' '+(-r-20)+' '+(2*r+40)+' '+(2*r+40)+'"><path d="'+d+'Z" fill="'+c+'" stroke="#fff" stroke-width=16 stroke-linejoin=round /></svg><div class=a style="left:0;top:0;width:100%;height:100%;display:flex;align-items:center;justify-content:center;text-align:center;color:#fff;font-size:'+z+'px;line-height:1.1">'+s+'</div></div>'};
// Theo or Klarp heart number, big
const bigv=(t,u,rows,q=0,y=330)=>vit(960-2.6*170,y,2.6,rows,t,u+.1,q);
const gray=(s,o=.7)=>'<div class=a style="left:0;top:0;width:1920px;height:1080px;filter:grayscale(1) brightness('+o+') blur(1.2px)">'+s+'</div>';
const seat=[[139,470],[395,470],[623,475],[921,430],[1231,490],[1466,520],[1717,460],[1941,530]];
