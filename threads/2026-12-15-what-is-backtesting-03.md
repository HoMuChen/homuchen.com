---
date: 2026-12-15
type: single
source: repurposed
source_post: /posts/what-is-backtesting/
idea: 資料本身有錯：減資復牌看起來一天暴漲 +133%、int32 溢位讓台積電 19 天市值只剩 1/12；最可怕的是讓結果變好看的 bug
topic: 台股
tags: [回測, 資料品質, 台股]
status: published
threads_url: https://www.threads.com/@homuchen.build.ai/post/DhHMqRsmQlY
published_at: 2026-12-19T09:56:19+08:00
---

抽查台股資料，發現有股票一天漲了 133%😱

逐筆看下去，幾乎都是減資停牌兩週後復牌。
我用的還原股價只還原股利、沒還原減資，
股東價值沒變，價格卻像是一天暴漲。
如果你的策略在找「突然創新高的股票」，就會一直買到這種假訊號。

另一個更離譜：
2010 年初有一段資料，股數卡在 2,147,483,647，剛好是電腦 int32 整數的上限。
結果台積電有 19 天的市值，只有真值的 1/12。

回測再嚴謹，資料錯了，結果就是錯的。

而且最可怕的是讓結果變好看的 bug：
結果變差你會去查，結果變好你只會開心😂

---

我現在叫 AI 回測時一定加一句：「結果太好的話，先抽查有沒有偷看未來資料、或資料本身有異常，再告訴我」
👉 完整做法：https://homuchen.com/posts/what-is-backtesting/
