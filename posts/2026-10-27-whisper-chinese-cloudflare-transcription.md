---
title: "Whisper 中文語音轉文字：用 Cloudflare 免費額度，每天 3.5 小時會議錄音轉逐字稿"
date: 2026-10-27
author: HoMuChen
category: AI
tags: [Whisper, 語音轉文字, 逐字稿, 會議記錄, Cloudflare, Claude]
image: https://storage.googleapis.com/homuchen.com/images/whisper-chinese-cloudflare-transcription-0.jpg
description: "Whisper 中文好用嗎？我用 Cloudflare Workers AI 的 Whisper 把會議錄音轉成逐字稿：免費方案每天約 214 分鐘不用錢，再用 Claude 潤飾、保留時間碼。附各家語音轉文字 API 價格比較與 5 個中文設定。"
---

開完一場 40 分鐘的會，要整理會議記錄，通常又要再花半小時😫

在 [**上一篇**](/posts/claude-code-ai-assistant-one-day/) 我分享了自己做的 AI 助理，其中一個功能就是：**手機錄完音上傳，幾分鐘後就有逐字稿、摘要和待辦。**

語音轉文字這一步，我用的是 OpenAI 開源的 **Whisper**，跑在 **Cloudflare Workers AI** 上。選它的原因很簡單：**Cloudflare 的免費方案，每天大約可以轉 214 分鐘（3.5 小時）的錄音，完全不用錢。**

但 Whisper 拿來轉中文，也有不少坑：常常輸出簡體字、靜音的地方會自己編台詞、斷句很破碎。這篇就來分享我怎麼處理：

* Whisper 是什麼？中文可以用嗎？
* 各家語音轉文字 API 的價格比較
* Cloudflare 的免費額度怎麼算
* 怎麼呼叫 Cloudflare 的 Whisper API（附指令）
* 讓 Whisper 中文變好用的 5 個設定
* 最後讓 Claude 潤飾逐字稿，時間碼不能丟
* 實際跑一場 40 分鐘的會議，花多少錢、多久
* 錄音不想上傳雲端的話，怎麼在自己的電腦跑 Whisper（2026 年 12 月補上 Mac 實測）

## Whisper 是什麼？中文可以用嗎？

**Whisper 是 OpenAI 在 2022 年開源的語音辨識模型，支援中文在內的近百種語言，可以把錄音轉成有時間碼的文字。** 因為是開源的，除了 OpenAI 自己，Cloudflare、Groq 這些平台也都有提供 Whisper 的 API。

中文可以用，而且一般的會議對話辨識得不錯。不過有三個地方要注意：

1. **常常輸出簡體字。** 就算你講的是台灣國語，它也常給你簡體。
2. **不會分辨是誰在講話。** 逐字稿不會標「A 說」「B 說」。
3. **台語比較弱。** 國台語夾雜的會議，辨識效果會打折扣。

第 1 點有解法，後面會講。第 2、3 點如果很重要，就要考慮其他方案。

延伸閱讀：[OpenAI 的 Whisper 介紹](https://openai.com/zh-Hant/index/whisper/)

## Whisper 要花多少錢？各家語音轉文字 API 比較

**用 API 的話，Cloudflare 的 Whisper 最便宜：每分鐘 $0.0005，而且每天約 214 分鐘免費；OpenAI 自己的 Whisper API 是每分鐘 $0.006，貴了 12 倍。**

我在做 AI 助理的時候，請 Claude Code 先上網比較了幾家，下面的價格我都再對過一次各家官方頁（2026 年 10 月）：

| 方案 | 價格 | 換算每小時 | 特色 |
|------|------|-----------|------|
| **Cloudflare Whisper**（large-v3-turbo） | $0.0005／分鐘 | 約 $0.03 | **每天約 214 分鐘免費** |
| Groq Whisper（large-v3-turbo） | $0.04／小時 | $0.04 | 跟 Cloudflare 同一個模型，速度很快 |
| OpenAI gpt-4o-mini-transcribe | $0.003／分鐘 | $0.18 | |
| OpenAI gpt-transcribe | $0.0045／分鐘 | $0.27 | |
| OpenAI Whisper | $0.006／分鐘 | $0.36 | |
| OpenAI gpt-4o-transcribe-diarize | $0.006／分鐘 | $0.36 | **會分辨說話者** |
| Deepgram Nova-3（Cloudflare 上） | $0.0052／分鐘 | 約 $0.31 | |
| 雅婷 | 依方案 | — | 台灣團隊做的，國台語夾雜、分辨說話者比較強 |

（來源：[Cloudflare Workers AI 價格](https://developers.cloudflare.com/workers-ai/platform/pricing/)、[OpenAI API 價格](https://developers.openai.com/api/docs/pricing)、[Groq 的 Whisper 公告](https://groq.com/whisper-large-v3-turbo-now-available-on-groq-combining-speed-quality-for-speech-recognition/)）

**如果你的會議主要是國語、不需要標出說話者，Cloudflare 的 Whisper 幾乎是免費的。** 一個月開 20 小時的會，大部分天數都在免費額度裡。

## Cloudflare 的免費額度怎麼算？

**Cloudflare Workers AI 的免費方案，每天有 10,000 neurons 的免費額度；Whisper 轉 1 分鐘錄音大約用 46.63 neurons，所以每天大約可以轉 214 分鐘。**

| 項目 | 數字 |
|------|------|
| 每天免費額度 | 10,000 neurons |
| whisper-large-v3-turbo 每分鐘用量 | 46.63 neurons |
| 每天免費可轉 | 約 214 分鐘（3.5 小時） |
| 額度重置時間 | 每天 00:00 UTC（台灣時間早上 8 點） |
| 超過免費額度 | 免費方案會直接報錯；付費方案每 1,000 neurons $0.011 |

neurons 是 Cloudflare 自己的計費單位，不同模型用量不一樣，你只要記得「1 分鐘錄音 ≈ 47 neurons」就好。

要注意的是，**免費方案用超過不會扣錢，而是直接失敗**。所以如果你一天的錄音會超過 3.5 小時，程式要能處理「今天額度用完，明天再轉」，或是升級到付費方案（Workers Paid 每月 5 美元起）。

## 怎麼呼叫 Cloudflare 的 Whisper API？

**不用寫 Cloudflare Worker，直接打 REST API 就可以。** 你需要兩個東西：

1. **Account ID**：登入 Cloudflare 後台就看得到
2. **API Token**：建立一個有 **Workers AI Read** 和 **Workers AI Write** 權限的 token

### 第一步：用 ffmpeg 把錄音轉檔、切段

手機錄音通常是 m4a，檔案也大。我會先轉成語音辨識最常用的格式：**16kHz、單聲道、32kbps 的 mp3**，再切成 10 分鐘一段：

```bash
ffmpeg -i meeting.m4a -vn -ac 1 -ar 16000 \
  -c:a libmp3lame -b:a 32k \
  -f segment -segment_time 600 -reset_timestamps 1 \
  chunk-%04d.mp3
```

10 分鐘的錄音轉完大約 2.4MB。切段是因為音檔要用 base64 塞進 JSON 送出去，一段太大容易出問題；切成小段也比較好重試。

### 第二步：送給 Whisper

```bash
# 音檔轉 base64，組成 request（不要直接塞在指令列，太長會出錯）
base64 < chunk-0000.mp3 | tr -d '\n' > audio.b64
jq -n --rawfile audio audio.b64 '{
  audio: $audio,
  language: "zh",
  vad_filter: true,
  condition_on_previous_text: false,
  initial_prompt: "以下是台灣的會議錄音逐字稿，使用繁體中文。"
}' > request.json

curl "https://api.cloudflare.com/client/v4/accounts/$CLOUDFLARE_ACCOUNT_ID/ai/run/@cf/openai/whisper-large-v3-turbo" \
  -H "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d @request.json
```

回傳的 `result` 裡有完整文字 `text`、每一句的時間 `segments`（含 `start`、`end` 秒數），還有字幕格式 `vtt`。

每一段的時間是從 0 開始算的，所以第 2 段（chunk-0001）的時間要加上 600 秒，接回整場會議的時間碼。

如果你不想自己寫程式，也可以把這篇丟給 Claude Code，跟它說「照這個做法幫我寫一個會議錄音轉逐字稿的工具」，它會幫你把上面這些串起來。

## 讓 Whisper 中文變好用的 5 個設定

這幾個設定是我實際跑過之後留下來的，每一個都對應一個坑：

**1. 切成 10 分鐘一段**
就是上面的 ffmpeg 指令。音檔小、好重試，某一段失敗也不用整場重來。

**2. `vad_filter: true`：先切掉靜音**
Whisper 有一個有名的毛病：**遇到靜音或雜音，會自己編出不存在的句子**。開啟 VAD（Voice Activity Detection，語音活動偵測），會先把沒人講話的部分濾掉再辨識。

**3. `condition_on_previous_text: false`：避免重複句迴圈**
預設 Whisper 會參考前面辨識出來的文字。好處是上下文比較連貫，壞處是前面錯了，後面可能一路錯下去，甚至卡在同一句話一直重複。[Cloudflare 的文件](https://developers.cloudflare.com/workers-ai/models/whisper-large-v3-turbo/)也寫到，關掉它可以減少這種「幻覺迴圈」。

**4. `initial_prompt` 用繁體中文寫，加上會議主題**
提示詞本身用繁體中文，能引導 Whisper 輸出繁體。我還會把會議名稱放進去，例如「主題：AI 導入專案週會」，專有名詞會辨識得比較準。

**5. 最後再用 OpenCC 轉成台灣繁體**
就算有提示詞，Whisper 還是常常吐簡體。最後一道保險是用 [OpenCC](https://github.com/BYVoid/OpenCC) 轉成**台灣繁體加台灣慣用詞**（`cn` → `twp`），例如「软件」變「軟體」、「数据库」變「資料庫」。另外 Whisper 的中文常用半形標點，我會把中文字旁邊的 `,` `?` 換成全形的「，」「？」。

## 最後一步：讓 Claude 潤飾逐字稿，時間碼不能丟

Whisper 轉出來的逐字稿是「一句一句」的，常常斷在奇怪的地方，也會有同音錯字，直接讀很累。

老實說，我自己很少直接看 Whisper 轉出來的原文，都是**再過一次 Claude 潤飾之後才看**，潤飾完基本上就 OK 了。所以這一步對我來說不是加分，是必要的。

給 Claude 的規則大概是這樣：

> - 修正明顯的同音錯字，補上標點，把破碎的句子合併成段落
> - 數字、金額、日期、人名、公司名、待辦事項都不可省略或改動意思
> - 刪除無意義的口頭禪（嗯、那個、就是說），但不要摘要、不要改寫成書面報告
> - 只有在內容能明確看出是誰在說話時才標說話者，不確定就不要猜
> - 聽不清楚的地方保留原文並加上 [?]

這裡有一個小技巧：**潤飾完的段落，要怎麼對回原本的時間碼？**

我的做法是**給每一行編號**。Claude 回傳的每個段落，都要標出它涵蓋的是「第幾行到第幾行」，程式再用行號把時間碼接回去。如果 Claude 回傳的行號不合理（跳號、重疊），那一段就直接保留原文，不讓錯誤的對應污染時間碼。

長的逐字稿會切成每 150 行一個窗口，分開潤飾。這樣不管潤飾得多徹底，每一段都還能點回錄音的第幾分幾秒，**AI 寫的會議記錄才有辦法核對。**

![潤飾後的逐字稿：每一段都保留時間碼，從摘要點時間碼會跳到這一段並同步播放錄音（截圖是假資料）](https://storage.googleapis.com/homuchen.com/images/whisper-chinese-cloudflare-transcription-transcript.jpg)

## 實際跑一場 40 分鐘的會議：花多少錢、多久？

**一場 40.6 分鐘的會議，從上傳到摘要出來大約 5 分半，總共不到 0.3 美元，其中 Whisper 只佔 0.02 美元。** 這是我正式環境跑過的實際紀錄：

| 步驟 | 做了什麼 | 花多久 | 花費 |
|------|---------|-------|------|
| 準備 | 上傳後排隊、ffmpeg 轉檔、切成 5 段 | 約 1 分鐘 | 免費 |
| Whisper | 5 段依序轉錄，每段 25～36 秒 | 約 2 分鐘 | 牌價 $0.02，在免費額度內實際 $0 |
| Claude 潤飾 | 分成 7 個窗口一起處理 | 約 20 秒 | $0.21 |
| Claude 分析 | 摘要、待辦、期限 | 約 20 秒 | $0.06 |

從上傳到摘要出來大約 5 分半（中間還有一些排隊等待），逐字稿 11,096 字，總共不到 0.3 美元。

**最便宜的反而是 Whisper，真正花錢的是後面的 Claude 潤飾。** 如果你只要粗略的逐字稿自己看，到第 5 個設定就夠了，幾乎零成本；如果要拿去給別人看、或讓 AI 再整理成會議記錄，潤飾這一步很值得。逐字稿怎麼整理成決議和待辦，我另外寫了一篇實測和可以直接複製的 prompt：[**會議記錄 AI 實測：2.5 小時錄音整理成決議與待辦，附可直接複製的 prompt**](/posts/ai-meeting-notes/)。

## 錄音不想上傳雲端？在自己的電腦跑 Whisper

**可以，而且不用另外買顯卡。我在 24GB 的 MacBook Pro M5 上，用 whisper.cpp 跑 large-v3-turbo，一段 43 分鐘的錄音大約 2 分鐘轉完，記憶體最多用 2.7GB。**

上面的做法要把錄音傳到 Cloudflare。如果錄的是客戶會議、薪資、病歷這類不能外流的內容，就適合在自己的電腦上跑：模型下載一次之後，斷網也能轉，也沒有每天的免費額度限制。

### 安裝 whisper.cpp、下載模型（Mac）

[whisper.cpp](https://github.com/ggml-org/whisper.cpp) 是 Whisper 的 C/C++ 版本，可以用到 Mac 的 GPU，也內建 VAD。先用 [Homebrew](https://brew.sh/) 安裝，再下載兩個模型：

```bash
brew install whisper-cpp ffmpeg

mkdir -p ~/whisper-models && cd ~/whisper-models
# 語音辨識模型，約 1.6GB
curl -L -O https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-large-v3-turbo.bin
# VAD 模型，不到 1MB
curl -L -O https://huggingface.co/ggml-org/whisper-vad/resolve/main/ggml-silero-v6.2.0.bin
```

### 轉錄中文錄音

切換到錄音檔所在的資料夾，先轉成 16kHz 單聲道的 wav，再交給 `whisper-cli`：

```bash
ffmpeg -i meeting.m4a -ar 16000 -ac 1 -c:a pcm_s16le meeting.wav

whisper-cli \
  -m ~/whisper-models/ggml-large-v3-turbo.bin \
  -f meeting.wav -l zh \
  --prompt "以下是台灣的會議錄音逐字稿，使用繁體中文。" \
  --carry-initial-prompt \
  --vad -vm ~/whisper-models/ggml-silero-v6.2.0.bin \
  -otxt -osrt -of meeting
```

跑完會得到 `meeting.txt`（純文字）和 `meeting.srt`（有時間碼的字幕檔）。我測的 43 分鐘錄音是整段直接跑，沒有先切段。

### 怎麼讓本機的 Whisper 直接輸出繁體？

**用繁體中文寫提示詞、加上 `--carry-initial-prompt`，而且不要加 `-mc 0`。** 我拿兩段 43 分鐘的錄音比較，輸出的簡體比例是這樣（只計算簡繁寫法不同的字）：

| 設定 | 收音乾淨的對談 | 已經破音的錄音 |
|------|--------------|--------------|
| 提示詞 + `-mc 0` | 97% | 57% |
| 只有提示詞 | 1% | 51% |
| **提示詞 + `--carry-initial-prompt`** | **1%** | **1%** |

* **`-mc 0` 會讓提示詞失效。** 它是 whisper.cpp 用來關掉「參考前文」的參數，相當於前面 Cloudflare 設定的 `condition_on_previous_text: false`。Cloudflare 可以這樣設，搬到 whisper.cpp 卻會連提示詞一起關掉。
* **`--carry-initial-prompt` 是保險。** 它讓每一段辨識都重新帶入提示詞。錄音乾淨時有沒有加差不多，錄音品質差的時候，沒加會在中途變回簡體。

這組設定還會自己加上標點。最後還是可以過一次 OpenCC，把剩下的簡體字和中國用語換掉。

### 把人名、公司名寫進提示詞，專有名詞會準很多

**提示詞後面接上這場會出現的人名、公司名和術語，再搭配 `--carry-initial-prompt`，整場辨識都會參考這份名單。** 只要把上面指令的 `--prompt` 換成這樣：

```bash
--prompt "以下是台灣的會議錄音逐字稿，使用繁體中文。王小明、某某科技、毛利率、驗收。"
```

同一段 43 分鐘的對談，我用同樣的設定各跑一次，只差有沒有加名單：

| 錄音裡的詞 | 沒加名單 | 加了名單 |
|-----------|---------|---------|
| 來賓的公司名（出現 9 次） | 對 4 次 | 對 8 次 |
| 黃仁勳（出現 1 次） | 聽成「華文迅」 | 聽對 |

名單不用長，挑最重要的就好。whisper.cpp 的提示詞有長度上限，大約 224 個 token。加了名單也不是百分之百準確，人名和公司名還是要核對。

### 五種本機做法實測

我拿一段 43 分鐘、收音乾淨的公開 Podcast 對談，每次只跑一種做法：

| 做法 | 時間 | 記憶體峰值 | 簡體比例 | 結果 |
|------|------|-----------|---------|------|
| **whisper.cpp turbo**（上面的指令） | 115～143 秒 | 2.7GB | 1% | **正常，有標點** |
| mlx-whisper turbo，只設定語言 | 84 秒 | 5.9GB | — | **壞掉，大半都在重複「美女」** |
| mlx-whisper turbo，加提示詞、關掉前文參考 | 80 秒 | 5.1GB | 92% | 正常，要再轉繁體 |
| mlx-whisper large-v3，用 Python 呼叫，其他設定同上 | 287 秒 | 7.5GB | 2% | 正常，有個人名只有它聽對 |
| faster-whisper turbo（只用 CPU） | 602 秒 | 5.5GB | 98% | 正常，要再轉繁體 |

*測試日期 2026 年 12 月 17 日，MacBook Pro M5、24GB，提示詞都沒有加名單。whisper.cpp 跑了兩次，其他各一次，當作大概的量級就好。*

幾個心得：

* **[mlx-whisper](https://pypi.org/project/mlx-whisper/) 最快，但指令版要小心。** Whisper 原本有一個保護：發現自己一直重複，就換個參數重試。mlx-whisper 的指令版沒有打開這個保護，所以會整段卡在同一個詞。用 Python 呼叫 `mlx_whisper.transcribe()` 則是預設打開的。
* **large-v3 慢了一倍以上，準確度不一定值得。** 錄音裡提到黃仁勳，五種做法只有 large-v3 聽對，whisper.cpp 的 turbo 聽成「華文迅」。但來賓的公司名，每一種做法都有聽錯的時候。比起換大模型，把專有名詞寫進提示詞更划算。
* **錄音品質還是最重要。** 上面那段破音的錄音（公開的立法院質詢），用推薦的 whisper.cpp 設定跑，還是出現了約 17 秒的重複句。

**不是 Mac 怎麼辦？** 有 NVIDIA 顯卡的話，可以看 [faster-whisper](https://github.com/SYSTRAN/faster-whisper)，它也有 `vad_filter`、`initial_prompt` 這些設定。我只在 Mac 上用 CPU 跑過它，NVIDIA 上的速度沒有測。

### 本機還是 Cloudflare？

| 你的情況 | 建議 |
|---------|------|
| 錄音不能離開電腦 | **本機** |
| 一天要轉超過 3.5 小時，又不想付費 | **本機** |
| 想在手機上傳、讓伺服器自動處理 | **Cloudflare** |
| 電腦比較舊，或不想裝東西 | **Cloudflare** |

像我自己的 AI 助理，是手機錄完上傳、由伺服器自動處理，用的就是 Cloudflare。

要特別注意：**在本機轉錄，不代表整個流程都在本機。** 如果接著把逐字稿貼給 Claude 潤飾，內容還是會上雲端。真的不能外流的話，這一步就要自己校對，或交給本地模型。我測過用 Ollama 在同一台 MacBook 跑本地模型，哪些工作做得到、哪些還不行，寫在[**本地 AI Agent 實測**](/posts/local-ai-agent-ollama-pi/)；不過用本地模型潤飾逐字稿，我還沒有測過。

## 什麼情況不適合用 Whisper？

- **很需要標出說話者**：Whisper 做不到。可以考慮 OpenAI 的 `gpt-4o-transcribe-diarize`，或雅婷這類有說話者分辨的服務。
- **會議常常講台語**：國際模型普遍比較弱，台灣團隊做的雅婷會比較好。
- **要即時字幕**：這篇的做法是錄完再轉，即時的話要用串流型的模型。

## 常見問題

### OpenAI Whisper 有中文版嗎？

Whisper 沒有分「中文版」，同一個模型就支援中文在內的近百種語言。只是它的中文輸出常常是簡體，台灣使用者通常要再轉成繁體。

### Whisper 是免費的嗎？

是。模型本身是開源的，可以免費下載到自己的電腦上跑，沒有用量限制。不想自己裝的話，用 API 最方便：Cloudflare 免費方案每天約 214 分鐘不用錢，付費方案超過的部分再依用量計費。

### Whisper 要怎麼下載、安裝？需要顯卡嗎？

Mac 用 `brew install whisper-cpp` 安裝，再下載約 1.6GB 的 large-v3-turbo 模型就能跑，不用另外買顯卡。我的 MacBook Pro M5 轉 43 分鐘的錄音大約 2 分鐘。只用 CPU 也跑得動，但慢很多：同一台電腦用 faster-whisper 跑 CPU，要 10 分鐘。

### Whisper 中文輸出是簡體怎麼辦？

兩招一起用：`initial_prompt` 用繁體中文寫，引導它輸出繁體；最後再用 OpenCC 的 `cn` → `twp` 轉成台灣繁體和台灣慣用詞。在自己電腦上用 whisper.cpp 的話，提示詞要搭配 `--carry-initial-prompt`，而且不要加 `-mc 0`，我實測兩段錄音的簡體比例都只剩 1%。

### Whisper 可以分辨說話者嗎？

不行。Whisper 只會把聲音轉成文字。我在潤飾時會請 Claude「能明確看出是誰說話才標」，例如有人自我介紹或被點名，但這不是真正的說話者辨識。真的需要的話，要換有 diarization 功能的服務。

### 錄音檔很長、很大，可以直接傳嗎？

建議先用 ffmpeg 轉成 16kHz 單聲道、切成 10 分鐘一段。一小時的錄音轉完大約 15MB 左右，切成 6 段，每段 2.4MB 上下，傳起來穩定很多。

## 結語

會議記錄這件事，以前要嘛自己邊開會邊打字，要嘛事後聽錄音整理。現在用 Whisper 加上 Claude，一場 40 分鐘的會，幾分鐘就有可以核對的逐字稿和摘要，而且語音轉文字這段幾乎不用錢。

如果你也常常開會、又懶得整理會議記錄，希望這篇對你有一丁點兒的幫助～

延伸閱讀：

* [**我用 Claude Code 一天做出自己的 AI 助理：LINE、Gmail、會議錄音全收進來**](/posts/claude-code-ai-assistant-one-day/)（這篇的完整系統）
* [**本地 AI Agent 實測：Ollama + pi 在 24GB MacBook 能取代雲端嗎？**](/posts/local-ai-agent-ollama-pi/)
* [**MCP / Tools / Skills：AI Agent 的三種能力擴充**](/posts/mcp-tools-skills/)
* [**會議記錄 AI 實測：2.5 小時錄音整理成決議與待辦，附可直接複製的 prompt**](/posts/ai-meeting-notes/)

---

**喜歡這篇文章嗎？**

📧 [訂閱 Newsletter](https://homuchen.com/#/portal/signup) — 新文章直接寄到你信箱
🎬 [追蹤我的 YouTube](https://www.youtube.com/@homuchen-build-ai) — 看 AI / 工具實作影片
💬 [加我的 LINE](https://line.me/R/ti/p/@673duklg?oat_content=url&ts=04121539) — 有問題隨時問我
🧵 [追蹤 Threads](https://www.threads.net/@homuchen.build.ai) — 平常的工程隨筆

掰掰～👋
