---
date: 2026-12-03
type: single
source: repurposed
source_post: /posts/googlefinance-taiwan-stock/
idea: GOOGLEFINANCE 代號沒加 TPE:，"2330" 會抓到一檔港股（China Uptown Group，HKD，0.2）而且不會報錯
topic: 台股
tags: [Google Sheet, 台股, GOOGLEFINANCE]
status: published
threads_url: https://www.threads.com/@homuchen.build.ai/post/DggguvPGVl-
published_at: 2026-12-04T09:21:10+08:00
---

在 Google Sheet 只寫 "2330"，
GOOGLEFINANCE 抓到的不是台積電，是一檔港股😱

我 10/28 實測：回傳的公司是 China Uptown Group，幣別 HKD，現價 0.2。

而且它不會報錯。
你只會看到一個很小的數字，還以為台積電崩盤了🤣

正確寫法要加交易所前綴：
=GOOGLEFINANCE("TPE:2330","price")

不放心的話，再用一格檢查幣別：
=GOOGLEFINANCE("TPE:2330","currency")
台股應該回傳 TWD ✅
