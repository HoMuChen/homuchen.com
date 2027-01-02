# Ghost 部署與設定

## 平台資訊

- Ghost 自架於 GCP VM（ssh `menoctl`，`/var/www/ghost`，ghost-cli 實例名 `hammerhub-co`，systemd `ghost_hammerhub-co`，SQLite）
- 版本：2026-11-20 從 6.0.10 升到 6.78.0（修 CVE-2026-26980 SQL injection）；Node 用 NodeSource apt（22.23.5），升 Ghost 前先確認 Node 版本符合
- 升級：先備份 `content/` → `sudo npm i -g ghost-cli@latest` → `cd /var/www/ghost && ghost update`；VM 記憶體 2G、沒有 swap，升級時可暫時加 swap
- Ghost 6.78 起 `{{#get}}` 與 API 的 limit 最多 100，不支援 `limit="all"`
- 寄信（訂閱的 magic link 等交易信）：2027-01-02 起走 Resend SMTP（`smtp.resend.com:465`，user `resend`，密碼是 fire-auto 那把只能寄信的 Resend key），寄件人 `noreply@mail.homuchen.com`（`config.production.json` 的 `mail.from`，加上 settings 的 `members_support_address`）。原本用 Mailgun（網域 `hammerhub.co`），key 已被停用，大約 2026-05 起訂閱就失敗了。Ghost 的電子報群發只支援 Mailgun，所以目前沒辦法群發電子報；settings 裡的 `mailgun_api_key` 已清空。Admin API token 沒有權限改 settings，要改只能直接動 SQLite，改完再重啟
- 網址：https://homuchen.com
- Ghost Admin：https://homuchen.com/ghost/

## URL 結構

文章路徑為 `/posts/{slug}/`，透過 `routes.yaml` 設定：

```yaml
collections:
  /:
    permalink: /posts/{slug}/
    template: index
```

- 首頁列表在 `/`，文章在 `/posts/{slug}/`
- Tag/author 頁面不受影響

## Redirects 設定

從舊站（或 Ghost 預設的 `/{slug}/`）遷移過來的文章，需要在 `redirects.yaml` 設定 301 redirect。

### 注意事項

- Ghost 的 redirect 路徑會被當作 **regex** 處理，不是 exact match
- **必須用 `^` 和 `$` 錨定路徑**，否則會造成 redirect loop（例如 `/slug/` 會 substring match 到 `/posts/slug/`，導致無限迴圈 `/posts/posts/posts/...`）
- 301 redirect 會被瀏覽器快取，除錯時要用無痕模式測試

### 正確格式

```yaml
301:
  ^/old-slug/$: /posts/old-slug/
```

### 錯誤格式（會造成 redirect loop）

```yaml
301:
  /old-slug/: /posts/old-slug/
```

## 上傳方式

routes.yaml 和 redirects.yaml 透過 Ghost Admin UI 上傳：

1. 前往 https://homuchen.com/ghost/#/settings
2. 找到 **Labs**
3. Upload routes YAML
4. Upload redirects YAML

**順序：先上傳 routes.yaml，再上傳 redirects.yaml。**

## 新增文章到 Ghost 後的 Redirect

每次有新文章發布到 Ghost，如果該文章在舊站也有對應的 `/{slug}/` URL，需要：

1. 在 `redirects.yaml` 新增一條 `^/slug/$: /posts/slug/`
2. 重新上傳 `redirects.yaml` 到 Ghost Admin

## 發布文章到 Ghost

使用 `ghost-api` skill 透過 Admin API 發布。詳見 `.claude/skills/ghost-api/SKILL.md`。

### 關鍵注意事項（Ghost v6.0）

- **`source: "html"` 已失效** — Ghost v6.0 不支援，會產生空文章
- **必須使用 Lexical 格式** — 將 HTML 轉換成 Lexical JSON，透過 `lexical` 欄位傳送
- 轉換流程：Markdown → 預處理 → HTML → Lexical JSON → Ghost API

### Markdown → Lexical 轉換流程

1. **預處理 Markdown**：在 list 項目前補空行（Python `markdown` 模組需要）
2. **Markdown → HTML**：使用 Python `markdown` 模組（extensions: `tables`, `fenced_code`）
3. **HTML → Lexical JSON**：逐一將 HTML 元素轉換成 Lexical 節點
   - `<p>` → `paragraph`
   - `<h1>`–`<h6>` → `extended-heading`
   - `<ul>/<ol>` → `list` + `listitem`
   - `<blockquote>` → `extended-quote`
   - `<img>` → `image`（從 `<p>` 中提升為頂層節點）
   - `<table>` → `html` card（原始 HTML 直接傳入）
   - `<strong>` → format `1`（bold）, `<em>` → format `2`（italic）, `<code>` → format `16`
   - 外部連結自動加 `target="_blank" rel="noopener noreferrer"`
   - 內部連結（`/posts/...`）不加

### 已完成的 Jekyll 清理

以下 Jekyll 語法已從 `posts/` 中全部移除：
- `{:target="_blank"}` 及所有變體（`{:target="..." name="..."}`、`{:loading="lazy"}`）
- `layout: post` frontmatter
- `{{site.cdn_url}}` → 已替換為 `https://storage.googleapis.com/homuchen.com/images`

### 已完成的 Heading 層級修正

所有 84 篇文章的 heading 層級已修正，確保：
- 文章標題（frontmatter `title`）為 H1（Ghost 自動處理）
- 內文標題從 H2 開始（原本的 `#` → `##`，`##` → `###`，`###` → `####`）

## 批次上傳腳本

### `scripts/upload_to_ghost.py`

Python 腳本，用於批次將 `posts/` 目錄下的 Markdown 文章上傳到 Ghost 作為草稿。

### 依賴

```bash
pip install markdown pyyaml
```

### 環境變數

腳本從系統環境變數讀取 Ghost 憑證（定義在 `.env` 中）：

```bash
export $(grep -v '^#' .env | xargs)
```

### 使用方式

```bash
# 上傳指定年份的文章
python3 scripts/upload_to_ghost.py posts/2022-*.md

# 上傳特定文章
python3 scripts/upload_to_ghost.py posts/2020-12-28-system-design-data-model-relational-vs-document.md

# 不帶參數：上傳所有 posts/*.md
python3 scripts/upload_to_ghost.py
```

### 功能

- 解析 YAML frontmatter（title, date, tags, category, image, description）
- 從檔名衍生 slug（去掉日期前綴，例如 `2024-07-04-my-post.md` → `my-post`）
- 日期 fallback：frontmatter `date` → 檔名日期
- Tags：合併 `category` + `tags` 欄位
- Feature image：支援 `image.path`（dict）和 `image`（string）兩種格式
- Markdown → HTML → Lexical JSON 完整轉換流程
- 上傳為**草稿**（`status: draft`）

### 上傳後的操作

上傳為草稿後，通常需要透過 Ghost Admin API 進行：

1. **發布**：PUT 更新 `status` 為 `"published"`（不要送 newsletter 參數即不寄信）
2. **設定 Template**：PUT 更新 `custom_template` 為 `"custom-no-feature-image"`
3. 上述兩個操作可以在同一個 PUT request 中完成

### 已上傳年度

| 年度 | 篇數 | 狀態 |
|------|------|------|
| 2017–2020 | 12 | 已發布 |
| 2021 | 38 | 已發布 |
| 2022 | 34 | 已發布 |

## 修改已發布文章：`scripts/ghost_sync.py`

改舊文（補 description、加內部連結、修錯字）時，先 commit，再把兩個 commit 之間的變更同步到 Ghost：

```bash
python3 scripts/ghost_sync.py <base> <head> --dry-run   # 列出每篇會做的操作、哪些無法安全 patch
python3 scripts/ghost_sync.py <base> <head> --limit 1   # 先跑一篇，自己到線上確認
python3 scripts/ghost_sync.py <base> <head>             # 跑剩下的，已成功的會略過
python3 scripts/ghost_sync.py <base> <head> --rollback <slug>   # 還原某篇到更新前
```

- **不要整篇重送內文**：Ghost 上很多文章跟 repo 不一致（圖片說明、刪除線、「延伸閱讀」在 Ghost 是「段落 + 換行 + `* `」的假清單、後台改過的字），用 `update_ghost_post.py` 或重新上傳會把這些蓋掉。`ghost_sync.py` 透過 `scripts/ghost_patch.py` 在 Ghost 現有的 Lexical 上只插入新段落、清單項或句尾文字，其他內容不動。
- 只同步 `description`（→ `meta_description`）和內文；title、image、tags 不送，要改請到後台。新文章用 `upload_to_ghost.py`。
- 每篇更新後都會驗證（後台欄位沒被改到、新文字緊接在預期位置、圖片與原有連結都在、線上 meta description 與新連結正確），失敗就停在那一篇。
- 找不到唯一對應位置的改動（例如改了段落中間、或錨點在 HTML 卡片裡）會被跳過，`--dry-run` 會列出原因，這些請到後台手動改。
- 備份與紀錄在 `~/.cache/homuchen-ghost-sync/<base>..<head>/`（repo 外，備份含整篇內容）。
