---
date: 2026-12-02
type: single
source: repurposed
source_post: /posts/ai-coding-trading-bot-bugs/
idea: 一個馬上能用的 prompt：寫完程式後叫 AI 列出它對外部資料、API、時間的假設
topic: claude code
tags: [Claude Code, Prompt, AI 寫程式]
status: published
threads_url: https://www.threads.com/@homuchen.build.ai/post/DguV7ohmeDP
published_at: 2026-12-09T18:16:08+08:00
---

Claude Code 寫完一段程式，我現在一定會追問這一句：

「這段程式做了哪些關於外部資料、API 回傳格式、時間的假設？哪些假設如果不成立，程式不會報錯但結果會錯？」

AI 自己寫的時候不一定會想到，
但叫它回頭檢查，常常就自己列出來了。

為什麼特別問「外部」？
因為我用 AI 寫交易程式修過的 bug，幾乎都卡在這：
・API 一次回傳有筆數上限，多天只拿到第一天
・券商的狀態字串多了一個前綴
・盤中累積量拿去跟全天平均比，早上永遠「量縮」

它沒真的跑過、看過外面的世界，最容易猜錯的就是這些。

AI 把「寫」變快了，「確認它是對的」還是得你來問😎
