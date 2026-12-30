---
date: 2026-12-30
type: single
source: repurposed
source_post: /posts/local-ai-agent-ollama-pi/
idea: 想省錢不一定要本地模型：ChatGPT 免費帳號接 pi 跑 9 次成功 8 次、快 3–5 倍；本地模型的價值是隱私
topic: AI Agent
tags: [ChatGPT, pi, 本地 AI, AI Agent]
status: approved
threads_url:
---

想用本地 AI 是為了省錢？我測完的建議是：先試 ChatGPT 免費帳號。

pi 這個 agent 可以直接用 ChatGPT 帳號登入，用的是方案內的 Codex 額度。
我用免費帳號跑同樣的 9 次測試：

・ChatGPT 免費帳號 + pi：8/9
・本地 gpt-oss:20b + pi：5/9
・速度還快 3～5 倍

（pi 的文件寫，Claude 訂閱接第三方 agent 會算進 extra usage 另外收費；Google 目前只能用 API key 付費。）

所以本地模型真正的價值不是省錢，
是處理那些不能離開你電腦的資料，像公司財務、私人憑證。

---

我建議怎麼依資料敏感度分工，寫在這篇最後一段：
https://homuchen.com/posts/local-ai-agent-ollama-pi/
