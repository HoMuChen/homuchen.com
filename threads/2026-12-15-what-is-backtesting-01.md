---
date: 2026-12-15
type: single
source: repurposed
source_post: /posts/what-is-backtesting/
idea: 回測出勝率 84% 的台積電策略，拆開看短線子策略每筆毛賺 0.28%、成本 0.585%，扣完每筆虧 0.3%；勝率高不等於有賺
topic: 台股
tags: [回測, 台股, 交易成本]
status: published
threads_url: https://www.threads.com/@homuchen.build.ai/post/DhEj2zMmZk0
published_at: 2026-12-18T09:21:16+08:00
---

我回測出一個台積電策略，每筆勝率 84%。
十筆有八筆賺，看起來超厲害😎

結果拆開一看，裡面有個專做短線的子策略：
・每筆平均毛賺 0.28%
・台股買賣一趟的手續費＋證交稅是 0.585%
・扣完之後，每筆平均其實虧 0.3%

那個 84%，是一堆「小贏、但付不起成本」的交易堆出來的。

後來把它改成目標 +6% 的波段，整套勝率掉到 73%，但每一池都真的有賺。
勝率下降，才是還原真相。

看到別人的回測截圖，我現在第一個問題都是：有扣成本嗎？

---

回測還有另外 5 個坑（偷看未來、倖存者偏差、資料有錯⋯⋯），我都踩過，整理在這篇～
👉 完整做法：https://homuchen.com/posts/what-is-backtesting/
