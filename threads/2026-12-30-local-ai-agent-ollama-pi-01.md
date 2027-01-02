---
date: 2026-12-30
type: single
source: repurposed
source_post: /posts/local-ai-agent-ollama-pi/
idea: Qwen4 開源但最小 36GB，24GB Mac 塞不下；24GB 能跑的 gpt-oss:20b 我實測當 agent：查詢勉強可以，守規範的工作 0/3
topic: AI Agent
tags: [本地 AI, Ollama, gpt-oss, AI Agent]
status: published
threads_url: https://www.threads.com/@homuchen.build.ai/post/DhsHaBzmTb1
published_at: 2027-01-02T18:02:18+08:00
---

阿里巴巴這個月開源了 Qwen4，Ollama 上就抓得到。
但我一看大小：最小的版本 36GB，我的 24GB MacBook 根本塞不下😂

那 24GB 到底能跑什麼？我之前實測過 OpenAI 開源的 gpt-oss:20b，
接上 pi 當 agent，拿我每天的真實工作出題，各跑 3 次：

・查清單：3/3，但平均 73 秒（Claude Code + Sonnet 11 秒）
・跑 lint 修連結：2/3，失敗那次順手把圖片語法改壞
・照 repo 規範寫一則 Threads：0/3

本地模型做「查詢、跑工具」勉強可以，
要守一堆規範的工作，還差很遠。

---

五種組合的成績表、24GB 怎麼算記憶體、記憶體更多可以試哪些模型，都在這篇：
https://homuchen.com/posts/local-ai-agent-ollama-pi/
