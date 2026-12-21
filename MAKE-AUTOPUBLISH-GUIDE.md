# Make.com 官方 API 24/7 全自動發圖到 Instagram 與 Threads 設定指南（$0 免費版）

背景定時任務無法在無前景視窗時開啟內建瀏覽器，但透過你已開通的免費 **Make.com（每月免費 1,000 次執行）** 接駁 Meta 官方 API，即可實現真正 **24 小時全自動發圖到 IG 與 Threads**，完全不需開瀏覽器！

---

## 第一步：將 IG 帳號切換為「專業帳號（創作者／商業）」（2 分鐘）
Meta 官方 API 要求帳號必須為專業帳號：
1. 手機打開 Instagram → 進入 `@aistackcalc.hk`（與 `@aistackcalc`）→ 右上角選單 → **帳號類型與工具** → **切換為專業帳號**（選「創作者」或「企業」皆可，完全免費）。

---

## 第二步：在 Make.com 建立免費自動發文流程（5 分鐘）
1. 登入你已開通的 [Make.com](https://eu1.make.com) → 點擊左側 **Scenarios** → **Create a new scenario**。
2. **第 1 個節點（觸發器）**：搜尋並選擇 **Webhooks** → **Custom webhook** → 點 **Add** 建立一個名為 `AIStackCalc Daily Post` 的 Webhook，複製產生的 `https://hook.eu1.make.com/xxxxx` 網址。
3. **第 2 個節點（Instagram 發文）**：按 `+` 新增 **Instagram for Business** → **Create a Photo Post**：
   - 授權連接你的 IG 帳號
   - **Photo URL**：映射 Webhook 傳入的 `imageUrlZh`（或英文帳號用 `imageUrlEn`）
   - **Caption**：映射 `zhCaption`（或 `enCaption`）
4. **第 3 個節點（Threads 發文，可選）**：按 `+` 新增 **HTTP / Threads** 模組，映射 `zhCaption` 與 `zhUrl`。
5. 點擊左下角 **Save** 並打開開關（**ON**）！

---

## 第三步：把 Webhook 網址貼進專案（10 秒）
打開 `data/make-webhook.json`，將剛才複製的網址填入：
```json
{
  "webhookUrl": "https://hook.eu1.make.com/你的專屬Webhook網址"
}
```
完成後，每天 **中午 12:00** 與 **晚上 8:00** 的背景自動化任務就會：
1. 自動挑選未發過的 AI 工具對比；
2. 生成繁體書面語與英文兩張 1:1 資訊圖卡並存檔至 `content-queue/ready-to-post/`；
3. 自動呼叫 `python scripts/push_to_make.py` 觸發 Make.com，全自動發布至 IG 與 Threads！
