# AI 會議記錄：從逐字稿到決議與待辦

> 建立日期：2026-12-30
> 來源：`2026-12-17-next-topics-design.md` 候選 4；2026-12-30 使用者選定
> 資料：Ahrefs 台灣（2026-12-30）、GSC、`../headquarter.homuchen.com/docs/03-processing-plan.md`

## 一、主題概要

- **核心主張**：逐字稿只是原料。會議記錄要的是「決定了什麼、誰在哪天前做什麼、還有什麼沒決定」，而且每一條都要能回到錄音的那一秒核對。
- **受眾**：要做會議記錄、但不寫程式的人（PM、業務、小公司老闆）；文末給工程師自動化的路線。
- **和 Whisper 文的分工**：`/posts/whisper-chinese-cloudflare-transcription/` 已經講「錄音 → 逐字稿」（Cloudflare Whisper、本機 whisper.cpp、Claude 潤飾、時間碼）。這篇只講下一步「逐字稿 → 會議記錄」，轉錄的部分只用一段話帶過，再連到 Whisper 文。

## 二、關鍵字研究（Ahrefs 台灣）

| 關鍵字 | 月量 | KD | TP |
|---|---:|---:|---:|
| 會議記錄 | 6,100 | 1 | 1,500 |
| **會議記錄 ai** | **2,000** | 1 | 1,100 |
| 會議記錄格式 | 900 | 1 | 250 |
| 會議記錄ai免費 | 600 | 1 | 200 |
| ai 會議記錄 | 500 | 1 | 1,300 |
| 會議記錄神器 | 500 | 2 | 400 |
| 會議記錄範本 | 400 | 1 | 200 |
| 會議記錄ai工具 | 350 | 2 | 300 |
| ai會議記錄／ai會議紀錄／會議紀錄 ai | 350／300／250 | 1–2 | 1,000–1,400 |
| notebooklm 會議記錄 | 350 | 0 | — |
| 逐字稿 ai | 1,500 | 9 | 26,000（parent：語音轉文字，不打） |

- **主要**：會議記錄 AI
- **次要**：AI 會議記錄工具、會議記錄 AI 免費、會議記錄範本／格式
- **長尾**：逐字稿整理成會議記錄、會議記錄 prompt、ChatGPT／Claude 做會議記錄、會議待辦自動整理
- **意圖**：Commercial／Informational → Implementation
- **不打**：逐字稿、語音轉文字（parent topic 是雅婷等產品，TP 2.6 萬但 KD 6–10、意圖是找工具）

### SERP（會議記錄 ai，2026-12-30）

前 10 名：Manus 產品頁（DR 90）、meeting.ai 比較文（DR 49）、Plaud 免費工具實測（DR 77）、Meeting Ink 產品頁（DR 38）、Notion 產品頁、ai.com.tw（DR 29，76 流量）、104 職場力、YouTube 3 支；第一頁還有經理人（寫作原則＋提示詞）、數位時代（「會議紀錄整理師」範本）。

- 幾乎都是**工具清單或產品頁**；有 prompt 的（經理人、數位時代）沒有實測、沒有講 AI 寫錯的地方。
- **缺口**：(1) 真的用 AI 處理過會議的人寫的錯誤類型與核對方法；(2) 每條決議／待辦附時間碼，可以回去聽；(3) 機密會議怎麼辦（本機轉錄）；(4) 實際費用。
- DR 29 的站也排在第一頁，競爭低。

## 三、第一手素材（待使用者確認）

`headquarter.homuchen.com` 的會議流程（文件，2026-10-07 起正式環境運作）：
- 錄音 → ffmpeg 轉 16kHz 單聲道、切段 → Cloudflare Whisper → LLM 潤飾（修錯字、標點、分段，能判斷時標說話者，保留原始稿與時間碼）→ Claude Sonnet 結構化
- `meeting` schema：與會者、議題、決議、待辦（負責人／期限）、未決問題；每個欄位有 citation（錄音時間碼）
- 相對日期（「下週三」）用會議當天換算
- 估算：轉錄每小時約 US$0.2～0.3；每月預算上限 US$20

**2026-12-31 使用者決定**：看 HQ 資料當真實案例；示範用公開錄音；可以提 HQ（不寫系統名稱與網址，只寫「我自己做的系統」）；主體寫給不寫程式的人。

HQ 真實案例（ettung 組織目前只有 1 場會議，內容機密，只用統計與錯誤類型）：34 分 32 秒電話、潤飾後 8,974 字／68 段、很多 [?]；對方姓名 4 種寫法、「兩點半」→「兩點八」；AI 產出 6 重點／3 待辦／2 日期／2 金額，使用者忽略 1 條（duplicate）。

## 三之一、實測（2026-12-31）

- 素材：PDIS 開放政府第 120 案協作會議（2022-04-25，外送員專法），YouTube 0Hs3mJCQp_8，2:33:43；人工逐字稿 archive.tw（CC0）、會議頁 cm.pdis.nat.gov.tw/120/（CC BY 4.0）；勞動部 2022-05-30 書面回應在 join.gov.tw（文章沒用）
- 轉錄：whisper.cpp large-v3-turbo、Apple M5／24GB、提示詞含 11 個姓名，6 分 5 秒，3,317 段、40,731 字；人工 108 段、約 3.3 萬字
- 整理：`claude -p --model claude-sonnet-5-6`，prompt 見文章，各不到 3 分鐘；對照組餵人工逐字稿
- 結果：決議 2/2 兩邊一致；待辦 8 vs 7；人名 17 位中 9 對 6 錯 2 漏（提示詞內 11 位：8/2/1；提示詞外 6 位：1/4/1）；「夾單」→「假單」被照寫但有標待確認；簡體「复议人」1 處；主席沒逐條唸的兩點決議，人工版有標待確認、Whisper 版沒有
- 原始檔：`~/.cache/homuchen-meeting/`（未進 repo；m120.wav 約 295MB，可刪）

## 四、產出規劃（草案）

| 產出 | 類型 | 狀態 | 檔案路徑 | 發布連結 |
|---|---|---|---|---|
| 會議記錄 AI 文章 | 部落格 | 已發布（2026-12-31） | `posts/2026-12-31-ai-meeting-notes.md` | https://homuchen.com/posts/ai-meeting-notes/ |
| Threads 拆文 3–5 則 | Threads | 未開始 | — | — |

### 大綱草案

1. 開頭：逐字稿 ≠ 會議記錄（BLUF：三步驟＋一段 prompt）
2. 會議記錄要有哪 5 欄（與會者、決議、待辦［誰／什麼／期限］、未決問題、下次會議）＝會議記錄格式／範本
3. 步驟一：拿到逐字稿（免費選項一段話，連 Whisper 文）
4. 步驟二：可以直接複製的 prompt（從 HQ 的 meeting schema 簡化，要求每條附時間碼、沒講到的寫「未提及」）
5. 實測：一場錄音跑一次，列出 AI 對的與錯的
6. AI 常寫錯的地方與核對方法（相對日期、負責人張冠李戴、把討論當決議、人名公司名聽錯）
7. 機密會議：本機轉錄（連本地 AI 文）
8. 工程師版：自動化流程（HQ 的架構，一段＋圖）
9. FAQ：免費嗎、ChatGPT／Claude／Gemini 哪個好、NotebookLM 可以嗎（只寫有測過的）

### 交叉引用

- `/posts/whisper-chinese-cloudflare-transcription/`（轉錄）
- `/posts/local-ai-agent-ollama-pi/`（機密資料、本機）
- `/posts/ai-project-management-system/`（待辦進專案管理）
- `/posts/claude-code-ai-assistant-one-day/`（助理）

## 五、SEO review（2026-12-31，seo-eeat-authority＋seo-ai-overviews-advanced）

- 已有：第一手實測與方法、標準答案來源（CC0）、作者自建系統、真實案例、外部來源連結；第一個 H2 先給三步驟答案、問句標題、表格、FAQ
- 補上：AI 原文節錄（決議＋待辦）；「測試限制」（一場、一個模型、人工逐字稿非逐字、專業收音）；「會議記錄 AI 工具怎麼選」（打 會議記錄ai工具／神器 的 fan-out，只寫挑選條件、不評沒測過的產品）；空白會議記錄範本（會議記錄範本／格式）
- 核對時修正：「行程→時程」原寫成 AI 修正正確，對照人工逐字稿實為「情形」，改成「AI 的修正也是用猜的」
- 有意識不補：NotebookLM／ChatGPT／Gemini 實測（沒測）、本地模型整理（沒測）、FAQPage schema（主題模板沒有）
- 封面：`_resources/images/ai-meeting-notes-0.jpg`，已上傳 GCS（200）
- 發布時：從 whisper-chinese-cloudflare-transcription、claude-code-ai-assistant-one-day 補內鏈
