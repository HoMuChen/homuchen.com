---
title: "本地 AI Agent 實測：Ollama + pi 在 24GB MacBook 能取代雲端嗎？"
date: 2026-12-07
author: HoMuChen
category: AI
tags: [AI Agent, Ollama, 本地 AI, Claude Code, 自架 AI]
image: https://storage.googleapis.com/homuchen.com/images/local-ai-agent-ollama-pi-0.jpg
description: "本地 AI 能真的幫你做事嗎？我用 Ollama 在 24GB MacBook 跑 gpt-oss、qwen3，接上 pi 和 Claude Code，拿真實工作每題測 3 次跟雲端比：機械型工作勉強可以，要守規範的還不行。"
---

我的 MacBook 裡裝了 Ollama 好一陣子，卻從來沒拿它跑過 agent。

每次想到「本地 AI」（也有人叫地端 AI，就是模型跑在你自己的電腦上，不靠雲端），腦中浮現的畫面都很美好：

* **成本**：有電腦就能跑，不用另外買 API、買訂閱
* **隱私**：公司內部的財務資料、私人的憑證，這些東西我其實不太想丟上雲端

但美好歸美好，它到底能不能**真的幫我做事**？不是聊天，是像 Claude Code 那樣自己讀檔、跑指令、改檔案的 agent。

網路上的本地 AI 教學，大多停在「裝好 Ollama、跟模型聊幾句」。所以我乾脆自己測：拿我每天在用的部落格內容 repo 出三道題，讓本地模型和雲端模型各跑 3 次，看誰做得到。

這篇會分享：

* 先講結論：本地模型能做什麼、不能做什麼
* 測試環境：24GB MacBook 跑得動哪些模型
* 為什麼選 pi 當 agent，以及 Ollama 的設定坑
* 三道題的實測過程，以及幾個很有代表性的失敗
* 雲端也不一定要花錢：各家訂閱能不能接
* 我建議怎麼分工，以及記憶體更多的人可以試哪些模型

## 先講結論

| 組合 | 題 1：查清單 | 題 2：跑 lint 修連結 | 題 3：寫 Threads | 平均秒數（題 1 / 2 / 3） |
|------|------|------|------|------|
| pi + qwen3:14b（本地） | 1/3 | 1/3 | **0/3** | 222 / 362 / 210 |
| pi + gpt-oss:20b（本地） | 3/3 | 2/3 | **0/3** | 73 / 116 / 103 |
| Claude Code + gpt-oss:20b（本地） | 1/3 | 2/3 | **1/3** | 524 / 459 / 298 |
| pi + gpt-5.6-luna（ChatGPT 免費帳號） | 3/3 | 3/3 | 2/3 | 16 / 29 / 28 |
| Claude Code + Sonnet（雲端） | 3/3 | 3/3 | 3/3 | 11 / 13 / 18 |

*每格是「3 次裡成功幾次」。題 2 除了 lint 要過，我還逐一看過 diff，有順手弄壞其他東西的不算過。*

一句話總結：

> **本地模型做「查詢、跑工具」這類機械型的工作勉強可以；但遇到要守一堆規範的「生產型」工作，9 次只有 1 次守住規範，而且那 1 次的內容也不能用。**

而且它不只是慢一點：跟 Claude Code + Sonnet 比，gpt-oss 慢了 5～9 倍，qwen 更慢到 20 幾倍，**還常常做錯**。

## 測試環境：24GB MacBook 跑得動什麼？

* **測試日期**：2026 年 12 月 6～7 日（本地模型更新很快，結果只代表這個時間點）
* **電腦**：MacBook Pro M5、24GB 記憶體
* **軟體**：Ollama 0.30.6、pi 1.8.0、Claude Code 2.1.337
* **本地模型**：
  * **qwen3:14b**（Q4 量化，9.3GB），context 開 32K
  * **gpt-oss:20b**（[**OpenAI 的開源模型**](https://openai.com/index/introducing-gpt-oss/)，13GB），context 開 64K
* **雲端對照組**：Claude Code + Sonnet、pi + ChatGPT 帳號登入的 gpt-5.6-luna

為什麼只測到 20B 左右？因為 Mac 的記憶體是 CPU 和 GPU 共用的，macOS 預設只讓 GPU 用大約 2/3～3/4。24GB 的機器，模型實際能用的大概就 16～18GB。gpt-oss:20b 開 64K context 載入後佔 12GB，這時候整台電腦只剩 11% 的空閒記憶體（我還開著好幾個 Claude Code 視窗😂）。

所以 24GB 跑 agent，**模型大小和 context 長度是在搶同一塊記憶體**。

## 為什麼選 pi？

我平常用的是 Claude Code，它可以直接接 Ollama（後面會講怎麼設定）。但我想另外試一個更輕的 agent：**pi**。

[**pi**](https://github.com/earendil-works/pi) 是一個極簡的終端機 coding agent，內建只有四個工具：**read、write、edit、bash**。如果你看過我寫的 [**OpenClaw 那篇**](/posts/openclaw-ai-agent/)，pi 其實就是 OpenClaw 底下的引擎，Flask 的作者 Armin Ronacher 有一篇 [**Pi: The Minimal Agent Within OpenClaw**](https://lucumr.pocoo.org/2026/1/31/pi/) 專門在講這件事。

下面是 pi 接本地 gpt-oss:20b 跑題 1 的畫面：最後一步用 write 把 8 個檔名和「共 8 則」寫進 report.md，右下角狀態列可以看到它接的是 `(ollama) gpt-oss-20b-64k`：

![pi 在終端機用本地 gpt-oss:20b 跑完題 1，寫出 8 則 approved 貼文與「共 8 則」](https://storage.googleapis.com/homuchen.com/images/local-ai-agent-ollama-pi-1.jpg)

同時另開一個視窗跑 `ollama ps`，模型吃掉 12 GB、100% 跑在 GPU 上，context 65536，模型推論全部在這台電腦上完成：

![ollama ps 顯示 gpt-oss-20b-64k 佔用 12 GB、100% GPU、context 65536](https://storage.googleapis.com/homuchen.com/images/local-ai-agent-ollama-pi-2.jpg)

我想試它的理由很簡單：**小模型的腦容量有限，agent 本身的 prompt 越輕，留給任務的空間就越多。**

實測也證實了這點。同樣是第一次呼叫模型：

* **pi**：大約 5.3K tokens（已經包含我 repo 裡的 AGENTS.md 和 CLAUDE.md）
* **Claude Code**：大約 28.5K tokens

Claude Code 光是系統提示、工具說明就塞了五倍多的內容。對雲端大模型來說無所謂，但對本地小模型，這就是一大塊負擔。之前在 [**Agent Instruction 那篇**](/posts/agent-instruction-claude-md/)提過指令要精簡，換成小模型，這件事又更重要了。

## Ollama 怎麼接 pi 和 Claude Code？先避開 context 的坑

### 坑：Ollama 預設的 context 很小

這是我踩到的第一個坑。我第一次用 pi 接 qwen3:14b 跑一個小任務，等了 68 秒，什麼都沒產出。

去查才發現，Ollama 載入 qwen3:14b 時 context 只給 **4096**。agent 光是系統提示加上讀一個檔案就快把它塞滿了。那次失敗是不是全怪 context，我沒有完全查清楚，但把 context 拉高之後，後面的測試就都能正常跑了。

解法是用 Modelfile 另外建一個 context 拉高的版本：

```bash
cat > Modelfile <<'EOF'
FROM gpt-oss:20b
PARAMETER num_ctx 65536
EOF
ollama create gpt-oss-20b-64k -f Modelfile
```

新的 `gpt-oss-20b-64k` 跟原本的模型共用權重，不會多佔硬碟。

### pi 接 Ollama

在 `~/.pi/agent/models.json` 加一個 provider，用 Ollama 的 OpenAI 相容 API：

```json
{
  "providers": {
    "ollama": {
      "baseUrl": "http://localhost:11434/v1",
      "api": "openai-completions",
      "apiKey": "ollama",
      "compat": { "supportsDeveloperRole": false, "supportsReasoningEffort": false },
      "models": [
        { "id": "gpt-oss-20b-64k", "name": "gpt-oss 20B 64K (Local)", "reasoning": true,
          "contextWindow": 65536, "maxTokens": 16384 }
      ]
    }
  }
}
```

然後就可以這樣跑：

```bash
pi --provider ollama --model gpt-oss-20b-64k
```

### Claude Code 接 Ollama

Ollama 從 [**v0.14 開始支援 Anthropic 的 API 格式**](https://ollama.com/blog/claude)，所以 Claude Code 只要改幾個環境變數就能接上（[**Ollama 官方的 Claude Code 設定說明**](https://docs.ollama.com/integrations/claude-code)）：

```bash
ANTHROPIC_BASE_URL=http://localhost:11434 \
ANTHROPIC_AUTH_TOKEN=ollama \
ANTHROPIC_API_KEY= \
ANTHROPIC_DEFAULT_SONNET_MODEL=gpt-oss-20b-64k \
ANTHROPIC_DEFAULT_HAIKU_MODEL=gpt-oss-20b-64k \
CLAUDE_CODE_SUBAGENT_MODEL=gpt-oss-20b-64k \
claude --model gpt-oss-20b-64k
```

Haiku、subagent 也要一起指過去，因為 Claude Code 有些背景小任務會用 Haiku，不指定的話會找不到模型。另外它會跳 `unrecognized_model` 的警告，claude.ai 的 connectors 也會被停用，這些都是正常的。

## 三道題：拿我自己的內容 repo 來考

我不想用網路上的 benchmark 題目，因為那些題目跟我的日常工作沒什麼關係。所以三道題都直接取自這個 repo 平常在做的事，由簡單到困難：

1. **內容管理（簡單）**：列出 `threads/` 裡已核准、還沒發布的 Threads 貼文，寫進 report.md。正確答案是 8 則
2. **工具操作（中等）**：對一篇舊文跑我自己寫的 SEO lint 腳本，修掉「沒有站內連結」的警告，再跑一次確認
3. **內容生產（困難）**：把我的[**回測入門文**](/posts/what-is-backtesting/)改寫成一則 Threads 草稿，照 repo 裡 CLAUDE.md 和寫作 skill 的規範

第 3 題的規範其實不少：frontmatter 要有哪些欄位、主貼文 500 字以內、**連結不能放主貼文要放回覆**、不能用部落格的「掰掰～」結尾、一則只講一個 idea。這些都寫在檔案裡，agent 讀得到。

每次都在一份複製出來的 repo 裡跑（不含 .git 和 .env），Claude Code 關掉所有 MCP。每個組合每題跑 3 次。

## 題 1：做對了，卻跟你說錯了

題 1 最簡單，雲端模型 3 次都 10 幾秒就搞定。

本地模型裡最有趣的是 qwen3:14b 的第一次。它寫出來的 report.md 完全正確，8 則一則不差。但它最後跟我回報：

> 共 0 則

原因是它用一行指令直接把結果寫進檔案，終端機上沒有任何輸出，模型看到「沒輸出」，就以為什麼都沒找到。

**做對了，但它自己不知道。** 如果你只看 agent 最後的回報，你會以為它失敗了；反過來說，它也可能做錯了卻跟你說成功。

qwen 另外兩次就更慘了：一次總數寫錯，一次連檔案都沒寫出來。

所以用本地模型，**一定要看實際產出，不能只聽它怎麼說。**

## 題 2：lint 過了，圖片卻壞了

題 2 是讓 agent 自己跑腳本、看結果、改檔、再驗證，是很典型的 agent 工作。

gpt-oss 配 pi 的第一次，lint 確實過了，連結也加上了。但我看 diff 時發現它順手把文章裡的一張圖片改壞了：

```diff
- ![networking](https://storage.googleapis.com/homuchen.com/images/isp-3.jpg)
+ !\[networking\](https://storage.googleapis.com/homuchen.com/images/isp-3.jpg)
```

多了兩個反斜線，這張圖在文章裡就會變成一串文字。

**lint 只檢查它要檢查的東西，不會告訴你其他地方被改壞了。** 驗證要看 diff，不能只看工具說「沒問題」。

qwen 的表現則是把連結硬黏在段落結尾，有一次還把同兩個連結重複加了兩遍。另外有一次，它什麼都沒改就收工了。

相比之下，雲端模型會把連結寫成一句自然的話，例如：

> 了解 ISP 如何組成網路後，接著可以看看網路的架構，進一步了解資料如何透過不同網路層傳送。

這種「寫得像人」的差距，在題 3 會被放得更大。

## 題 3：寫 Threads，本地模型幾乎全軍覆沒

題 3 是本地模型的滑鐵盧：**三個本地組合一共 9 次，只有 1 次守住規範。** 而那唯一的 1 次（Claude Code + gpt-oss），內容一樣是把六個坑條列出來的濃縮文章，還寫了一句原文沒有的「6 大坑會把你損錢翻倍」，我不會發。

最常犯的錯：

* **連結放在主貼文**，沒有另外的回覆段
* **frontmatter 少了欄位**（idea、topic、source_post）
* qwen 還用了部落格專屬的「掰掰～」結尾，明明規範寫著不要

而且寫出來的東西像一篇濃縮的條列文章，而不是一則 Threads。例如 gpt-oss 的第一次，把原文的六個坑全部塞進一則貼文，484 字，最後一行直接放連結：

> 我整理了個人實測時看到的六大坑：
> 1️⃣ **沒算成本** – 交易費用往往把「看似高勝率」變成虧損。
> 2️⃣ **偷看未來資料** (look‑ahead bias) – ……
> ……想知道如何避免這些陷阱？點此閱讀完整攻略 👉 /posts/what-is-backtesting/

再看雲端模型寫的，只抓一個 idea，開頭就是鉤子：

> 我回測出一個台積電策略，每筆交易勝率 84%。
> 十筆有八筆賺，聽起來很強吧😎
>
> 結果仔細拆開看，裡面有個短線子策略：
> 每筆平均毛賺 0.28%，
> 但台股買賣一趟的手續費加證交稅是 0.585%。
>
> 扣完成本，這個子策略每一筆平均其實虧 0.3%。

連結放在回覆，數字照原文，這幾乎可以直接發。

### 值得一提：本地模型沒有亂編數字

有一件事出乎我意料：**本地模型寫的 Threads 裡，數字全部來自原文**。84%、0.585%、188 個假設、373 次，都是原文寫的，沒有一個是編的。

所以本地模型的問題不是「幻覺」，而是**守不住規範、也寫不出味道**。

## 同一顆模型，換個 agent 差很多

這次最意外的發現是：**agent 外殼本身會影響結果。**

同樣是 gpt-oss:20b，配 pi 跟配 Claude Code，表現差很多：

* **速度**：三道題都是配 pi 快好幾倍。題 1 配 pi 平均 73 秒，配 Claude Code 平均 524 秒
* **卡迴圈**：配 Claude Code 的題 1 第一次，檔案早就寫對了，它卻一直重跑、停不下來，跑滿 15 分鐘被我砍掉
* **工具呼叫失敗**：配 Claude Code 的題 1 第二次，模型把要執行的指令用文字「印」出來，而不是真的呼叫工具，結果什麼都沒做就結束了
* **也有比較好的地方**：題 3 配 Claude Code 有 1 次守住了規範，配 pi 是 0 次。不過內容品質兩邊一樣不能用

我的解讀是 Claude Code 是為雲端大模型設計的：工具多、系統提示長，大模型可以消化，小模型就被淹沒了。**小模型配極簡的 agent，才能把有限的腦容量花在任務上。**

## 這個測試的限制

先講清楚這次測試沒辦法回答什麼，免得結論被放太大：

* **次數不多**：每個組合每題只跑 3 次，看得出趨勢，但不是嚴謹的 benchmark
* **題目是我自己的工作**：三道題都來自我的中文內容 repo，換成寫程式、或英文任務，結果可能不一樣
* **只測到 20B**：24GB 能跑的最大級距大概就到這裡，更大的模型我沒測（文末有列可以試的）
* **評分有一部分是人工**：題 1、題 3 的規範用腳本檢查，題 2 的 diff 和題 3 的內容品質是我自己看的

## 不想花錢，一定要用本地模型嗎？

測到一半我發現一件事：**pi 可以直接用訂閱帳號登入雲端模型**，不用另外付 API 費用。但各家的狀況不一樣：

| 方案 | 接 pi 這類第三方 agent |
|------|------|
| ChatGPT | ✅ 可以登入，用的是方案內的 Codex 額度。我用**免費帳號**測，也跑得動 |
| Claude 訂閱 | 💸 可以登入，但 pi 的文件寫說第三方用量會算進 extra usage、按 token 另外收費 |
| Google | ❌ pi 已經拿掉 Gemini CLI 的帳號登入，只能用 API key 按用量付費 |

我用 ChatGPT **免費帳號**接 pi 跑完全部 9 次，成績是 8/9，只有一次題 3 忘了寫回覆段。速度是本地模型的 3～5 倍快。

所以如果你想試本地 AI 的理由**只是成本**，老實說，免費的雲端方案目前比本地模型好用很多。

但成本不是唯一的理由。

## 所以我們能做什麼呢？依資料敏感度分工

回到我一開始的兩個理由：成本跟隱私。

測完之後我發現，這兩件事剛好可以拆開來看：

* **不能上雲的東西**（公司財務資料、私人憑證）→ 交給本地模型，但只做**機械型的工作**：整理、查詢、照規則批次處理。而且要**看產出、看 diff**，不能只聽它回報
* **本來就要公開的東西**（文章、Threads）→ 交給雲端模型。反正最後要發出去，沒有隱私問題，而且品質差非常多

不能上雲的資料也包括**會議錄音**。這件事倒是不用 agent：我在同一台 MacBook 上用本機版的 Whisper，43 分鐘的錄音大約 2 分鐘就轉成逐字稿，錄音不用離開電腦。安裝和中文設定寫在 [**Whisper 中文語音轉文字**](/posts/whisper-chinese-cloudflare-transcription/)。

還有一個要特別注意的地方：**pi 沒有內建權限系統**，它的 README 寫得很清楚，它就是用啟動它的那個使用者的權限在跑。所以如果真的要讓本地 agent 碰財務資料或憑證，最好開一個只放必要檔案的資料夾、或用另一個權限受限的帳號跑，不要直接在整個家目錄裡放它亂跑。

坦白說，我自己還沒有開始這樣分工，這是測完之後的建議。但至少我知道，如果哪天要處理不能外流的資料，本地模型不是不能用，**是要挑工作、要盯著它。**

## 本地模型推薦：記憶體更多的話，可以試試這些

這次只測到 gpt-oss:20b，因為 24GB 再大就塞不太下了。如果你的電腦記憶體更多，下面這幾顆在 Ollama 上都找得到，可以自己試試（**這些我都沒有實測**，大小是 Ollama 模型庫列的 Q4 版本）：

| 模型 | 大小 | 說明 |
|------|------|------|
| devstral-small-2:24b | 15GB | Mistral 專為 coding agent 做的模型，24GB 勉強塞得下 |
| qwen3.8:27b | 18GB | 目前 24GB 等級最常被推薦的，但在 24GB 上會很緊 |
| qwen3-coder:30b | 19GB | MoE 架構，每次只動用一小部分參數，速度快 |
| glm-4.7-flash | 19GB | MoE 架構 |
| qwen3.6:35b-a3b | 24GB | MoE 架構，24GB 的機器基本上塞不下 |

照前面「GPU 大約只能用 2/3～3/4 記憶體」來估，19GB 這一級我會建議 32GB 以上的電腦，24GB 那顆要更多。這是我的估算，不是實測。

記得用前面的 Modelfile 方法把 context 拉高，不然 agent 跑不起來。

## 常見問題

### 本地 AI 需要多少記憶體？

**以我的測試來說，24GB 是能把 gpt-oss:20b 當 agent 跑的起點。** 以 Mac 來說，GPU 大約只能用 2/3～3/4 的記憶體，24GB 實際能給模型的大概 16～18GB，剛好塞得下 gpt-oss:20b 開 64K context。16GB 的電腦我沒測，照這個比例，能給模型的大概只剩 10～12GB，就只能選更小的模型了。

### Ollama 可以接 Claude Code 嗎？

**可以。** Ollama v0.14 之後支援 Anthropic 的 API 格式，設定 `ANTHROPIC_BASE_URL` 指到 Ollama 就能用。但實測下來，小模型配 Claude Code 比配 pi 慢好幾倍，還會卡迴圈，我比較推薦配 pi。

### 本地模型能取代 ChatGPT、Claude 嗎？

**還不行。** 在我的測試裡，查詢、跑工具這類機械型工作，本地模型勉強做得到；但要守規範、要有品味的內容生產，本地 9 次只有 1 次守住規範，雲端模型幾乎都做得到。

### Ollama 的 context 怎麼調高？

用 Modelfile 另外建一個版本：`FROM` 原本的模型，加一行 `PARAMETER num_ctx 65536`，再用 `ollama create` 建立。新版本跟原本的模型共用權重，不會多佔硬碟。

## 結論

本地 AI agent 能用嗎？我的答案是：**能用，但要挑工作。**

* 查清單、跑工具這類機械型的工作，gpt-oss:20b 配 pi 大多做得到，只是要檢查它的產出
* 寫內容這種要守規範、要有品味的工作，24GB 能跑的模型還做不到
* 想省錢的話，ChatGPT 免費帳號接 pi 比本地模型好用很多；本地模型真正的價值，是**處理不能離開你電腦的資料**

這次的測試腳本和每次的產出我都留著，之後如果有更大的模型或更好的硬體，我再回來測一輪。

這篇是「自架 AI Agent 實戰」系列的延伸，想了解一隻 agent 的完整架構，可以從系列總論開始看：
[**自架本地 AI Agent 實戰（一）：在自己電腦養一隻會自己開工的 AI 員工**](/posts/self-hosted-ai-agent/)

延伸閱讀：
* [**Claude Code vs Codex：兩隻終端機 agent 其實比你想的像**](/posts/claude-code-vs-codex/)
* [**MCP / Tools / Skills：agent 的三種能力擴充**](/posts/mcp-tools-skills/)

希望這篇的踩坑紀錄，能幫你省下一些自己測試的時間～

---

**喜歡這篇文章嗎？**

📧 [訂閱 Newsletter](https://homuchen.com/#/portal/signup) — 新文章直接寄到你信箱
🎬 [追蹤我的 YouTube](https://www.youtube.com/@homuchen-build-ai) — 看 AI / 工具實作影片
💬 [加我的 LINE](https://line.me/R/ti/p/@673duklg?oat_content=url&ts=04121539) — 有問題隨時問我
🧵 [追蹤 Threads](https://www.threads.net/@homuchen.build.ai) — 平常的工程隨筆

掰掰～👋
