# MCP server 實作文：新人不用學系統，跟 AI 講話就會用

> 建立日期：2026-12-01
> 資料來源：Ahrefs Keywords Explorer / SERP Overview（台灣，2026-12-01）、GSC（sc-domain:homuchen.com，2026-06-01～11-29）、WebSearch、競品頁面實際閱讀

## 一、主題概要

- **起點（使用者）**：叫一個新人來用系統都有學習成本；有了 MCP，他直接跟 AI 對話、讓 AI 操作系統，門檻低很多，比較容易上手。
- **核心主張**：學習成本沒有消失，是**從新人身上搬到系統裡**。以前把操作教給每一個新人，現在把操作教給 AI 一次（工具說明、手冊、流程、權限、錯誤訊息）。
- **受眾**：有自建或內部系統的工程師、接案者、小團隊老闆。
- **主案例**：pm.homuchen.com；輔助：trading、hq。

## 二、關鍵字數據（Ahrefs 台灣月量）

| 群組 | 關鍵字（月量） | 判斷 |
|------|---------------|------|
| 定義大字 | mcp 12,000（KD 4）、mcp server 2,200（KD 1、TP 200）、mcp 是什麼 1,500（KD 5、TP 100）、mcp server 是什麼 150 | 不打。有 AI Overview，前排多為 Google Cloud、官方、數位時代等高 DR 站；TP 也低 |
| **實作教學** | **mcp server 教學 80、mcp server 架設 80、mcp 教學 100、mcp 伺服器 100**、ai mcp 教學 30、mcp 範例 30、mcp server 範例 20、mcp 開發 20、mcp 應用 20、mcp 實作 10、mcp server 開發 10 | **主打** |
| Claude 接法 | claude mcp 500（KD 0、TP 100）、claude code mcp 300、claude connectors 100、chatgpt mcp 80、claude connector 50、claude mcp 教學 20、chatgpt connector 20 | 次打 |
| 技術細節 | fastmcp 350、mcp inspector 200、mcp oauth 20、remote mcp 20、mcp sdk 20 | 內文帶到，不當主軸 |
| 企業／新人角度 | erp mcp 10、ragic mcp 30、ai agent 案例 20、企業 ai 導入 20；mcp 企業、mcp 案例、mcp 應用案例、對話式介面、erp 導入失敗 都是 0；自然語言操作系統、員工不用系統、erp 教育訓練、claude 自訂連接器、自建 mcp server 查無資料 | **幾乎沒人搜**，是差異化，不是流量來源 |

Ahrefs 對小字估計不準（`claude 股票 skill` 的 GSC 曝光曾高於 Ahrefs 估值），0 或查無資料只代表「量很小」。

### GSC 現況（6 個月，含「mcp」的 120 個查詢）

- 幾乎都進 `/posts/mcp-tools-skills/`：mcp skill 238 曝光／3.9、mcp tools 224／5.4、mcp skills 223／5.4、mcp skill 差別 200／4.0、skill mcp 143／4.7
- 「mcp tool 是什麼」47 曝光、0 點擊、6.8 名：補進舊文即可
- 台股 mcp（10／10.5）＋台股mcp（7／11.7）、finmind mcp（45／9.0）：留給 trading 開放註冊後
- **避免互搶**：新文 title / H2 不用「MCP Skill」「MCP Tools 差別」，互相內鏈

## 三、SERP 與競品

`mcp server 教學`、`claude connector` 沒有 Ahrefs SERP 快照，改用 WebSearch 判斷。

| 關鍵字 | 前排 | 競爭 |
|--------|------|------|
| mcp server | 陽明交大圖書館 DR 74、官方 DR 91、Medium；有 AI Overview。PAA：「如何建立 MCP server?」「MCP server 有哪些？」「MCP 是免費的嗎？」 | 高（定義意圖） |
| claude mcp | 官方 DR 92 ×2、**geo1995 DR 1 排第 4**、vocus、truewatch、**penchan DR 13 排第 10**；有 AI Overview | 中（小站排得上） |
| mcp 是什麼 | Google Cloud DR 100、ibest DR 75、數位時代 DR 77。PAA：「MCP server 可以做什麼？」「MCP 是 API 嗎？」 | 高 |
| mcp server 教學 | iThome 鐵人賽、ExplainThis、laiweb、most.tw、ray-realms：從零寫天氣／筆記／SQLite 玩具範例 | 中 |
| 新人／企業系統 × MCP | 叡揚 Vital（廠商）、data-di、jidou（廠商） | 極低 |

實際讀過的競品：

- [data-di](https://www.data-di.com/blog/ai-lab-mcp)（2026-11）：企業選型與資安，深，但沒有自己做的系統
- [jidou](https://jidou.ai/blog/2026-04-06-what-is-mcp)（2026-04）：科普，案例是假想的
- [most.tw](https://most.tw/posts/blog/mcp-complete-guide-2026/)（2026-08）：Python 15 行 + SQLite 範例，沒有上線系統
- ithome 10353095 回 403，沒讀到內容；叡揚 Vital 只看到搜尋摘要

**缺口**：讀到的競品都沒有從「降低使用者學習成本」切入，也都沒有作者自己上線運作的系統。

## 四、關鍵字映射

| 類型 | 關鍵字 |
|------|--------|
| 主要 | mcp server 教學 |
| 次要 | mcp server 架設、mcp 教學、claude mcp |
| 長尾 | mcp server 範例、如何建立 mcp server、mcp server 可以做什麼、claude connector、chatgpt mcp、mcp oauth |
| 搜尋意圖 | Informational → Implementation |
| 買家階段 | Consideration → Implementation |
| 競爭程度 | 中（教學字）／極低（新人角度） |
| SEO 筆記 | 搜尋流量靠「教學／架設」，角度靠「新人不用學」。前段要先給可跑的最小範例，滿足教學意圖，再講設計；不要整篇變理念文 |

**建議 title**：MCP Server 教學：幫自己的系統做一個，新人不用學，跟 AI 講話就會用
**建議 slug**：`mcp-server-tutorial-for-your-own-system`

## 五、文章大綱（草案）

1. 故事：新人打開系統的第一天（待使用者提供真實經驗）
2. BLUF：MCP server 是什麼、可以做什麼（兩三句，連到 mcp-tools-skills）
3. 同一件事：在介面上做 vs 跟 AI 講（回報進度）
4. 最小可跑範例（TypeScript SDK，一個 tool）
5. **把學習成本搬進系統的 5 個設計**（核心，原創框架）
   1. 工具照「人要做的事」切，不是照 API 切 → `my_work`、`report_work`（一次回報多個任務），取代「開任務 → 改狀態 → 填百分比」
   2. 手冊給 AI 讀 → `pm://playbook`，跟介面的說明頁同一份來源
   3. 常用流程寫成 prompt → `daily_report`：「今天做了什麼（可以很口語）」，對不上的會反問
   4. 權限跟人一樣 → 同一套規則；角色不夠就被拒絕
   5. 先確認再送出、每筆都留紀錄、結果附 `link` 讓人點回介面核對
6. 上線：Streamable HTTP + OAuth，讓新人只要貼網址、登入、按允許（Claude / ChatGPT）
7. 老實說：什麼還是要學（見第六節）
8. FAQ（PAA：如何建立、可以做什麼、免費嗎、是 API 嗎）

## 六、要誠實寫的限制

- **門檻沒有歸零**：新人要有 AI 帳號、要加連接器。[Claude 官方](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp)：各方案都能用，免費版限一個；Team / Enterprise 要由 Owner 先加
- **領域知識還是要學**：不知道什麼叫驗收，AI 也不能替他決定
- **一眼掃過的東西介面比較快**：看板、時程、勾選完成。介面不會消失；PM 文已寫「執行者不用會 AI，在網頁勾選就好」，新文要一致
- **找不到「MCP 讓新人上手變快」的可靠調查**，不要寫成有數據支持。[G2](https://learn.g2.com/mcp-server)（190+ 則評論）反而是一般使用者提到學習曲線 19%、管理員 4%；但它評的是 MCP 基礎設施平台，跟「用 MCP 操作系統」不同，引用時要講清楚
- 工具設計可引用 [Anthropic](https://anthropic.com/engineering/writing-tools-for-agents)：不要只包 API、工具不是越多越好、說明寫得像在跟新同事解釋

## 七、已核對的系統事實（2026-12-01，看程式碼）

- pm：34 個工具（含 4 個刪除）、1 個 resource、4 個 prompts；`packages/mcp/src` 約 3,050 行（含測試）；TypeScript、官方 SDK
- pm 第一個 MCP commit 2026-11-16 14:24，`/mcp` + OAuth 14:29；同日補動態註冊
- hq：25 個工具；trading：13 個（含 `add_to_mylist`）
- 三者都走 Streamable HTTP + OAuth（PKCE）；動態註冊只有 pm、trading，hq 要預先建立用戶端
- 股票 agent 用 script + skill，**沒用 MCP**；trading.homuchen.com 是另一個系統，文中要分清楚

### 7-1 新人引導改版與 AI 實測（2026-12-01 上線，commit 1a4feee；改版前是 7d50da7）

改了什麼（`../pm.homuchen.com`）：
- 新增 `packages/core/src/getting-started.ts`：每個角色「可以直接說的話 → 會得到什麼 → AI 該怎麼做 → 做不到的事」，一份來源給 `whoami` 的回傳、prompt `getting_started`（prompts 變 5 個）、手冊第一節共用
- 連線說明依角色重寫，補上原本沒列的 `report_work`、`split_task` 等工具；測試會擋住「工具加了、說明沒跟上」與超過 2,048 字
- 手冊原本寫 stakeholder「可以看所有資料」，跟程式不符，改正

實測：示範資料（獨立資料庫）、Claude Sonnet 無介面模式、改版前後問同樣的話。**扮演新人的是我們寫好的句子，不是真人；每種只跑一次，引導與連線說明又是一起改的，只能寫成觀察。**

| 情境 | 改版前 | 改版後 |
|---|---|---|
| 執行者「我第一次用，我要做什麼？」 | 3 次工具呼叫；列出全部任務與 6 種用法 | 2 次；只講最該處理的一件，給三句可以說的話 |
| 執行者口語回報（3 句不同的話） | 3 次都**直接寫入**，其中一次寫完才問「50% 合理嗎」 | 3 次都先列對應結果、**等同意才寫入** |
| Stakeholder「我第一次用，我要做什麼？」 | 5 次；4 件事加專案現況全列（含百分比） | 2 次；先處理一件，其他的放後面 |
| 還沒有專案的人 | 3 次；角色表加開專案要填的 4 項 | 2 次；附一段可以直接傳給 PM 的話 |

可以寫進文章的兩個發現：
1. 改版前 AI 已經找得到對的工具（靠工具本身的說明）。差別不在「會不會用」，在「**會不會帶人**」：講多少、先講哪一件、改之前問不問。
2. 實測抓到一個設計漏洞：引導的第一版會讓 AI 叫 stakeholder「照片給了跟我說」，但系統規則是 stakeholder 不能把任務標完成。補上「改成留言告訴 PM」之後再測，AI 就照做。

## 八、優先級

| 優先級 | 產出 | 理由 |
|--------|------|------|
| **最高** | 本篇 | 教學字群可打、新人角度沒人寫、三個上線系統可佐證，也能帶到 ai-custom-system 服務頁 |
| 高 | 本篇 Threads（拆 3–6 個 idea） | 「新人不用學系統」搜尋量低，適合靠 Threads 擴散 |
| 中 | 續篇：MCP OAuth + Claude / ChatGPT 連接器 | mcp oauth 20、remote mcp 20、claude connectors 100；看本篇成效再寫 |
| 低 | 台股 MCP | 等 trading 開放註冊 |

## 九、寫作前需要的個人素材

1. 有沒有真的帶過新人用系統的經驗？卡在哪？（沒有就不寫故事，不編）
2. pm / trading 有沒有人已經用 MCP 在操作？他們第一句話問什麼？
3. 可做的小實測：2 位沒用過 pm 的人，同樣 3 件事（找我的任務、回報完成、回報卡住），一位用介面、一位用 AI，記時間與求助次數。樣本很小，只能寫成觀察，不能寫成結論

## 十、跨平台發布狀態表

| 產出 | 類型 | 狀態 | 檔案路徑 | 發布連結 |
|------|------|------|---------|---------|
| pm 新人引導 | 系統改動 | 已上線（2026-12-01，1a4feee） | `../pm.homuchen.com/packages/core/src/getting-started.ts` | — |
| MCP server 教學 | 部落格 | 已發布（2026-12-03，不寄電子報；從 ai-project-management-system、mcp-tools-skills、claude-code-ai-assistant-one-day 補連結） | `posts/2026-12-03-mcp-server-tutorial-for-your-own-system.md` | https://homuchen.com/posts/mcp-server-tutorial-for-your-own-system/ |
| Threads（拆 idea，4 則單則） | Threads | 已核准（approved，排程發布中：01 前後對照、02 學習成本觀點、03 引導寫錯、04 工具照人切；連結在 01 補充與 04 回覆） | `threads/2026-12-03-mcp-server-tutorial-for-your-own-system-0{1..4}.md` | — |

**交叉引用**：本篇 ↔ mcp-tools-skills、ai-project-management-system、claude-code-ai-assistant-one-day、what-is-ai-agent-skill；導向 `/ai-custom-system/`

## 十一、發布前 review（2026-12-01）

- **E-E-A-T**：有原創框架（學習成本對照表、5 個設計）、原創實測與限制說明、跑過的程式碼與版本、揭露「先確認是指示不是鎖」。**缺**：真人試用的觀察、系統畫面截圖（有意略過，素材到位再補）
- **AI Overviews**：開頭一句話結論、每節先答再解釋、對照表 4 張、FAQ 覆蓋 PAA（如何建立、免費嗎、是 API 嗎、可以做什麼）；title／H2 沒有用「MCP Skill／Tools 差別」，不跟舊文互搶
- **事實修正**：實測寫明引導與連線說明一起改；SDK v2（`@modelcontextprotocol/server`）與 v1 的差別；ChatGPT 的接法改看官方說明
- **發布時要做**：封面圖；從 ai-project-management-system、mcp-tools-skills、claude-code-ai-assistant-one-day 補連結進來；有程式碼，用 `upload_to_ghost.py`（Lexical）
