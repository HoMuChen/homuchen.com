---
date: 2026-12-03
type: single
source: repurposed
source_post: /posts/mcp-server-tutorial-for-your-own-system/
idea: 用口語回報進度測 AI：改版前 3 次都直接寫入系統，改版後 3 次都先列出來等同意；模型沒換，換的是系統給 AI 的說明
topic: claude code
tags: [Claude Code, MCP, AI Agent]
status: published
threads_url: https://www.threads.com/@homuchen.build.ai/post/DghdHKomZeL
published_at: 2026-12-04T18:09:01+08:00
---

跟 AI 說「首頁做好了」，
它該直接改系統，還是先問你一聲？

我幫自己的專案管理系統做了 MCP server，讓人直接跟 Claude 講話就能回報進度。

改版前，我用 3 句不同的口語回報去測：
AI 3 次都直接寫進系統，其中一次寫完才回頭問「50% 合理嗎？」😅

改版後，連線說明寫清楚「先列出來、同意再改」，工具回傳也附上引導。
同樣 3 句話，3 次都先列出要改什麼，等同意才送出✅

模型沒換，換的是系統給 AI 的說明。

---

補充：這是用事先寫好的句子測 Claude Sonnet，每句只跑一次，不是真人測試；引導和連線說明是一起改的，分不出誰的功勞大。
