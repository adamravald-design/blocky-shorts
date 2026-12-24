#!/usr/bin/env bash
# usage: scripts/collide.sh projects/<ep> [--warn-only]   the collision check, shots spread over the cores (JOBS=4)
set -euo pipefail
N=${JOBS:-4}; pids=(); trap 'for p in "${pids[@]}"; do pkill -P "$p" 2>/dev/null || true; done; pkill -P $$ 2>/dev/null || true' EXIT INT TERM   # a timeout must not leave the four parts running
for ((i = 0; i < N; i++)); do npx tsx scripts/collide.ts "$1" --part "$i/$N" >/dev/null 2>"/tmp/collide.$$.$i" & pids+=($!); done
for i in "${!pids[@]}"; do wait "${pids[$i]}" || { echo "collide: part $i failed"; tail -5 "/tmp/collide.$$.$i"; exit 2; }; rm -f "/tmp/collide.$$.$i"; done
npx tsx scripts/collide.ts "$@" --merge "$N" 2>&1 | grep -v "DEPRECAT\|require(\"three\")\|trace-deprecation"
