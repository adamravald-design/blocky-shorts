#!/usr/bin/env bash
# usage: scripts/board.sh <ep>  -> out/<ep>_storyboard.jpg (one frame per shot, ~5 min). Review it, fix, repeat.
set -euo pipefail
E=$1; rm -rf out/${E}_board
npx remotion render src/index.ts Final out/${E}_board --props=projects/$E/storyboard.json --sequence --image-format=jpeg \
  --gl=swangle --concurrency=$(nproc) --timeout=180000 --log=error
.venv/bin/python scripts/board_sheet.py projects/$E out/${E}_board out/${E}_storyboard.jpg
python3 -c "
from PIL import Image; im=Image.open('out/${E}_storyboard.jpg'); w,h=im.size
im.crop((0,0,w,h//2)).save('out/${E}_board_top.jpg'); im.crop((0,h//2,w,h)).save('out/${E}_board_bottom.jpg')"
echo "review out/${E}_board_top.jpg and out/${E}_board_bottom.jpg"
