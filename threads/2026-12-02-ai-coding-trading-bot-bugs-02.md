---
date: 2026-12-02
type: single
source: repurposed
source_post: /posts/ai-coding-trading-bot-bugs/
idea: 撤單判斷因為券商回傳 "OrderStatus.Cancelled" 而失效，是靠上線前掛一張不會成交的真實限價單才抓到
topic: claude code
tags: [Claude Code, 自動交易, AI 寫程式]
status: published
threads_url: https://www.threads.com/@homuchen.build.ai/post/DgjFw3RmQOp
published_at: 2026-12-05T09:23:40+08:00
---

"OrderStatus.Cancelled" vs "Cancelled"

就差這個前綴，我的自動下單機器人「撤單判斷」完全沒作用。

券商回傳的狀態長前面那樣，Claude 寫的程式卻在完全比對後面那個字串。
沒報錯、沒當掉，log 看起來一切正常。

更妙的是，同一個函式裡判斷「成交」那行本來就用子字串比對，所以成交沒問題，只有撤單漏掉。兩種寫法混在一起，一眼根本看不出來。

怎麼抓到的？
上線前我叫 Claude 做一次真實下單測試：掛一張價格很低、不會成交的買單，等它逾時，看程式會不會自己撤單。

沒這次測試，它上線後就會把「已撤單」當成「還在等」，帳本從此跟實際對不起來。

模擬環境過了不算數，跟錢有關的流程，一定要在真實環境用最小部位走一次✅

---

其他 6 個「能跑但錯」的 bug 也整理在這篇～
👉 完整做法：https://homuchen.com/posts/ai-coding-trading-bot-bugs/
