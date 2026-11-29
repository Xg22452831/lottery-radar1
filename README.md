# AI 台灣彩券雷達 V1.0
靜態網站，無需 API 金鑰。沒有生成式 AI；使用統計演算法。歷史資料不能預測公平獨立開獎。
## iPhone 部署
1. 在 GitHub 建立公開 repository，名稱 lottery-radar，預設分支 main，可先加入 README。
2. 在 iPhone 檔案 App 解壓 ZIP。GitHub 網頁 Add file / Upload files 上傳 index.html、app.js、manifest.json、sw.js、update.py、README.md（README 若已建立可覆蓋）。
3. 自動部署與更新：GitHub 網頁 Add file / Create new file，分別輸入完整路徑 .github/workflows/pages.yml 與 .github/workflows/update.yml，將 ZIP 中同名檔案內容貼入後 Commit changes。若 iPhone 看不到隱藏資料夾，可使用 ZIP 內的兩份 workflow 文字副本。
4. Settings / Pages / Source 選 GitHub Actions。Actions / Deploy Pages / Run workflow，選 main，執行。
5. Actions / Update lottery data / Run workflow。成功時會寫入 data.json，並重新部署。每日排程約台灣21:30，GitHub 可能延遲。
6. Settings / Pages 取得網址，Safari 開啟後按載入網站資料；分享 / 加入主畫面。
## 替代方式
官方 https://www.taiwanlottery.com/lotto/history/result_download/ 下載年度 ZIP，解壓後匯入 CSV。支援 UTF-8、Big5，標題為遊戲名稱、期別、開獎日期、獎號1…、特別號或第二區。若官方欄位改名需要調整程式。資料不會上傳。
API 路徑來自公開開源文件，實際回傳結構尚未連線驗證。首次同步嘗試近12個月；後續近2個月。失敗保留既有資料。CSV 不保證期別連續；回測以已匯入紀錄為準。大樂透特別號、威力彩第二區不納入主區回測。未含獎金或獲利估計。
