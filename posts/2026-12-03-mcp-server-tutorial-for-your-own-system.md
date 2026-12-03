---
title: "MCP Server 教學：幫自己的系統做一個，新人跟 AI 講話就會用"
date: 2026-12-03
author: HoMuChen
category: AI
tags: [MCP, AI Agent, Claude Code]
image: https://storage.googleapis.com/homuchen.com/images/mcp-server-tutorial-for-your-own-system-0.jpg
description: "MCP Server 教學：約 90 行 TypeScript，幫自己的系統做一個，接上 Claude 就能用講的操作。附 5 個讓新人不用學就能上手的設計，以及我拿自己上線的系統實測：改版前後，AI 帶新人差在哪。"
---

不知道大家有沒有這樣的經驗？公司或團隊有一套系統，來了一個新人，你要先教他：從哪裡登入、任務在哪一頁、狀態有哪幾種、哪一顆按鈕千萬不要按😂

教完一個，下一個來再教一次。

每一套系統都有**學習成本**。介面做得再好，新人還是得先知道「我要做的事，在這個系統裡叫什麼、要按哪裡」。

但如果他可以直接說：「首頁做好了，登入頁今天開始做，金流那個卡住，在等客戶給金鑰」，然後系統就更新好了呢？

這就是我幫自己的系統做 **MCP server** 之後，最有感的一件事：**新人不用先學會系統，他只要會講話，讓 AI 去用系統就好。**

> **一句話：學習成本沒有消失，是從新人身上搬到系統裡。以前要教會每一個新人，現在把 AI 教會一次。**

今天就來分享怎麼做：

* MCP server 是什麼、可以做什麼
* 約 90 行程式，做一個接得上 Claude 的 MCP server
* **5 個設計**，把學習成本搬進系統裡
* 架設上線：讓新人貼一個網址就能用
* 我拿自己的系統實測，改版前後 AI 帶新人差在哪
* 老實說，還有什麼是省不掉的

## MCP server 是什麼？可以做什麼？

**[MCP](https://modelcontextprotocol.io/)（Model Context Protocol）是讓 AI 連接外部系統的開放標準，MCP server（MCP 伺服器）就是你的系統開給 AI 用的那扇門。** 門後面放著一個個「工具」，例如「列出我的任務」「回報做完了」，AI 聽懂使用者在說什麼，再決定要用哪一個。

所以 MCP server 可以做的事，就是你的系統本來就會做的事：查資料、建資料、改資料。差別在於**操作它的人從「看著畫面的使用者」變成「聽使用者講話的 AI」**。

工具、MCP、skill 這幾個東西的關係，我在 [**MCP / Tools / Skills：AI Agent 的三種能力擴充**](/posts/mcp-tools-skills/) 寫得比較細，這篇就不重複了，直接動手～

同一件事，兩種做法差在哪：

| | 在介面上做 | 跟 AI 講 |
|---|---|---|
| 找到任務 | 登入 → 找專案 → 找到自己的任務 | 「首頁那個」 |
| 回報做完 | 打開任務 → 改狀態 | 「做好了」 |
| 只做完一部分 | 拆子任務 → 一個一個填 → 勾掉做完的 | 「時段選擇做好了，送出驗證還沒」 |
| 卡住了 | 找到標記的地方 → 填原因 | 「卡住了，在等客戶給金鑰」 |
| 新人要先學 | 頁面、欄位、狀態的意思 | 怎麼把事情講清楚 |

## MCP server 教學：約 90 行做一個

網路上的 MCP 教學，很多是查天氣、做筆記。這邊我們換一個：做一個**團隊待辦系統**的 MCP server，最後讓 AI 帶著新人用。

我用的是官方的 [**TypeScript SDK**](https://github.com/modelcontextprotocol/typescript-sdk)。要注意的是，它在 2026 年 7 月底出了 v2，套件名稱換成 `@modelcontextprotocol/server`；很多舊教學寫的 `@modelcontextprotocol/sdk` 是 v1。新專案直接用 v2 就好（我自己的系統是 11 月從舊專案搬骨架過來的，還在 v1）。

下面的程式，我在 2026-12-01 用 server 2.4.0、zod 4.6、Node.js 24 從零裝過一次，確認跑得起來。

### 步驟一：裝套件

需要 Node.js 20 以上：

```sh
mkdir team-todo && cd team-todo
npm init -y
npm pkg set type=module
npm install @modelcontextprotocol/server @modelcontextprotocol/node zod tsx
mkdir src
```

### 步驟二：寫工具

`src/server.ts`，只有兩個工具：`my_work`（我的工作）和 `report_work`（回報工作）。

```ts
import { McpServer } from "@modelcontextprotocol/server";
import * as z from "zod";

// 先用記憶體裡的假資料；接自己的系統時，換成呼叫你原本的程式
const tasks = [
  { id: "T-1", title: "首頁切版", due: "2026-12-05", status: "進行中" },
  { id: "T-2", title: "登入頁", due: "2026-12-08", status: "還沒開始" },
  { id: "T-3", title: "串接金流", due: "2026-12-12", status: "還沒開始" },
];

const reply = (data: unknown) => ({
  content: [{ type: "text" as const, text: JSON.stringify(data) }],
});

export function createServer() {
  const server = new McpServer(
    { name: "team-todo", version: "1.0.0" },
    {
      instructions:
        "這是團隊的待辦系統。使用者說得很口語也沒關係，任務編號由你去找；" +
        "對不上、或像的不只一個就問，不要猜。要修改之前，先列出會改什麼，他同意再送。",
    },
  );

  server.registerTool(
    "my_work",
    {
      title: "我的工作",
      description: "列出使用者負責的任務。問「我今天要做什麼」、或第一次使用時，先用它。",
      inputSchema: z.object({}),
      annotations: { readOnlyHint: true },
    },
    async () =>
      reply({
        tasks,
        gettingStarted: {
          tips: "用白話，一次帶一件事；不要念工具名稱，也不要列出全部功能。",
          say: ["我今天要做什麼？", "首頁切版做完了", "我卡住了，在等客戶給圖"],
        },
      }),
  );

  server.registerTool(
    "report_work",
    {
      title: "回報工作",
      description: "回報任務做完、開始做、或卡住，可以一次回報很多個。送出前先給使用者確認。",
      inputSchema: z.object({
        done: z.array(z.string()).default([]).describe("做完的任務編號"),
        started: z.array(z.string()).default([]).describe("開始做的任務編號"),
        blocked: z
          .array(z.object({ id: z.string(), reason: z.string().describe("卡在哪、需要誰") }))
          .default([]),
      }),
    },
    async ({ done, started, blocked }) => {
      const changes = [
        ...done.map((id) => ({ id, status: "完成" })),
        ...started.map((id) => ({ id, status: "進行中" })),
        ...blocked.map((b) => ({ id: b.id, status: `卡住：${b.reason}` })),
      ];
      return reply(
        changes.map(({ id, status }) => {
          const task = tasks.find((t) => t.id === id);
          if (!task) return { id, ok: false, error: `沒有 ${id}，先用 my_work 看有哪些任務` };
          task.status = status;
          return { ok: true, ...task };
        }),
      );
    },
  );

  return server;
}
```

重點在三個地方：

* **`instructions`**：連線時給 AI 看的說明，告訴它這是什麼系統、該怎麼對待使用者
* **`description`**：每個工具什麼時候用，AI 靠它決定要用哪一個
* **`inputSchema`**：參數長什麼樣子，不合的 SDK 會自動擋下來

### 步驟三：用 claude mcp add 接上 Claude Code

`src/stdio.ts`，讓 AI 在本機直接啟動它：

```ts
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { createServer } from "./server.ts";

void serveStdio(createServer);
```

然後在 `team-todo` 資料夾裡執行：

```sh
claude mcp add --transport stdio todo -- npx tsx src/stdio.ts
claude mcp list
```

看到 `todo: npx tsx src/stdio.ts - ✔ Connected`，大功告成～～🎉🎉🎉

### 步驟四：跟它講話

打開 `claude`，假裝自己是新人。下面是實際跑出來的對話（模型是 Claude Sonnet；AI 原本用表格列出變更，這邊改成文字）：

> **我**：我第一次用，我要做什麼？
>
> **AI**（用了 `my_work`）：你目前手上最近到期的是**首頁切版**，12/5 截止（還有 4 天），狀態是進行中，建議今天先做這個。做完或卡住時，直接用平常講話的方式跟我說就好，例如「首頁切版做完了」。我會先跟你確認要改什麼，你同意後才送出。
>
> **我**：首頁做好了，登入頁今天開始做，金流那個卡住，在等客戶給金鑰
>
> **AI**：我會送出這些更新：首頁切版（T-1）→ 做完；登入頁（T-2）→ 開始做；串接金流（T-3）→ 卡住，原因「在等客戶給金鑰」。這樣對嗎？你回「好」我就送出。
>
> **我**：對，送出
>
> **AI**（用了 `report_work`）：送出成功，三項都更新了。

我沒有說任何一個任務編號，也沒有講「狀態」這兩個字。AI 自己對應到 T-1、T-2、T-3，而且**先問過才改**。

酷吧😎 接下來要講的，就是怎麼讓你自己的系統也做到這樣。

## 5 個設計，把學習成本搬進系統裡

我自己有幾個系統都做了 MCP server，下面用[**專案管理系統**](/posts/ai-project-management-system/)當例子。它有 PM、執行者、客戶三種角色，MCP 這邊有 34 個工具。

能讓新人上手的，不是「有 MCP」這件事，而是下面這 5 個設計。

| 以前要教新人的 | 現在放在系統的哪裡 |
|---|---|
| 這件事要按哪幾個按鈕 | 設計一：工具照人要做的事切 |
| 這個欄位是什麼意思、規則是什麼 | 設計二：手冊給 AI 讀 |
| 第一天該做什麼 | 設計三：引導放在工具的回傳裡 |
| 哪些東西你不能動 | 設計四：權限跟人一樣 |
| 按錯了怎麼辦 | 設計五：先確認、留紀錄、附連結 |

### 設計一：工具照「人要做的事」切，不是照 API 切

最直覺的做法，是把現有的 API 一支一支包成工具：`get_tasks`、`update_task`、`create_comment`……

但新人不會說「我要 update task」，他會說「這三個做完了，那個卡住」。如果照 API 切，AI 要呼叫好幾次，中間每一步都可能出錯。

所以我的系統給執行者的是 `my_work`（我該做什麼）跟 `report_work`（**一次回報很多個任務**：做完的、開始做的、卡住的）。只做完一部分？有 `split_task`，把任務拆成子任務、先勾掉做完的，不用估百分比。

Anthropic 在 [**Writing effective tools for agents**](https://www.anthropic.com/research/writing-tools-for-agents) 裡也提到，常見的錯誤就是工具只是把既有的功能或 API 包一層，而且工具不是越多越好。裡面有一個說法我很喜歡：寫工具說明的時候，**想想你會怎麼跟一個新同事解釋它**。

### 設計二：手冊給 AI 讀

什麼叫「驗收中」？進度怎麼算？任務要拆到多細？這些以前寫在教育訓練的投影片裡，新人看過就忘😂

我把它寫成一份手冊，用 MCP 的 **resource** 開給 AI 讀（`pm://playbook`）。**介面上的說明頁跟 AI 讀的是同一份**，改一個地方，兩邊一起更新。

### 設計三：引導放在工具的回傳裡

「該怎麼帶使用者」可以寫在連線說明、手冊，或 MCP 的 prompt（常用流程的範本）裡。但有一個問題：**每個 AI 用戶端支援的程度不一樣，你不能假設它們都讀進去了。** 而且連線說明太長會被截斷，像 [**Claude Code**](https://code.claude.com/docs/en/mcp) 目前預設只留前 4,096 個字元。

那什麼是 AI 一定收得到的？**工具的回傳。** AI 呼叫了工具，就一定會看到結果。

所以我讓 `whoami`（我是誰）照使用者的角色，多回傳一包 `gettingStarted`。每一條都有三個部分：使用者可以說什麼、他會得到什麼、AI 該怎麼做。

```json
{
  "say": "API 串接只做了一半",
  "gets": "拆成子任務、先勾掉做完的，不用估百分比",
  "how": "提議拆成哪幾個子任務、哪幾個做完了 → 確認 → split_task"
}
```

前面範例裡 `my_work` 回傳的 `gettingStarted`，就是這個做法的迷你版。

### 設計四：權限跟人一樣

讓 AI 改資料，大家第一個擔心的一定是「它亂改怎麼辦？」

我的原則很簡單：**AI 代表的是連線的那個人，他在網頁上不能做的，AI 也不能做。** 介面、API、MCP 走同一套權限規則，規則只寫在一個地方，MCP 只負責轉接。

被擋下來的時候，錯誤訊息要寫「接下來怎麼辦」，不要只回一個 403。例如：

> WEB-12 不是你負責的任務：只能改自己負責的任務，或認領還沒有負責人的任務

AI 看到這句，就知道要跟新人說什麼。

### 設計五：先確認、留紀錄、附連結

* **先確認**：要 AI 修改之前先列出會改什麼，使用者同意再送
* **留紀錄**：誰改的、經由網頁還是哪一個 AI 連線、改了什麼
* **附連結**：每筆結果都帶介面的網址，讓人點回去核對

這邊要特別提醒：「先確認」是寫給 AI 的**指示，不是鎖**。AI 大部分時候會照做，但沒有人能保證它每次都照做。真正擋得住的是設計四的權限，真正救得回來的是紀錄。所以三個都要有，不能只靠第一個。

## 架設上線：讓新人貼一個網址就能用

前面的範例跑在自己電腦上，新人不可能自己裝 Node.js。要給別人用，就要改成走 HTTP 的 **remote MCP server**。

工具不用改，只要換一個入口。`src/http.ts`：

```ts
import { createServer as createHttpServer } from "node:http";
import { createMcpHandler } from "@modelcontextprotocol/server";
import { localhostHostValidation, localhostOriginValidation, toNodeHandler } from "@modelcontextprotocol/node";
import { createServer } from "./server.ts";

const handler = toNodeHandler(createMcpHandler(createServer));
const validHost = localhostHostValidation();
const validOrigin = localhostOriginValidation();

createHttpServer((req, res) => {
  if (!validHost(req, res) || !validOrigin(req, res)) return;
  void handler(req, res);
}).listen(3000, "127.0.0.1");
```

執行 `npx tsx src/http.ts`，就可以從本機用 `http://127.0.0.1:3000/mcp` 連上（3000 有別的程式在用的話，換一個 port）。`localhostHostValidation` 這兩行是擋惡意網頁偷連你本機的 server，不要省略。

⚠️ **這一版沒有登入，只能在自己電腦上測試。** 真的要上線，還需要：

1. **HTTPS 的公開網址**，換成你自己網域的 Host 檢查
2. **OAuth 登入**：讓每個人用自己的帳號連，AI 才知道「我」是誰，設計四的權限才做得到。SDK 的 [**authorization 文件**](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)有說明怎麼驗 token
3. **動態註冊**（Dynamic Client Registration）：有了它，使用者只要貼網址、登入、按允許，不用自己填 client id 和 secret
4. **唯讀和可修改分開**：授權的時候讓使用者選，唯讀的連線根本看不到修改的工具

OAuth 是整件事裡最花工夫的部分，但「貼一個網址就能用」靠的就是它。

### 使用者怎麼接

* **Claude**：在連接器設定裡新增自訂連接器，貼上網址。[**官方說明**](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp)寫各方案都能用，免費版限一個；Team 和 Enterprise 要先由 Owner 加入
* **Claude Code**：`claude mcp add --transport http todo https://你的網域/mcp`
* **ChatGPT**：可以加自訂的 MCP server，但能不能用、能不能修改資料，要看方案和工作區的設定，以 [**OpenAI 的說明**](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)為準

## 實測：改版前後，AI 帶新人差在哪？

設計三是我 12/1 才加進專案管理系統的，同一次也把連線說明照角色重寫，明確要求「先列出來、同意再改」。改版前和改版後，用同一份示範資料、同樣的話，各跑了一次：

| 情境 | 改版前 | 改版後 |
|---|---|---|
| 執行者：「我第一次用，我要做什麼？」 | 3 次工具呼叫，列出全部任務和 6 種用法 | 2 次，只講最該處理的一件，給 3 句可以說的話 |
| 執行者口語回報（3 句不同的話） | **3 次都直接寫入**，其中一次寫完才問「50% 合理嗎？」 | **3 次都先列出來、等同意才寫入** |
| 客戶：「我第一次用，我要做什麼？」 | 5 次工具呼叫，4 件事加專案現況全部列出來 | 2 次，先處理一件，其他的放後面 |
| 還沒加入專案的人 | 列角色表，還列出開新專案要填的 4 項 | 給一段可以直接傳給 PM 的話 |

先說清楚限制：**這是用事先寫好的句子去測 Claude Sonnet，每句話只跑一次，不是找真人測的；而且引導跟連線說明是一起改的，分不出哪個的功勞比較大。** 只能當作觀察，不能當作「MCP 讓新人上手快幾倍」的證據。我也找過這種調查，沒有找到可靠的。

但有兩個發現我覺得很值得分享。

### 發現一：差別不在「會不會用」，在「會不會帶人」

準備改版的時候，發現連線說明裡漏列了 `report_work` 和 `split_task`，這兩個正是給執行者回報用的工具。原本以為 AI 會找不到。

結果改版前的 AI **照樣找得到，也用對了**，因為工具本身的說明寫得夠清楚。

真正的差別在另一件事：**講多少、先講哪一件、改之前問不問**。會操作系統，跟會帶新人，是兩種能力。這跟人一樣嘛，最熟系統的那位同事，不一定是最會教新人的那位😂

### 發現二：引導寫錯，AI 會很有自信地帶錯

改到一半的時候，測到 AI 對「客戶」這個角色說：您負責的照片逾期了，**如果其實已經交了，請跟我說**。

聽起來很貼心，但系統的規則是：客戶不能把任務標成完成。他真的說了，AI 也做不到。

後來我在引導裡補上「照片給了 → 幫他在任務上留言告訴 PM」，再測一次，AI 就改成：指派給您的項目不能直接標完成，我可以幫您留言，這樣送出可以嗎？

所以引導也要測試。我把它寫成自動測試：照著引導，用每種角色的帳號真的跑主要的做法，**權限做不到就會失敗**；工具加了、說明沒跟上，也會失敗。

## 老實說，還有什麼省不掉？

* **要有 AI 帳號，也要加連接器**：第一次設定還是要有人帶
* **領域知識還是要學**：不知道什麼叫「驗收」，AI 也不能替他決定要不要驗收
* **一眼掃過的東西，介面比較快**：看板、時程、儀表板，看圖比聽 AI 念快多了
* **不想用 AI 的人**：介面要留著。我的系統裡，執行者在網頁上勾一勾就能回報
* **AI 會聽錯**：所以才需要確認、紀錄跟連結

**MCP 不是要取代介面，而是多開一扇不用先學就能進來的門。** 新人先用講的把事情做完，用久了，自然會知道介面上哪些地方比較快。

## 所以我們能做什麼呢？

如果你手上也有一套自己的系統，可以這樣開始：

1. **寫下新人第一天會說的 5 句話**：「我要做什麼？」「這個做完了」「我卡住了」……
2. **照這 5 句話設計工具**，先做 2～3 個就好，不要急著把整套 API 包進去
3. **接上 Claude Code，自己演一次新人**：看它講得清不清楚、改之前有沒有問
4. **把規則放在後端**，不要寫在 MCP 裡，介面和 AI 才會一致
5. **找一個真的沒用過的人試**，把他卡住的地方補進引導

第 1 步其實不用寫程式，但我覺得它最重要。**你寫不出那 5 句話，代表你還不知道新人要拿這個系統做什麼。**

## 常見問題

### 如何建立 MCP server？

用官方 SDK（TypeScript、Python 等）註冊幾個工具，每個工具寫清楚說明和參數，再選一個入口：本機用 stdio，給別人用走 HTTP。這篇的範例約 90 行，兩種入口都有。

### MCP 是免費的嗎？

協定和官方 SDK 是開源的，不用錢。會花錢的是 server 的主機，以及使用者自己的 AI 方案。這個做法有一個好處：**AI 的費用在使用者自己的帳號上**，你的系統不用串模型、付 token 的錢。

### MCP 是 API 嗎？跟 REST API 差在哪？

它也是一種介面，但使用者不同。REST API 給程式呼叫，怎麼串由工程師寫死；MCP server 給 AI 用，工具自帶說明，由 AI 依照對話決定要用哪一個。兩個可以並存，後面走同一套規則。

### 已經有 REST API，可以直接轉成 MCP server 嗎？

技術上可以，但不建議一支一支照搬。先想使用者會說什麼話，再把好幾支 API 合成一個「人要做的事」，工具比較少，AI 也比較不會用錯。

### 讓 AI 改資料安全嗎？

看你怎麼做。權限要跟本人一樣、規則放在後端、每一筆都留紀錄，刪除這類動作更要小心。不要只靠「請 AI 先確認」，那是指示，不是權限。使用者這邊，則是只連自己信任的 MCP server。

### 新人一定要用 Claude 嗎？

不用。MCP 是開放標準，支援 MCP 的 AI 工具都能接，例如 Claude、ChatGPT、VS Code 等，只是各家、各方案支援的程度不同。

### 不會寫程式，也能做 MCP server 嗎？

可以請 AI 幫你寫。但「新人會說哪 5 句話」「誰可以改什麼」「改錯了怎麼辦」這些要自己想清楚，這才是難的部分。

## 結論

以前我們花很多力氣把介面做得好學，因為每一個使用者都要親自學一遍。

現在多了一個選擇：**把操作教給 AI 一次，讓它去帶每一個新人。** 教的方法也不神秘，就是把以前放在教育訓練裡的東西，搬到工具、手冊、引導、權限和紀錄裡。

如果你想幫公司或團隊的系統加上 MCP，但卡在工具怎麼切、權限怎麼設計、OAuth 怎麼接，這正是我在做的事，可以看看我的 [**AI 客製化系統建置服務**](/ai-custom-system/)，或直接加我 LINE 聊聊～

希望以上的內容，對你有一丁點兒的幫助！

延伸閱讀：

* [**接案 PM 最怕不知道做到哪：我做了一個用 AI 對話管理的專案管理系統**](/posts/ai-project-management-system/)
* [**MCP / Tools / Skills：AI Agent 的三種能力擴充 — 自架 AI Agent 實戰（四）**](/posts/mcp-tools-skills/)
* [**我用 Claude Code 一天做出自己的 AI 助理：LINE、Gmail、會議錄音全收進來，自動抓出待辦和期限**](/posts/claude-code-ai-assistant-one-day/)
* [**Agent Instruction：怎麼寫 AI Agent 的「憲法」 — 自架 AI Agent 實戰（二）**](/posts/agent-instruction-claude-md/)

---

**喜歡這篇文章嗎？**

📧 [訂閱 Newsletter](https://homuchen.com/#/portal/signup) — 新文章直接寄到你信箱
🎬 [追蹤我的 YouTube](https://www.youtube.com/@homuchen-build-ai) — 看 AI / 工具實作影片
💬 [加我的 LINE](https://line.me/R/ti/p/@673duklg?oat_content=url&ts=04121539) — 想幫系統加 MCP、有問題隨時問我
🧵 [追蹤 Threads](https://www.threads.net/@homuchen.build.ai) — 平常的工程隨筆

掰掰～👋
