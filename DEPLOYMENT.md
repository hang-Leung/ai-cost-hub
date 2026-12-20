# 零成本部署與變現上線指南（HK$0 啟動）

本專案採用**零依賴 Python 3.11 靜態網站架構**，唔需要裝 Node.js、唔需要資料庫，免費託管上 Cloudflare Pages 即享無限流量同全球 CDN。

---

## 第一步：免費部署上 Cloudflare Pages（5 分鐘）
1. 註冊免費 [GitHub](https://github.com) 帳號，建立一個新 Repo（例如 `ai-cost-hub`），將本資料夾 Push 上去。
2. 註冊免費 [Cloudflare](https://dash.cloudflare.com) 帳號 → 左側選 **Workers & Pages** → **Create** → **Pages** → **Connect to Git**。
3. 揀你嘅 `ai-cost-hub` Repo，填寫以下建置設定：
   - **Build command**: `python3 build.py`
   - **Build output directory**: `dist`
4. 按 **Save and Deploy**！30 秒內就會獲得免費 HTTPS 網址（例如 `https://ai-cost-hub.pages.dev`）。
5. 之後每次修改資料並 Push 上 GitHub，網站就會**全自動重新建置同上線**。

---

## 第二步：提交 Google Search Console 搶雙語 SEO 流量（3 分鐘）
1. 打開 `data/site-config.json`，將 `baseUrl` 改成你實際嘅 `https://xxx.pages.dev`（日後買咗 `.com` 域名再改）。
2. 重新 `python build.py` 並 Push 上 GitHub。
3. 登入 [Google Search Console](https://search.google.com/search-console) → 新增資源 → 驗證後，喺左側 **Sitemaps** 提交：
   `https://你的網址/sitemap.xml`
4. Google 會自動索引你全部 **130+ 個英文＋繁中長尾對比與替代方案頁面**。

---

## 第三步：接駁高分潤聯盟行銷（20%–50% 持續月費分潤）
以下 4 個聯盟計劃新手最易批核、佣金最高：
1. **Make.com Partner**（20% 持續分潤 24 個月）
2. **n8n Affiliate**（30% 持續分潤 12 個月）
3. **ElevenLabs Partner**（22% 持續分潤 12 個月）
4. **Notion Partner**（首年 50% 持續分潤）

攞到你嘅專屬推薦連結後，只需要修改 **一個檔案**：`data/affiliates.json`，然後 Push 上 GitHub，全站 130+ 頁嘅按鈕就會自動套用你嘅分潤連結！

---

## 第四步：接駁 B2B 免費評估預約連結
打開 `data/site-config.json`，將 `b2bBookingUrl` 改成你嘅 **Calendly 免費預約連結** 或 **WhatsApp Business 連結**（例如 `https://wa.me/852XXXXXXXX?text=想免費評估AI自動化方案`），網站底部嘅 B2B 橫幅就會自動幫你將訪客轉化做高單價 B2B 客戶。
