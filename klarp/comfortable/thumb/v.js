const {cam,T,G,R,O}=require('./mk.js');
const fig=(n,cx,bot,h,o={})=>`<img src="../j/${n}.jpg" style="position:absolute;height:${h}px;left:${cx}px;top:${bot-h}px;transform:translateX(-50%) ${o.flip?'scaleX(-1)':''};mix-blend-mode:lighten;filter:${o.f||'contrast(1.14) brightness(1.2)'}">`;
const drop=(x,y,s)=>`<svg style="position:absolute;left:${x}px;top:${y}px" width=${40*s} height=${60*s} viewBox="0 0 28 42"><path d="M14 2C14 2 3 18 3 27a11 11 0 0 0 22 0C25 18 14 2 14 2z" fill="#fff" stroke="#000" stroke-width=2 /></svg>`;
const row=T('WHY IS HE <span style="color:'+G+'">CALM?</span>',640,14,128,'#fff','transform:translateX(-50%)');
module.exports={
A:fig('t1',900,800,650,{f:'contrast(1.1) brightness(1.0)'})+fig('k0',186,800,660)+row,
B:cam('table',0,0,1280,720,1.55,860,395)+row,
C:fig('t1',905,800,650,{f:'contrast(1.1) brightness(1.0)'})+fig('k0',186,800,660)+T('EVERYBODY',26,26,92,'#fff')+T('HIM',830,8,130,G)};
