---
date: 2026-12-02
type: single
source: repurposed
source_post: /posts/ai-coding-trading-bot-bugs/
idea: 期貨回測換月用比例還原，把隔夜真實漲跌一起抹掉，憑空多出獲利；回測最可怕的是讓結果變好看的 bug
topic: 台股
tags: [台股, 回測, 期貨]
status: published
threads_url: https://www.threads.com/@homuchen.build.ai/post/Dgq3S8HE0C-
published_at: 2026-12-08T09:50:52+08:00
---

回測最可怕的 bug，是讓結果變好看的那種。

我的期貨網格回測，每到換月那幾天，常常出現漂亮的獲利。
看起來很棒，其實是假的。

期貨每個月到期，回測要把不同月份的合約接成一條連續價格。
常見做法是「比例還原」，把換月當天新舊合約之間的跳空抹平。

但它連那天晚上真實發生的漲跌也一起抹掉了。
回測裡的部位沒吃到隔夜的下跌，卻吃到了隔天的反彈，憑空多出一筆獲利。

後來改用原始近月價格回測，讓留倉部位真實承受換月價差，跟實盤程式讀到的價格一致。

結果變差，你會去查。
結果變好，你只會開心。

所以現在回測突然變好，我第一件事是問 Claude：「列出可能讓結果被高估的原因。」

---

這是我用 Claude Code 寫交易程式修過的 7 個 bug 之一，全部都沒報錯～
👉 完整做法：https://homuchen.com/posts/ai-coding-trading-bot-bugs/
