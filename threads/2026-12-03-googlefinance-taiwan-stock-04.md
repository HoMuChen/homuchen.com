---
date: 2026-12-03
type: single
source: repurposed
source_post: /posts/googlefinance-taiwan-stock/
idea: 一張打開就自己更新的持股損益表：只填代號、股數、成本價，其他用公式；changepct 別再套百分比、volume 單位是股
topic: 台股
tags: [Google Sheet, 台股, GOOGLEFINANCE]
status: published
threads_url: https://www.threads.com/@homuchen.build.ai/post/DgrtQU9GQTh
published_at: 2026-12-08T17:42:13+08:00
---

一張打開就自己更新的持股損益表，只要自己填三欄：
代號、股數、成本價。

剩下交給公式（第 2 列寫好往下拉）：
現價 =GOOGLEFINANCE(A2,"price")
今日漲跌% =GOOGLEFINANCE(A2,"changepct")
市值 =B2*D2
未實現損益 =(D2-C2)*B2

兩個實測時發現的小坑：
・changepct 回傳 1.04 就是漲 1.04%，再套百分比格式會變成 104%😱
・volume 的單位是「股」，換成張要除以 1000

你們現在都用什麼追蹤持股？App、試算表，還是券商自己的頁面？
