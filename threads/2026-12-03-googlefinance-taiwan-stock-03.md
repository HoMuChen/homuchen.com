---
date: 2026-12-03
type: single
source: repurposed
source_post: /posts/googlefinance-taiwan-stock/
idea: 一條公式在儲存格畫出近 90 天走勢：SPARKLINE 包 GOOGLEFINANCE 歷史收盤價，跟證交所逐筆比對一致
topic: Google Sheet
tags: [Google Sheet, 台股, SPARKLINE]
status: published
threads_url: https://www.threads.com/@homuchen.build.ai/post/DgoPWGfmfe1
published_at: 2026-12-07T09:23:09+08:00
---

一條公式，在 Google Sheet 的儲存格裡畫出台積電近 90 天走勢📈

=SPARKLINE(GOOGLEFINANCE("TPE:2330","close",TODAY()-90,TODAY()))

GOOGLEFINANCE 加上日期，會吐出一整段每日收盤價；
SPARKLINE 再把它畫成一條迷你折線圖。
每天打開都是最新的，不用手動更新。

我拿 10 月中 8 個交易日的收盤價跟證交所資料逐筆比對，日期和價格全部一致。

兩個小地方要注意：
・只有開盤日才有資料，週末、休市日會自動跳過
・用 "all" 一次抓開高低收時，歷史成交量跟證交所對不上，參考就好
