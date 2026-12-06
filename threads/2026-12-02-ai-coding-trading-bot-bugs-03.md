---
date: 2026-12-02
type: single
source: repurposed
source_post: /posts/ai-coding-trading-bot-bugs/
idea: 把門檻設成 0 想關掉功能，程式卻把 0 當門檻、條件永遠成立；設定值要講清楚「關閉」怎麼表達
topic: Vibe Coding
tags: [Vibe Coding, AI 寫程式, Claude Code]
status: published
threads_url: https://www.threads.com/@homuchen.build.ai/post/DgmlJKYmXpR
published_at: 2026-12-06T17:55:09+08:00
---

把門檻設成 0，想說這樣就關掉了吧？
結果它反而變成最常觸發的條件😂

我的網格提醒程式有個功能：槓桿太高就提醒我減碼。
在另一檔商品上不想用，我就把減碼門檻設成 0。

結果只要價格一反彈，它就叫我減碼。

因為程式的判斷是「目前槓桿 > 門檻」。
我心裡想的是「0 = 關閉」，程式只看到一個數字 0。
只要有部位，槓桿一定大於 0，條件永遠成立。

修法很簡單：門檻是 0 或沒設定，才是真的關閉。

「0 代表關掉」是人的直覺，不是程式的。
每一個設定值，「關閉」要怎麼表達都要講清楚，最好寫進給 AI 的 instruction 檔，不然它只會照字面處理。

你們的設定檔裡，有沒有這種只有自己懂的「0」？🤔
