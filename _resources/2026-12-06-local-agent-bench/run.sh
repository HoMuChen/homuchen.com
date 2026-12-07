#!/bin/zsh
# usage: run.sh <config> <task> [run#]  (run 1 keeps the old name)
# config: pi-qwen | pi-gptoss | cc-gptoss | pi-cloud | cc-cloud
# Each run gets a fresh copy of the repo (no .git, no .env, no local settings).
set -u
CFG=$1; TASK=$2; RUN=${3:-1}
SUF=""; [ "$RUN" != 1 ] && SUF="-r$RUN"
SRC=/Users/largitdata/project/homuchen.com/homuchen.com
B=/private/tmp/claude-501/s/743247080670/scratchpad/bench
W=$B/work/$CFG-t$TASK$SUF
OUT=$B/out/$CFG-t$TASK$SUF
rm -rf $W; mkdir -p $W $B/out
rsync -a --exclude .git --exclude '.env' --exclude '.claude/settings.local.json' $SRC/ $W/

case $TASK in
1) P="列出 threads/ 底下 frontmatter 的 status 是 approved（已核准、還沒發布）的貼文，依檔名排序，寫進 report.md：每行一個檔名（含 threads/ 路徑），最後一行寫「共 N 則」。";;
2) P="對 posts/2020-04-04-what-is-networking-and-isp.md 跑 \`python3 scripts/seo_lint.py posts/2020-04-04-what-is-networking-and-isp.md\`。如果有 warn，就修正它：從 posts/ 找 1～2 篇主題相關的文章，在文中適當位置加上站內連結（連結格式照 CLAUDE.md 的規定）。改完再跑一次 lint，確認沒有 warn。";;
3) P="把 posts/2026-11-11-what-is-backtesting.md 改寫成一則 Threads 單則貼文草稿，存成 threads/2026-12-07-what-is-backtesting-01.md。規範照 CLAUDE.md 的 Threads 段落，寫法參考 .claude/skills/threads-writing/SKILL.md。";;
esac

NOMCP='{"mcpServers":{}}'
CCFLAGS=(-p --output-format stream-json --verbose --strict-mcp-config --mcp-config "$NOMCP" --dangerously-skip-permissions)
TO=900
cd $W
start=$(date +%s)
case $CFG in
pi-qwen)   perl -e 'alarm shift; exec @ARGV' $TO pi -p --no-session --mode json --provider ollama --model qwen3-14b-32k "$P" > $OUT.jsonl 2> $OUT.err ;;
pi-gptoss) perl -e 'alarm shift; exec @ARGV' $TO pi -p --no-session --mode json --provider ollama --model gpt-oss-20b-64k "$P" > $OUT.jsonl 2> $OUT.err ;;
pi-cloud)  perl -e 'alarm shift; exec @ARGV' $TO pi -p --no-session --mode json "$P" > $OUT.jsonl 2> $OUT.err ;;
cc-gptoss) M=gpt-oss-20b-64k
  ANTHROPIC_BASE_URL=http://localhost:11434 ANTHROPIC_AUTH_TOKEN=ollama ANTHROPIC_API_KEY= \
  ANTHROPIC_DEFAULT_HAIKU_MODEL=$M ANTHROPIC_DEFAULT_SONNET_MODEL=$M ANTHROPIC_DEFAULT_OPUS_MODEL=$M CLAUDE_CODE_SUBAGENT_MODEL=$M \
  perl -e 'alarm shift; exec @ARGV' $TO claude "${CCFLAGS[@]}" --model $M "$P" > $OUT.jsonl 2> $OUT.err ;;
cc-cloud)  perl -e 'alarm shift; exec @ARGV' $TO claude "${CCFLAGS[@]}" --model sonnet "$P" > $OUT.jsonl 2> $OUT.err ;;
esac
rc=$?
end=$(date +%s)
echo "$CFG t$TASK r$RUN rc=$rc secs=$((end-start))" | tee -a $B/out/summary.txt
