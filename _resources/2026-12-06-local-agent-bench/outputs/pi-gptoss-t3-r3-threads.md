---
date: 2026-12-07
type: single
source: repurposed
source_post: /posts/what-is-backtesting/
tags: [回測, 股票回測, AI]
status: draft
threads_url:
---

**回測是什麼？**
把你想要的交易規則寫成程式，套用歷史價格模擬；看過去是否會賺錢、最大回撤、勝率等指標。

**5 步流程**
1. 定義策略 2. 取得乾淨數據（還原股價）3. 每日模擬交易 4. 扣除手續費+證交稅 5. 看報酬、MDD、勝率。

**常見坑 (6 個) 速記表**
1️⃣ 沒算成本 2️⃣ 前瞻偏差 3️⃣ 倖存者偏差 4️⃣ 資料錯誤 5️⃣ 過度擬合 6️⃣ 修 bug 後不重跑。 

請先把規則寫成 `HYPOTHESES.md`，確認後再跑；如果結果太好，要先抽查資料或偷看未來的可能。

— HoMuChen