---
date: 2026-12-30
type: single
source: repurposed
source_post: /posts/local-ai-agent-ollama-pi/
idea: 同一顆本地模型配 pi 和 Claude Code：prompt 5.3K vs 28.5K tokens、73 秒 vs 524 秒；小模型要配極簡 agent
topic: AI Agent
tags: [pi, Claude Code, 本地 AI, AI Agent]
status: approved
threads_url:
---

同一顆本地模型，換個 agent 外殼，速度差了 7 倍。

我把 gpt-oss:20b 分別接上 Claude Code 和 pi。
pi 是 OpenClaw 底下那個極簡 agent，內建只有 read、write、edit、bash 四個工具，Flask 作者 Armin Ronacher 還寫過專文介紹它。

・第一次呼叫模型的 prompt：Claude Code 約 28.5K tokens，pi 約 5.3K
・同一題平均：Claude Code 524 秒，pi 73 秒
・Claude Code 還卡過迴圈：檔案早就寫對了，它一直重跑停不下來

Claude Code 是為雲端大模型設計的，工具多、系統提示長，大模型消化得了，小模型就被淹沒了。

小模型要配極簡的 agent，把有限的腦容量留給任務。
