#!/bin/zsh
B=/private/tmp/claude-501/s/743247080670/scratchpad/bench
for r in 1 2 3; do for t in 1 2 3; do [ "$r$t" = 11 ] || $B/run.sh pi-cloud $t $r; done; done
for r in 2 3; do for t in 1 2 3; do $B/run.sh cc-cloud $t $r; done; done
echo CLOUD-DONE >> $B/out/summary.txt
