#!/bin/zsh
# local chain: serial, grouped by model to avoid reloads
B=/private/tmp/claude-501/s/743247080670/scratchpad/bench
for r in 2 3; do for t in 1 2 3; do $B/run.sh pi-qwen $t $r; done; done
for r in 2 3; do for t in 1 2 3; do $B/run.sh pi-gptoss $t $r; done; done
for r in 2 3; do for t in 1 2 3; do $B/run.sh cc-gptoss $t $r; done; done
echo LOCAL-DONE >> $B/out/summary.txt
