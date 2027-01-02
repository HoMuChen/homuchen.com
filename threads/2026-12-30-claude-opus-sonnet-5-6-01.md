---
date: 2026-12-30
type: single
source: standalone
source_post:
related_post: /posts/local-ai-agent-ollama-pi/
idea: Claude Opus 5.6 / Sonnet 5.6 發布：Opus 同價變強，但 Sonnet 5.6 在 Terminal-Bench 反而略低於 5.5；換模型前用自己的工作出題測
topic: claude code
tags: [Claude, Opus 5.6, Sonnet 5.6]
status: published
threads_url: https://www.threads.com/@homuchen.build.ai/post/DhrMcQDE1LC
published_at: 2027-01-02T09:27:02+08:00
---

Anthropic 12/21 發布了 Claude Opus 5.6 和 Sonnet 5.6。

官方的表裡有個小細節很有意思：
・Opus 5.6 價格不變，Terminal-Bench 從 69.2% 進步到 73.0%
・Sonnet 5.6 在同一項反而從 68.8% 小退到 67.9%
・Sonnet 5.6 也變成 claude.ai 免費方案的預設模型

新模型不一定每一項都比較強，看你在意的是哪一項。

所以我測模型的方式一直都一樣：
不看別人的 benchmark，拿自己每天真的在做的工作出題，每題跑 3 次。
上次測本地模型就是拿我的內容 repo 出了三道題，才發現它能做跟不能做的，跟我原本想的差很多。

你換新模型的時候，都怎麼判斷它有沒有比較好？

---

官方公告與完整比較表：https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6
我用自己工作出題測模型的做法：https://homuchen.com/posts/local-ai-agent-ollama-pi/
