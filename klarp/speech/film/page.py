# page.js = helpers of film 1 + shots.js
s=open('../../crush/film/page.js').read(); h=s[:s.index('// cut-out figures')]; r=s[s.index('const jit='):s.index('// ---------- part 2')]
r=r.replace(s[s.index('const ball='):s.index('const ul=')],'')
open('page.js','w').write(h+open('shots.js').read().replace('//HELPERS',r))
