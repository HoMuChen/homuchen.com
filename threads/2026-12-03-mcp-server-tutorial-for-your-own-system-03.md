---
date: 2026-12-03
type: single
source: repurposed
source_post: /posts/mcp-server-tutorial-for-your-own-system/
idea: 引導寫錯，AI 會很有自信地帶錯：叫客戶「交了跟我說」，但客戶沒權限標完成；給 AI 的引導也要寫自動測試
topic: AI Agent
tags: [MCP, AI Agent, 測試]
status: published
threads_url: https://www.threads.com/@homuchen.build.ai/post/DgpEiOeGUJX
published_at: 2026-12-07T17:07:55+08:00
---

AI 很貼心地跟客戶說：
「照片逾期了，如果其實已經交了，請跟我說～」

聽起來沒問題對吧？
問題是系統規則裡，客戶根本不能把任務標成完成。他真的說了，AI 也做不到😂

這是我幫專案管理系統寫「新人引導」時測到的。
引導漏了一條規則，AI 就很有自信地照著帶錯。

補上「照片給了 → 幫他在任務上留言告訴 PM」再測，它就改口：
「指派給您的項目不能直接標完成，我可以幫您留言，這樣送出可以嗎？」

後來我把引導也寫成自動測試：用每種角色的帳號照著引導真的跑一次，權限做不到就失敗。

給 AI 看的說明，也是程式的一部分，一樣要測✅
