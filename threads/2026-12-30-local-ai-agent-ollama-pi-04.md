---
date: 2026-12-30
type: single
source: repurposed
source_post: /posts/local-ai-agent-ollama-pi/
idea: Ollama 接 agent 的第一個坑：context 預設只有 4096；用 Modelfile 建 64K 版本，共用權重不佔硬碟
topic: AI Agent
tags: [Ollama, 本地 AI, Modelfile]
status: approved
threads_url:
---

用 Ollama 接 agent，我踩到的第一個坑：context 預設只有 4096。

第一次用 pi 接 qwen3:14b，等了 68 秒，什麼都沒產出。
一查才發現 Ollama 載入它時只給 4096 context，agent 的系統提示加上讀一個檔案就快塞滿了。

解法是用 Modelfile 另外建一個版本：

FROM gpt-oss:20b
PARAMETER num_ctx 65536

再跑 ollama create gpt-oss-20b-64k -f Modelfile
新版本跟原本的模型共用權重，不會多佔硬碟。

24GB 的 Mac 要注意：模型大小跟 context 長度在搶同一塊記憶體，gpt-oss:20b 開 64K 載入後就吃掉 12GB。
