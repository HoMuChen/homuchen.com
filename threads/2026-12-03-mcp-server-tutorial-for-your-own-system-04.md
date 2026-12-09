---
date: 2026-12-03
type: single
source: repurposed
source_post: /posts/mcp-server-tutorial-for-your-own-system/
idea: 做 MCP server 時工具要照「人要做的事」切，不要照 API 切：用 my_work、report_work 取代一支支 API
topic: AI Agent
tags: [MCP, AI Agent, Claude Code]
status: published
threads_url: https://www.threads.com/@homuchen.build.ai/post/Dgta_rKGU9F
published_at: 2026-12-09T09:41:25+08:00
---

做 MCP server 最直覺的做法，是把現有 API 一支一支包成工具：
get_tasks、update_task、create_comment……

但新人不會說「我要 update task」。
他會說：「這三個做完了，那個卡住」。

照 API 切，AI 要連續呼叫好幾次，中間每一步都可能出錯。

所以我的專案管理系統給執行者的主要工具只有兩個：
📋 my_work：我現在該做什麼
✅ report_work：一次回報很多個任務，做完的、開始做的、卡住的

只做完一部分？用 split_task 拆成子任務、先勾掉做完的，不用估百分比。

Anthropic 談寫工具的文章裡有一句我很喜歡：
寫工具說明時，想想你會怎麼跟一個新同事解釋它。

---

約 90 行的 MCP server 範例，跟另外 4 個讓新人好上手的設計，都整理在這篇～
👉 完整做法：https://homuchen.com/posts/mcp-server-tutorial-for-your-own-system/
