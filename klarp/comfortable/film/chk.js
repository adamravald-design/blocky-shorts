// runs every shot at 3 moments without drawing, lists errors
const fs=require('fs');const T=JSON.parse(fs.readFileSync('time_full.json'));const src=fs.readFileSync('page.js','utf8')+'\nreturn {S,draw}';
const {S,draw}=new Function('T','document',src)(T,{getElementById:()=>({})});
S.forEach((s,i)=>{const b=i+1<S.length?S[i+1][0]:T.total;for(const q of[.01,.5,.97]){try{const h=s[1](q*(b-s[0]),s[0]+q*(b-s[0]));if(/NaN|undefined/.test(h))console.log(i,q,'NaN',h.match(/.{60}(NaN|undefined).{30}/)?.[0])}catch(e){console.log(i,s[0].toFixed(1),q,e.message)}}});console.log(S.length)
