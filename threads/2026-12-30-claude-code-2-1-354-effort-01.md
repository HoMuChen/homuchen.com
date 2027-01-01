---
date: 2026-12-30
type: single
source: standalone
source_post:
related_post: 
idea: Claude Code 2.1.354 換成 Opus/Sonnet 5.6 預設，effort 從 medium 開始、之前存的 effort/auto-compact 會被重設；另外 subagent 同時上限 20→64
topic: claude code
tags: [Claude Code, Opus 5.6, effort]
status: published
threads_url: https://www.threads.com/@homuchen.build.ai/post/Dhplln9E6W0
published_at: 2027-01-01T18:28:16+08:00
---

Claude Code 更新到 2.1.354 的人，記得檢查一下 effort。

這版把預設換成 Opus 5.6 和 Sonnet 5.6，
changelog 寫著：effort 改成從 medium 開始，
你之前存的 effort 等級或 auto-compact 設定會被重設。

習慣開高 effort 的人，用這兩個指令設回來：
/effort
/autocompact

順便一個：2.1.349 把一個 session 同時跑的 subagent 上限從 20 拉到 64（記憶體 4GB 以下是 32）。
平常會一次派很多 subagent 平行跑的，應該會有感😎

---

changelog 原文：https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
