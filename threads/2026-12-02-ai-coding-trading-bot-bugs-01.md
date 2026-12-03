---
date: 2026-12-02
type: single
source: repurposed
source_post: /posts/ai-coding-trading-bot-bugs/
idea: AI 寫的下單程式只檢查保證金夠不夠，設定檔裡的槓桿上限根本沒被讀，會一路買到約 7 倍
topic: 台股
tags: [台股, Claude Code, 自動交易]
status: published
threads_url: https://www.threads.com/@homuchen.build.ai/post/Dgewz2RGbEX
published_at: 2026-12-03T17:03:18+08:00
---

設定檔裡明明有「槓桿上限」這個欄位，
Claude 寫的下單邏輯卻一次都沒讀過它😱

下單前的檢查只看一件事：可用保證金夠不夠？夠，就買。

問題是小型台積電期貨的保證金只有 13.5%。
只看保證金的話，程式會一路買到保證金用光，大約 7 倍槓桿，遠遠超過我設的上限。

我在 commit message 裡直接寫了「修真錢安全漏洞」。

修法是下單前多一道檢查：
買進後的部位總價值，不能超過「真實帳戶權益 × 槓桿上限」。

「有這個欄位」不等於「程式有在用這個欄位」。
每個安全限制，都要真的製造一個該被擋的情境，看它會不會擋。

---

補充：權益是每次向券商查回來的真實數字，不是設定檔裡寫死的值。這樣入金、出金之後，上限會自己跟著調整。我後來用不同的帳戶權益去測，確認到上限真的會擋～
