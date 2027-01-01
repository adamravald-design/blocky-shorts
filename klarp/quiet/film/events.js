// finds the exact moment every text, bubble, tick, bar, line and picture arrives, so each one gets its sound
const fs=require('fs');let src=fs.readFileSync('page.js','utf8');const T=JSON.parse(fs.readFileSync('time_full.json'));
const fns={card:[4,q=>q[0]+','+q[1]],photo:[6,q=>q[0]+','+q[1]],tx:[4,(q)=>q[0]+q[1]],bub:[4,q=>q[0].replace(/<[^>]*>/g,'').slice(0,12)],lab:[4,q=>q[0]],big:[2,q=>q[0]],tick:[4,q=>q[0]+','+q[1]],crossm:[4,q=>q[0]+','+q[1]],heart:[4,q=>q[0]+','+q[1]],bar:[5,q=>q[0]+q[4]],chip:[3,q=>q[0]+q[1]],line:[6,q=>q.slice(0,4).join()],comment:[3,()=>'c']};
for(const f in fns)src=src.replace('const '+f+'=','let '+f+'=');
src+='\n'+Object.keys(fns).map(f=>`{const o=${f};${f}=(...q)=>{LOG('${f}',q);return o(...q)}}`).join('\n')+'\nreturn {S,draw,K,w,a}';
let cur=0,shot=0,prev={},now={},ev=[];
const LOG=(f,q)=>{const t=q[fns[f][0]];const k=shot+f+fns[f][1](q);const v=t===undefined?1:t;if(v>0){now[k]=1;if(!prev[k]&&!(v>.12&&f!='line'))ev.push([+(cur-(f=='line'?0:v)).toFixed(3),f,String(q[0]).replace(/<[^>]*>/g,' ').slice(0,30),f=='tx'?q[3]:f=='big'?q[1]:f=='bub'?q[3]:0,q[5],shot])}};
const doc={getElementById:()=>({})};const P=new Function('T','document','LOG',src)(T,doc,LOG);
const {S,draw,K,w,a}=P;for(let f=Math.round(T.open*30);f<Math.round(T.total*30);f++){const t=f/30+1e-4;let i=S.length-1;while(i>0&&S[i][0]>t)i--;cur=t;shot=i;now={};draw(f);prev=now}
const seen=new Set(),out=ev.filter(e=>{const k=e[5]+e[1]+e[2]+(e[1]=='tick'||e[1]=='line'?e[0]:'');if(seen.has(k))return false;seen.add(k);return true});
fs.writeFileSync('events.json',JSON.stringify({ev:out,shots:S.map(s=>s[0])}));console.log(out.length,S.length);
console.log(out.map(e=>e[0].toFixed(2)+' '+e[1]+' '+e[2]).join(' | ').slice(0,14000));
