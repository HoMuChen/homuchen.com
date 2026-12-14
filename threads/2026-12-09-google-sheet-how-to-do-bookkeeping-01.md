---
date: 2026-12-09
type: single
source: repurposed
source_post: /posts/google-sheet-how-to-do-bookkeeping/
idea: 記帳的各分類小計不用每類各打一條 SUMIF，用一條 QUERY 就自動列出、新增資料自動更新
topic: Google Sheet
tags: [Google Sheet, 記帳, QUERY]
status: published
threads_url: https://www.threads.com/@homuchen.build.ai/post/Dg7I3uOmY2h
published_at: 2026-12-14T17:32:19+08:00
---

用 Google Sheet 記帳的人，月底是不是還在一個分類一條 SUMIF？😂

食一條、衣一條、行一條、娛樂一條……
其實一條 QUERY 就全部算完：

=QUERY(A:D, "select C, sum(D) where C is not null group by C label sum(D) '總額'")

（A 日期、B 項目、C 分類、D 金額）

它會自動列出每個分類各花了多少。
之後多記一筆，小計就跟著更新，
等於一個會自己長大的小 dashboard 😎

---

SUMIF、SUM、SPARKLINE 趨勢圖這幾個記帳公式，還有用表單記帳的做法都整理在這篇～
👉 完整做法：https://homuchen.com/posts/google-sheet-how-to-do-bookkeeping/
