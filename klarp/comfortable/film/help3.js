const kick=(u,q=1)=>1+.05*q*Math.exp(-u*7);
const SH='text-shadow:0 0 26px #000,0 0 26px #000,0 0 14px #000;';
// one body part: right on the left card, too big on the right card
const dash=(x1,y1,x2,y2,c,p,q=12)=>p<=0?'':'<svg class=a style="left:0;top:0" width=1920 height=1080><path d="M'+x1+' '+y1+'L'+mx(x1,x2,cl(p))+' '+mx(y1,y2,cl(p))+'" stroke="'+c+'" stroke-width='+q+' stroke-linecap=round stroke-dasharray="4 26"/></svg>';
const ck=(s,x,y,z,t,t2)=>tx(s,x+120,y,z,t)+'<div class=a style="left:'+x+'px;top:'+(y+z*.12)+'px;width:'+z*.95+'px;height:'+z*.95+'px;border:6px solid #fff;border-radius:14px;opacity:'+cl(t/.1)+'"></div>'+tick(x+z*.02,y+z*.02,z*1.1,G,t2);
// a card with a piece of a big picture in it: source point (sx,sy) in the middle, z like cam
const win=(x,y,W,H,u,c,n,z,sx,sy,q=1)=>card(x,y,W,H,u,c,'<div class=a style="left:'+(W/2-960)+'px;top:'+(H/2-540)+'px;width:1920px;height:1080px">'+im(n,0,0,2048,1152,960-sx*.9375*z,540-sy*.9375*z,.9375*z,{})+'</div>',q);
const fadeX=(x0,x1)=>'<div class=a style="left:'+Math.min(x0,x1)+'px;top:0;width:'+Math.abs(x1-x0)+'px;height:1080px;background:linear-gradient('+(x1>x0?90:270)+'deg,#000,transparent)"></div>';
// moves in on a point so that the point stays where it is on the way
const pull=(n,p,z0,z1,x0,y0,x1,y1,o)=>{const z=mx(z0,z1,p),q=z0==z1?p:(1/z-1/z0)/(1/z1-1/z0);return cam(n,z,mx(x0,x1,q),mx(y0,y1,q),o)};
const wclk=(cx,cy,r,h,m)=>{let s='<svg class=a style="left:'+(cx-r-12)+'px;top:'+(cy-r-12)+'px" width='+(2*r+24)+' height='+(2*r+24)+'><g transform="translate('+(r+12)+','+(r+12)+')"><circle r='+r+' fill="#000" stroke="#fff" stroke-width=12 />';for(let i=0;i<12;i++)s+='<line y1='+-(r*.82)+' y2='+-(r*(i%3?.74:.66))+' stroke="#fff" stroke-width='+(i%3?6:12)+' transform="rotate('+i*30+')"/>';return s+'<line y2='+-r*.46+' stroke="#fff" stroke-width=20 stroke-linecap=round transform="rotate('+(h*30+m*.5)+')"/><line y2='+-r*.72+' stroke="'+G+'" stroke-width=12 stroke-linecap=round transform="rotate('+m*6+')"/><circle r=16 fill="#fff"/></g></svg>'};
