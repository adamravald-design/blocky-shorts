const boost='filter:brightness(1.16) contrast(1.06);';
module.exports=({im,tx,ar,bub})=>({
A:im('d_a.png',0,0,1280,boost)+bub('Um...',700,28,420,168,132,'M740 170L520 330L880 180Z'),
A2:im('d_a.png',0,0,1280,boost)+bub('I forgot.',600,28,560,158,112,'M650 160L520 330L790 170Z'),
B:im('d_b.png',78,0,1280,boost)+tx('My<br>Notes',34,40,104,-5)+ar('M130 285C120 390 165 465 262 498','M205 440L268 500L190 540')});
