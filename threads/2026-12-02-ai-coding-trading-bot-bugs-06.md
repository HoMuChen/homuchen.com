---
date: 2026-12-02
type: thread
source: repurposed
source_post: /posts/ai-coding-trading-bot-bugs/
idea: 整理用 AI 寫交易程式修過的 7 個 bug，共通點是沒有一個報錯，全是錯的假設；附上分類清單
topic: AI觀察
tags: [AI觀察, AI 寫程式, Vibe Coding]
status: published
threads_url: https://www.threads.com/@homuchen.build.ai/post/Dgv-9avE6PW
published_at: 2026-12-10T09:34:19+08:00
---

我翻了自己交易程式的 git 紀錄，整理用 Claude Code 寫程式這段時間修過的 7 個 bug。

整理完發現：沒有一個讓程式當掉，沒有一個是語法問題。

全部都「跑得好好的」，只是給你錯的答案👇

---

外部世界猜錯的：
1️⃣ API 筆數上限：全市場一天約 46,000 筆，查多天只拿到第一天
2️⃣ 券商狀態字串多了前綴，撤單判斷失效
3️⃣ 盤中累積量拿去比全天平均，早上幾乎每檔都「量縮」

資料處理的隱含假設：
4️⃣ 期貨換月比例還原，回測憑空多出獲利

---

自己的規則沒被執行的：
5️⃣ 門檻設 0 想關閉，0 被當成門檻
6️⃣ 槓桿上限欄位沒被讀，只看保證金會買到約 7 倍
7️⃣ 轉倉日先轉倉才停利，多花一次成本搬一個馬上要賣的部位

AI 很會把每一步寫對。
錯的都是它沒看過的真實世界，還有步驟之間的順序。

---

所以我現在的前提是：程式一定有我還沒發現的 bug。
下單前每一輪先跟券商對帳，對不上就停機，讓 bug 發生時能立刻被發現，不要累積下去。

每個 bug 的症狀、原因、怎麼修都寫在這～
👉 完整做法：https://homuchen.com/posts/ai-coding-trading-bot-bugs/
