---
date: 2026-12-15
type: thread
source: repurposed
source_post: /posts/what-is-backtesting/
idea: 不會寫程式也能用 Claude Code＋FinMind 回測台股：一段可照抄的回測指令，重點是先確認規則再跑、結果太好先抽查
topic: claude code
tags: [回測, Claude Code, FinMind]
status: published
threads_url: https://www.threads.com/@homuchen.build.ai/post/DhJsMN4k2fV
published_at: 2026-12-20T09:10:32+08:00
---

不會寫程式，也能叫 AI 回測台股。

我的組合是 Claude Code＋FinMind：
FinMind 給台股資料，Claude Code 寫程式、跑程式、整理結果。
你只要用中文把規則和規矩講清楚。

下面這段指令可以直接照抄，第一行換成你自己的策略👇

---

幫我回測這個台股策略：股價站上 200 日均線就買進，跌破就賣出，標的 0050。

回測規矩：
1. 資料用 FinMind 的還原股價，期間 2010-01-01 到 2019-12-31（先不要碰 2020 以後的資料）
2. 收盤出訊號、隔天開盤價成交，不能用當天收盤價成交
3. 每筆交易扣成本：買 0.1425%、賣 0.1425% + 證交稅 0.3%（ETF 證交稅是 0.1%）
4. 跟「同期間買進持有」比較

---

5. 輸出：年化報酬、最大回撤、交易次數、勝率、每筆扣成本後的平均報酬，以及逐年報酬表
6. 跑之前先把規則寫成一份文件給我確認，確認後才跑
7. 結果太好的話，先抽查有沒有偷看未來資料、或資料本身有異常，再告訴我

最後兩條最重要✅
先確認規則再跑，避免 AI 理解錯你的策略；
結果太好先抽查，防的是「偷看未來」跟「資料有錯」。

---

如果策略有選股（例如每月買殖利率最高的 20 檔），再加一條：「股票池要包含後來下市的股票」，不然會掉進倖存者偏差。

還原股價要 FinMind 付費方案；用免費版的話，叫 AI 改抓一般股價，再自己把配息加回去。

AI 只會照你的規則算，不會主動告訴你規則有沒有作弊，規矩要自己定。

👉 完整做法：https://homuchen.com/posts/what-is-backtesting/
