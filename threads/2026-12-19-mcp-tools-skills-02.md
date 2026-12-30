---
date: 2026-12-19
type: single
source: repurposed
source_post: /posts/mcp-tools-skills/
idea: 幫 agent 接上抓股價的能力後，它抓得到資料卻不會用，只丟回一坨原始數字；缺的不是工具，是教它怎麼做的 skill（廚師沒有食譜）
topic: AI Agent
tags: [Agent Skills, AI Agent, 台股]
status: approved
threads_url:
---

第一次幫股票 agent 接上 FinMind，它終於抓得到即時行情了，我超有成就感🎉

結果一問「台積電現在的狀況」，
它把一坨原始數字丟回來。
不會算指標、不會判斷強弱，也不會挑出我在意的訊號。

就像請了一個廚師，給他全套廚具跟滿冰箱的食材，
他卻站在廚房中間發呆。
因為沒人給他食譜。

後來我把整套流程寫成一份 skill：
抓哪幾項資料、算什麼指標、漲跌幅和量能到什麼門檻才算訊號、用什麼格式整理。
之後它每次分析，打開 skill 照著做就好。

多數人卡住的不是「接不接得到資料」，
而是「agent 不知道怎麼用資料」。
