---
date: 2026-12-03
type: single
source: repurposed
source_post: /posts/googlefinance-taiwan-stock/
idea: GOOGLEFINANCE 抓不到上櫃股：TPE:、TPEX:、TWO: 三種前綴實測都是 #N/A；一兩檔可以用 IMPORTXML 抓 Yahoo
topic: Google Sheet
tags: [Google Sheet, 台股, GOOGLEFINANCE]
status: published
threads_url: https://www.threads.com/@homuchen.build.ai/post/Dgj62yZGaSU
published_at: 2026-12-05T17:07:20+08:00
---

網路上很多文章說，上櫃股用 TPEX: 就抓得到。

我 2026/10/28 實測環球晶（6488）：
TPE:6488 ❌ #N/A
TPEX:6488 ❌ #N/A
TWO:6488 ❌ #N/A

三種寫法全部抓不到。
連 00679B 這種債券 ETF 也一樣，因為它其實掛在櫃買中心。

只有一兩檔上櫃股的話，可以改用 IMPORTXML 直接抓 Yahoo 股市的網頁（公式放留言👇）
實測抓到 849，跟櫃買中心的收盤價一樣。
缺點是 Yahoo 一改版就會壞，檔數多的話改用 API 比較穩。

---

抓上櫃股的公式（換股票改網址裡的代號）：
=IMPORTXML("https://tw.stock.yahoo.com/quote/6488.TWO","//span[contains(@class,'Fz(32px)')]")

第一次用要按上方的「允許存取」，不然會顯示 #REF!。上市、ETF、上櫃的實測都整理在這篇～
👉 完整做法：https://homuchen.com/posts/googlefinance-taiwan-stock/
