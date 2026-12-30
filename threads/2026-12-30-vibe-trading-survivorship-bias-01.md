---
date: 2026-12-30
type: single
source: standalone
source_post:
related_post: /posts/what-is-backtesting/
idea: GitHub 4.5 萬星的 Vibe-Trading 交易 agent：問題→研究報告→回測→模擬組合，README 自己就寫出用現在成分股回測有倖存者偏差；回測最容易被忽略的坑
topic: AI Agent
tags: [交易 agent, 回測, 倖存者偏差]
status: approved
threads_url:
---

GitHub 上有個 4.5 萬星的開源交易 agent：港大 HKUDS 的 Vibe-Trading。

丟一個投資問題給它，它會產出研究報告、可以跑的回測、模擬投資組合，
也能在你設定的範圍內，授權券商幫你下單。

但我最欣賞的是 README 裡一句很老實的話：
用「現在的成分股」做歷史回測，會有倖存者偏差。

這是回測最容易被忽略的坑：
只拿「現在還在交易」的股票回測，那些中途下市、跌到消失的公司都被排除了，結果自然偏好看。

工具越來越強，回測一鍵就跑得出來，
但看懂回測哪裡會騙人，還是得靠自己。

---

專案：https://github.com/HKUDS/Vibe-Trading
回測還有哪些坑，我整理在這篇：https://homuchen.com/posts/what-is-backtesting/
