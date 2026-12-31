# head + helpers of film 2 + tag and money + all shots -> shots.js -> page.js
O=../klarp2/shots.js; { cat head.js; sed -n '11,28p;32,33p' $O; cat hud.js body.js; } > shots.js && python3 page.py
