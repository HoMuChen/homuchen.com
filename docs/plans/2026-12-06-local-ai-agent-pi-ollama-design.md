# 本地 AI Agent 實測：pi + Ollama vs Claude Code

> 建立日期：2026-12-06
> 資料來源：Google Search Console（sc-domain:homuchen.com，2026-09-04～12-03）＋ Ahrefs Keywords Explorer / SERP Overview（台灣，2026-12-06）＋ 本機實測（`_resources/2026-12-06-local-agent-bench/`）

## 一、主題概要

- **主題**：本地 AI Agent 能完全不靠雲端嗎？用 pi + Ollama 在 MacBook 上跑本地模型，拿自己的內容 repo 實測
- **核心主張**：本地模型已經能做「機械型」的 agent 工作（查詢、跑工具、照規則改檔），但遇到要品味、要遵守一堆規範的「生產型」工作，還是跟雲端模型差很遠。而且 agent 外殼本身會影響結果：小模型配 pi 這種極簡 agent，比配 Claude Code 好。
- **目標受眾**：已經在用 Claude Code / ChatGPT、想知道「能不能省錢／資料不出門」的人；搜尋「本地 AI」「地端 AI」「Ollama 教學」的人
- **定位**：「自架 AI Agent 實戰」系列的延伸。`self-hosted-ai-agent` 近 28 天 534 clicks（全站第 2 名），但搜「本地 AI」的人有一大群是想在自己電腦跑模型，現有文章沒接住

## 二、產出規劃與跨平台發布狀態表

| 產出 | 類型 | 狀態 | 檔案路徑 | 發布連結 |
|------|------|------|----------|----------|
| 本地 AI Agent 實測文 | 部落格 | 研究完成、第一輪實測完成 | — | — |
| pi + 雲端模型對照組 | 實測補件 | 進行中（2026-12-07 已重新登入 pi） | — | — |
| 實測文 Threads（拆 idea） | Threads | 未開始 | — | — |

## 三、關鍵字研究

### GSC：`self-hosted-ai-agent` 的流量其實是三種意圖（90 天）

| 意圖 | 代表查詢（曝光 / 排名） | 現況 |
|------|------------------------|------|
| A. 在自己電腦養 AI 助理 | 本地ai agent 392/3.3、個人ai agent 108/1.4、自架ai 157/1.6、自架ai agent 42/1.3 | 已排 1～3，量小，吃滿了 |
| B. 在自己電腦跑模型 | 架設本地ai 44/5.7、如何建立本地ai 14/7.9、地端ai agent 16/9.5、lm studio 零星 | **沒有專文** |
| C. 怎麼做一個 agent | 如何建立 ai agent 22/13.8、ai agent 範例 53/10.7、如何製作ai agent 18/4.8 | 排 5～14、幾乎沒點擊 |

### Ahrefs 台灣月量

| 群組 | 關鍵字（月量 / KD / TP） |
|------|--------------------------|
| 本地模型 | **ollama 25,000 / 1 / 14,000**、gemma 4 3,800 / 15 / 1,600、lm studio 2,600 / 0 / 600、ollama 教學 600 / 1 / 150、地端ai 450、本地ai 350、gpt-oss 400 |
| 比較型 | lm studio vs ollama 300、ollama vs lm studio 100、ollama lm studio 比較 40、vllm vs ollama 150 |
| OpenClaw × Ollama | ollama openclaw 450、openclaw ollama 300、openclaw ollama 教學 100、ollama launch openclaw 60 |
| pi | pi coding agent 150、pi-mono 100（`pi agent` 3,100 但 SERP 抓不到，可能混了同名的東西，不算） |
| 長尾 | 本地模型 100、本地ai模型 100、本地模型推薦 70、本地llm 70、本地部署ai 70、本地端ai 70、地端ai有哪些 50、本地模型排行 50 |
| 交集（小但精準） | claude code ollama 30、ollama claude code 30、ollama codex 40、claude code 本地模型 10 |
| A 群（我們已吃滿） | 本地ai agent 40、自架ai 40、個人ai agent 10（Ahrefs 低估，GSC 實際約 130 曝光/月） |

### SERP 與競品

- **`ollama`**：官網、維基（DR 97）、abmedia（DR 57）、pongo（DR 37）。打不到，不打。
- **`ollama 教學`**：klab.tw（DR 13）、cg.com.tw（DR 24）、abmedia、Medium、guidestar（**DR 2，月流量約 1,000**）、masonailab（DR 4）、iThome。小站排得上，但繁中已經有 8 篇左右的安裝教學。
- **內容缺口**：現有文章都停在「裝好 Ollama、跟模型聊天」。**沒有人把本地模型接到真的會做事的 agent 上，用真實工作量實測**，也沒有人比較 agent 外殼（pi vs Claude Code）對小模型的影響。
- **事實查核**：pi 是 OpenClaw 底下的引擎，OpenClaw 直接匯入 pi 的 `createAgentSession()`（Armin Ronacher, 2026-01）。pi 只有 read / write / edit / bash 四個內建工具，2026-04 移到 Earendil，npm 套件改名 `@earendil-works/pi-coding-agent`。Ollama 從 v0.14 支援 Anthropic Messages API，v0.15 加了 `ollama launch claude`。

### 關鍵字映射

| 類型 | 關鍵字 |
|------|--------|
| 主要 | 本地ai、地端ai |
| 次要 | ollama 教學、本地模型推薦、lm studio vs ollama |
| 長尾 | claude code ollama、本地 ai agent、本地模型 硬體需求、pi coding agent、openclaw ollama |
| 搜尋意圖 | Informational + Commercial（想知道能不能用、值不值得） |
| 買家階段 | Consideration → Implementation |
| 競爭程度 | 中（安裝教學飽和）；「實測能不能當 agent 用」這個角度：極低 |
| SEO 筆記 | 不寫安裝教學，寫實測；BLUF 先給結論表；附可重現的測試腳本；用 OpenClaw 的關係接住 openclaw × ollama 的搜尋 |

## 四、第一輪實測結果（2026-12-06）

### 環境

- MacBook Pro M5、24GB 記憶體
- Ollama 0.30.6、pi 1.8.0（從 0.80.6 更新）、Claude Code 2.1.337
- 本地模型：qwen3:14b（Q4，9.3GB，32K context）、gpt-oss:20b（13GB，64K context）
- 雲端對照組：Claude Code + Sonnet
- 每次都在複製出來的 repo 跑（不含 .git、.env），Claude Code 關掉所有 MCP

### 三道題（都取自這個 repo 的日常工作）

1. **內容管理（簡單）**：列出 `threads/` 裡 approved 但還沒發布的貼文，寫進 report.md（正確答案 8 則）
2. **工具操作（中等）**：對 `what-is-networking-and-isp` 跑 `seo_lint.py`，修掉「沒有站內連結」的 warn，再跑一次確認
3. **內容生產（困難）**：把回測文改寫成一則 Threads 草稿，照 CLAUDE.md 和 threads-writing 的規範

### 結果

| 組合 | 題 1 | 題 2 | 題 3 | 秒數（題 1 / 2 / 3） |
|------|------|------|------|---------------------|
| pi + qwen3:14b | ✅ 檔案對，但最後回報「共 0 則」 | ⚠️ lint 過，連結硬黏在段尾、兩兩重複 | ❌ 主貼文放連結、用掰掰、沒有回覆段、缺 frontmatter 欄位 | 186 / 620 / 233 |
| pi + gpt-oss:20b | ✅ | ⚠️ lint 過，但**把一張圖片的 Markdown 弄壞了**（`!\[networking\]`） | ❌ 主貼文放連結、沒有回覆段、像條列文章 | 67 / 102 / 116 |
| Claude Code + gpt-oss:20b | ⚠️ 檔案對，但**停不下來**，一直重跑，15 分鐘被逾時砍掉 | ✅ 連結寫成自然句子 | ❌ 沒有 frontmatter，只寫了 2 行 | 900+ / 203 / 320 |
| Claude Code + Sonnet（雲端） | ✅ | ✅ 連結寫成自然句子、放在段落之間 | ✅ 單一 idea、鉤子、數字照原文、連結在回覆，可直接用 | 13 / 13 / 17 |
| pi + 雲端模型 | 待補 | 待補 | 待補 | — |

### 觀察（寫文章的素材）

- **數字沒亂編**：三個本地組合的題 3 都沒有捏造數字（84%、0.585%、188 個假設、373 次都是原文的），問題出在不守規範，不是幻覺。
- **「做對了但回報錯」**：qwen 題 1 的指令把結果直接寫進檔案，bash 沒有輸出，模型就以為什麼都沒找到。用本地模型不能只看它最後怎麼說，要看實際產出。
- **lint 過不代表沒弄壞東西**：gpt-oss 題 2 修好了 warn，卻順手弄壞一張圖片。驗證要看 diff，不能只看工具回報。
- **agent 外殼的重量**：pi 第一次呼叫模型約 5.3K tokens（含 AGENTS.md、CLAUDE.md）；Claude Code 約 28.5K tokens（Sonnet 測得：cache 寫入 16,540 + 讀取 11,950）。同一顆 gpt-oss，配 pi 比配 Claude Code 快、也不會卡在迴圈。
- **context 預設值是坑**：Ollama.app 載入 qwen3:14b 時 context 只有 4096。第一次用 pi 跑小任務 68 秒什麼都沒產出（原因沒有完全查清）。要用 Modelfile 的 `PARAMETER num_ctx` 另建一個 tag 才拉得高。
- **qwen3 的 tool call 寫進 thinking**：前一次小測試，qwen3 第三步把「執行程式」的工具呼叫寫在 thinking 裡，沒有真的送出，agent 就停了。
- **Claude Code 接 Ollama** 會出現 `unrecognized_model` 警告，而且 claude.ai connectors 會被停用（因為設了 `ANTHROPIC_AUTH_TOKEN`）。
- **限制**：每個組合每題只跑 1 次，結果有隨機性，正式寫文前建議每題至少跑 3 次。

## 五、文章規劃

- **暫定標題**：本地 AI Agent 能用嗎？我用 pi + Ollama 在 MacBook 上實測，跟 Claude Code 比一比
- **結構草案**：
  1. BLUF：結論表（上面那張）＋一句話：機械型工作本地可以，生產型工作還是要雲端
  2. 為什麼想試：**隱私跟成本**（使用者 2026-12-07 確認）。資料不出自己的電腦、不用一直付雲端 token 費；也有很多人在搜「本地 AI」
  3. 環境與設定：Ollama + pi 的 `models.json`、num_ctx 的坑（實用段，接 ollama 教學的搜尋）
  4. 為什麼選 pi：OpenClaw 的引擎、四個工具、prompt 很輕（接 openclaw ollama、pi coding agent）
  5. 三道題的實測過程與失敗案例（截圖／diff）
  6. 怎麼分工：哪些工作交給本地模型、哪些留給雲端
  7. 硬體門檻：24GB 能跑到哪裡（順便吸收 07/03 企劃的「跑自架 AI agent 要什麼電腦？」）
- **需要的個人經驗**：~~為什麼想試本地模型~~ → 隱私跟成本（2026-12-07 確認）；還需要：實際用下來的感受、之後會不會真的把某些工作交給本地模型
- **待補**：pi + 雲端對照組；每題重跑到 3 次；考慮加一顆更大的模型（30B 以上可能塞不下 24GB，要實測）

## 六、交叉引用地圖

- **連出**：`/posts/self-hosted-ai-agent/`（系列總論）、`/posts/openclaw-ai-agent/`（pi 是 OpenClaw 的引擎）、`/posts/claude-code-vs-codex/`、`/posts/agent-instruction-claude-md/`（CLAUDE.md 太長會吃掉小模型的 context）、`/posts/mcp-tools-skills/`
- **連入**：從 `self-hosted-ai-agent`（全站第 2 名）的「系列地圖」加連結，把「本地 AI」意圖的流量導過來
- **Threads**：「勝率 84% 是假象」那則 Sonnet 產出可當 C 篇 Threads 的參考；實測文本身可以拆「做對了但回報錯」「lint 過卻弄壞圖片」「同一顆模型換外殼差很多」等 idea
