#!/bin/bash
# scripts/world_wait.sh <run> <folder> : waits for a run, fetches the pictures
R=repos/adamravald-design/blocky-shorts/actions/runs/$1; D=$2; mkdir -p $D; while [ "$(gh api $R --jq .status)" != completed ]; do sleep 20; done; gh api $R --jq .conclusion
for id in $(gh api "$R/artifacts?per_page=100" --jq '.artifacts[]|select(.name|startswith("pictures"))|.id'); do gh api repos/adamravald-design/blocky-shorts/actions/artifacts/$id/zip > $D/$id.zip && unzip -qo $D/$id.zip -d $D && rm $D/$id.zip; done; ls $D/*.png | wc -l
