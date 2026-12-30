---
date: 2026-12-30
type: single
source: standalone
source_post:
related_post: /posts/mcp-tools-skills/
idea: TypeScript 圈的 Matt Pocock 把自己每天用的 skills 開源（36 萬星）：skill 不用多花俏，就是把自己會重複的工作流程寫下來
topic: claude code
tags: [Agent Skills, Claude Code, Matt Pocock]
status: approved
threads_url:
---

TypeScript 圈很有名的 Matt Pocock，把他自己每天在用的 agent skills 整包開源了，GitHub 已經 36 萬星。

README 第一行寫：「Skills for Real Engineers. Straight from my .agents directory.」
裡面是二十幾個他真的在用的流程，像 /tdd、/diagnosing-bugs、/improve-codebase-architecture。

我覺得最值得學的不是哪一個 skill，是這個做法本身：
skill 不用多花俏，就是把你自己會重複做的流程寫下來，
讓 agent 下次照著做，不用你每次重講。

我那隻台股 agent 也是這樣：抓哪些資料、算什麼指標、到什麼門檻算訊號，全寫在一份 skill 裡。

Claude Code、Codex、Gemini CLI 都裝得起來，安裝指令放留言👇

---

Claude Code：claude plugin install mattpocock-skills@claude-plugins-official
其他 agent：npx skills@latest add mattpocock/skills -a <agent>
專案：https://github.com/mattpocock/skills

我怎麼想 skill、MCP、tool 的差別：https://homuchen.com/posts/mcp-tools-skills/
