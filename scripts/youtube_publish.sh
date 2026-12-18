#!/usr/bin/env bash
# usage: scripts/youtube_publish.sh <ep> <release_tag>   (needs projects/<ep>/youtube.json committed and pushed)
# Dispatches the "Upload to YouTube" workflow, waits, prints the result.
set -euo pipefail
E=$1; TAG=$2; REPO=${REPO:-adamravald-design/blocky-shorts}
before=$(gh api "repos/$REPO/actions/workflows/upload.yml/runs?per_page=1" --jq '.workflow_runs[0].id // 0')
gh api -X POST "repos/$REPO/actions/workflows/upload.yml/dispatches" -f ref=main -f "inputs[mode]=upload" -f "inputs[project]=$E" -f "inputs[release_tag]=$TAG"
R=$before; while [ "$R" = "$before" ]; do sleep 5; R=$(gh api "repos/$REPO/actions/workflows/upload.yml/runs?per_page=1" --jq '.workflow_runs[0].id // 0'); done
while :; do st=$(gh api "repos/$REPO/actions/runs/$R" --jq '.status+" "+(.conclusion//"")'); [ "${st%% *}" = completed ] && break; sleep 15; done
echo "upload run $R: $st  https://github.com/$REPO/actions/runs/$R"
[ "${st#* }" = success ]
