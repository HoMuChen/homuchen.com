---
title: "Markdown 是什麼？語法教學＋速查表，10 分鐘學會排版（附範例）"
date: 2025-12-02
author: HoMuChen
category: Web Development
tags: [Web Development, Web, Markdown]
image: "https://images.unsplash.com/photo-1583521214690-73421a1829a9?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3wxMTc3M3wwfDF8c2VhcmNofDF8fGZpbGVzfGVufDB8fHx8MTc2NDYyNTc1MXww&ixlib=rb-4.1.0&q=80&w=2000"
description: "Markdown 是什麼？一種用 #、**、- 這些符號就能排版的純文字格式，GitHub、Notion、Obsidian、ChatGPT 都在用。這篇用範例帶你 10 分鐘學會標題、粗體、列表、連結、表格、程式碼區塊等常用語法，附速查表。"
---

**Markdown 是一種用簡單符號排版的純文字格式**：字的前面加 `#` 就是標題、前後加 `**` 就是粗體、開頭加 `-` 就是列表。存成 `.md` 檔之後，GitHub、Notion、Obsidian 都看得懂，連 ChatGPT、Claude 回你的答案，底下其實也是 Markdown。

如果你曾經在 GitHub 上看過漂亮的專案說明文件、在 Notion 裡快速排版筆記、或是用 Obsidian 建立個人知識庫，那你其實已經跟 Markdown 打過照面了～這篇就從零開始，帶你 10 分鐘學會最常用的語法，最後附一張速查表，忘記的時候回來翻就好！

> 好的工具讓你專注在內容，而不是排版

## Markdown 是什麼？

Markdown 是一種**輕量級標記語言**，由 John Gruber 在 2004 年創造。它的設計哲學很簡單：用最少的符號，達到最直觀的排版效果。

你不需要像 Word 那樣點來點去選字體大小，也不用記一堆複雜的 HTML 標籤，只要在純文字中加入一些符號，就能產生標題、粗體、列表、連結等格式。

舉個例子，當你想要一個粗體字，在 Word 裡你要選取文字 → 點粗體按鈕，但在 Markdown 裡，你只需要：

    **這是粗體**

就這樣，簡單到不行。

## 哪些地方會用到 Markdown？

你可能會想：「學這個幹嘛？我平常用 Word 就好了啊。」

其實 Markdown 早就滲透到我們日常使用的各種工具裡了，以下是幾個最常見的應用場景：

### 1. GitHub / GitLab

幾乎所有的開源專案都會有一個 `README.md` 檔案，這就是用 Markdown 寫的。專案說明、安裝步驟、API 文件，全部都是 Markdown。如果你想要參與開源社群或是展示自己的作品，學會 Markdown 是基本功。

### 2. 筆記軟體

現在最紅的筆記軟體幾乎都支援 Markdown：

| 軟體     | Markdown 支援度         |
|----------|-------------------------|
| Notion   | 部分支援，可混用        |
| Obsidian | 完整支援，原生 Markdown |
| Logseq   | 完整支援                |
| HackMD   | 完整支援，還能協作      |
| Typora   | 完整支援，即時預覽      |

### 3. 部落格與靜態網站

Jekyll、Hugo、Hexo、Astro 這些靜態網站生成器，文章都是用 Markdown 寫的。包括你現在看到的這篇文章，也是 Markdown！我以前的部落格就是用 Jekyll 架的，寫部落格的心得整理在 [**架設個人網站、撰寫部落格帶給我的5個好處**](/posts/advantages-personal-website-and-blog-brings-to-me/)。

### 4. 技術文件

幾乎所有的技術文件、API 文件都是用 Markdown 撰寫，像是 GitBook、Docusaurus、VuePress 等文件工具，都是以 Markdown 為核心。

### 5. 通訊軟體

Discord、Slack、Telegram 都支援 Markdown 語法，你可以在聊天時快速標記重點、貼程式碼，看起來專業又清楚。

## 基本語法教學

好，接下來就是重頭戲了！我會把最常用的語法整理出來，每個都附上範例，讓你馬上就能用～

### 標題

使用 `#` 符號來建立標題，越多個 `#` 層級越低：

```markdown
# 這是 H1 標題
## 這是 H2 標題
### 這是 H3 標題
#### 這是 H4 標題
```

**小技巧**：一篇文章通常只會有一個 H1，其他內容用 H2、H3 來組織結構，這樣對 SEO 也比較好。

### 文字樣式

```markdown
**粗體文字**
*斜體文字*
***粗斜體***
~~刪除線~~
`行內程式碼`
```

效果：

- **粗體文字**
- *斜體文字*
- ***粗斜體***
- ~~刪除線~~
- `行內程式碼`

### 列表

**無序列表**（用 `-`、`*` 或 `+` 都可以）：

```markdown
- 項目一
- 項目二
  - 子項目
  - 子項目
- 項目三
```

**有序列表**：

```markdown
1. 第一步
2. 第二步
3. 第三步
```

**小技巧**：有序列表的數字其實不用照順序寫，Markdown 會自動幫你排好，所以你全部寫 `1.` 也可以：

```markdown
1. 第一步
1. 第二步
1. 第三步
```

### 連結與圖片

**連結**：

```markdown
[顯示文字](https://example.com)
[Google](https://www.google.com)
```

**圖片**：

```markdown
![替代文字](圖片網址)
![可愛的貓咪](https://example.com/cat.jpg)
```

記住：圖片就是連結前面多一個 `!`。

### 引用

使用 `>` 來建立引用區塊：

```markdown
> 這是一段引用
> 可以寫很多行
>
> 空一行繼續引用
```

效果：

> 這是一段引用
> 可以寫很多行
>
> 空一行繼續引用

### 程式碼區塊

行內程式碼用單個反引號包起來：

```markdown
使用 `console.log()` 來輸出訊息
```

多行程式碼區塊用三個反引號，還可以指定語言來啟用語法高亮：

````markdown
```javascript
function sayHello(name) {
  console.log(`Hello, ${name}!`);
}
```
````

### 分隔線

用三個以上的 `-`、`*` 或 `_` 來建立分隔線：

```markdown
---
***
___
```

## Markdown 表格怎麼做？

**Markdown 表格用 `|` 分隔欄位，第二行用 `---` 把標題和內容分開。** 最基本的寫法：

```markdown
| 品項 | 價格 | 備註 |
|------|------|------|
| 咖啡 | 60 | 每天一杯 |
| 早餐 | 45 | 蛋餅 |
```

效果：

| 品項 | 價格 | 備註 |
|------|------|------|
| 咖啡 | 60 | 每天一杯 |
| 早餐 | 45 | 蛋餅 |

欄位不用對得很整齊，`|` 的數量對了就會變成表格。對整齊只是讓自己比較好讀。

### 靠左、置中、靠右

冒號 `:` 放哪邊，就往哪邊對齊，兩邊都放就是置中。數字建議靠右，比較好比大小：

```markdown
| 靠左 | 置中 | 靠右 |
|:-----|:----:|-----:|
| 咖啡 | 飲料 | 60 |
| 早餐 | 食物 | 1,045 |
```

效果：

| 靠左 | 置中 | 靠右 |
|:-----|:----:|-----:|
| 咖啡 | 飲料 | 60 |
| 早餐 | 食物 | 1,045 |

### 儲存格裡要換行

表格的一列一定要寫在同一行，所以不能直接按 Enter，要用 `<br>`：

```markdown
| 日期 | 待辦 |
|------|------|
| 週一 | 繳電費<br>回信 |
```

效果：

| 日期 | 待辦 |
|------|------|
| 週一 | 繳電費<br>回信 |

### 內容裡有 | 這個符號

前面加一個反斜線，寫成 `\|`，才不會被當成欄位分隔：

```markdown
| 指令 | 說明 |
|------|------|
| ls \| grep md | 找出 md 檔 |
```

### 表格跑不出來？先檢查這 3 件事

1. **表格前面有沒有空一行**：很多工具要空一行，才會把它當成表格
2. **第二行的 `---` 有沒有漏掉**：沒有這行，就只是一堆直線
3. **標題和第二行的欄數有沒有一樣**：標題有 3 欄，`---` 也要有 3 組

都對還是不行的話，可能是那個工具不支援。表格不是 Markdown 最早就有的語法，GitHub、Notion、Obsidian、HackMD 可以用，但像 [**Discord 就不支援表格**](https://www.markdownguide.org/tools/discord/)。

### 把 Excel、Google Sheet 的表格轉成 Markdown

自己一格一格打 `|` 真的很累，有兩個比較快的方法。

**方法一：用公式。** 假設資料在 A 到 C 欄，在 D1 貼上這個公式，再往下拉：

```
="| "&TEXTJOIN(" | ",FALSE,A1:C1)&" |"
```

把 D 欄整欄複製出來，在第一行下面補一行 `|---|---|---|` 就完成了。Google Sheet 和 Excel 2019 以後的版本都能用。

**方法二：直接貼給 AI。** 從試算表複製，貼給 ChatGPT 或 Claude，說「幫我轉成 Markdown 表格，數字不要改」。幾十列的小表格很方便；資料多的話建議用公式，比較不用擔心數字跑掉。

## 進階語法

學會基本語法後，這裡再補充幾個進階用法，讓你的文件更上一層樓！

### 任務清單

```markdown
- [x] 已完成的任務
- [ ] 未完成的任務
- [ ] 另一個待辦事項
```

效果：

- [x] 已完成的任務
- [ ] 未完成的任務
- [ ] 另一個待辦事項

GitHub 跟 Notion 都支援這個語法，超適合拿來做 Todo List！

### 註腳

```markdown
這是一段文字，需要附上參考資料[^1]。

[^1]: 這是註腳的內容，會顯示在頁面底部。
```

### 折疊區塊（HTML）

如果你想要可以展開/收合的內容，可以用 HTML 的 `<details>` 標籤：

```markdown
<details>
<summary>點我展開</summary>

這裡是隱藏的內容，可以放很多東西。

- 列表也可以
- 沒問題的

</details>
```

## 語法速查表

最後整理一張速查表，方便你隨時查閱：

| 功能       | 語法                        |
|------------|-----------------------------|
| 標題       | `# H1` `## H2` `### H3`     |
| 粗體       | `**文字**`                  |
| 斜體       | `*文字*`                    |
| 刪除線     | `~~文字~~`                  |
| 行內程式碼 | `` `code` ``                |
| 連結       | `[文字](URL)`               |
| 圖片       | `![alt](URL)`               |
| 引用       | `> 內容`                    |
| 無序列表   | `- 項目`                    |
| 有序列表   | `1. 項目`                   |
| 分隔線     | `---`                       |
| 表格       | 用直線分隔欄位，第二行放 `---` |
| 任務清單   | `- [x] 完成` `- [ ] 未完成` |

## Summary

Markdown 的魅力就在於它的**簡單**和**通用性**。

一旦學會了 Markdown，你就能在 GitHub、Notion、部落格、技術文件、甚至聊天軟體裡，用同一套語法快速產出漂亮的內容。不用再煩惱排版問題，專注在你真正想表達的內容上。

開始在你的下一份筆記或文件裡試試看 Markdown 吧，保證你會愛上它的！🚀

現在很多人學 Markdown，其實是為了寫指令給 AI 看。如果你也是，可以接著看 [**AGENTS.md 範例與寫法**](/posts/agent-instruction-claude-md/)，裡面有兩份可以直接複製的範本～

---

## 延伸閱讀

- [CommonMark 官方規範](https://commonmark.org/?ref=homuchen.com)
- [GitHub Flavored Markdown 規範](https://github.github.com/gfm/?ref=homuchen.com)
- [Markdown Guide](https://www.markdownguide.org/?ref=homuchen.com)
- [Claude Code 不只 Code！Agentic AI 自動撰寫 SEO 文章完整指南](/posts/claude-code-not-just-for-coding-for-blog-writing/)

---

**喜歡這篇文章嗎？**

📧 [訂閱 Newsletter](https://homuchen.com/#/portal/signup) — 新文章直接寄到你信箱
🎬 [追蹤我的 YouTube](https://www.youtube.com/@homuchen-build-ai) — 看 AI / 工具實作影片
💬 [加我的 LINE](https://line.me/R/ti/p/@673duklg?oat_content=url&ts=04121539) — 有問題隨時問我
🧵 [追蹤 Threads](https://www.threads.net/@homuchen.build.ai) — 平常的工程隨筆

掰掰～👋
