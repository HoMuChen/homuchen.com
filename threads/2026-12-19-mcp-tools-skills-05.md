---
date: 2026-12-19
type: thread
source: repurposed
source_post: /posts/mcp-tools-skills/
idea: 幫 agent 加能力的三步順序：先寫一個 skill → 需要外部資料先找現成 MCP、沒有就叫 AI 寫 script → 把 script 用法寫進 skill 復用
topic: AI Agent
tags: [AI Agent, Agent Skills, MCP]
status: approved
threads_url:
---

想讓 AI agent 多會一點事，不用一開始就糾結要不要寫 MCP。

我的順序是：
先問「它知道怎麼做嗎」，再問「它接得到嗎」。

照這三步走最輕鬆👇

---

① 先寫一個 skill

挑一件 agent 常做、又有固定步驟的事，
用人話把流程寫成一份 Markdown：先做什麼、再做什麼、用什麼標準判斷。

這就是你的第一個 skill。不用寫程式，也可以直接叫 AI 幫你整理。

---

② 需要外部資料，先找現成 MCP

服務已經有現成的 MCP server，插上就能用。
沒有的話，叫 AI 讀 API 文件、寫一支 script 直接打 API。

只有「沒現成、長期重度用、又想標準化」時，才值得自己寫 MCP server。

---

③ 把 script 的用法寫進 skill

這樣 script 跟流程就綁在一起復用了，
下次 agent 會自己照著做，不用你每次重講✅

大部分人需要的是更好的 skill，而不是更複雜的 MCP。

👉 完整做法：https://homuchen.com/posts/mcp-tools-skills/
