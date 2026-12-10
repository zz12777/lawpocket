# LawPocket 口袋法務

一人公司的 AI 隨身法務部｜2026 NextWave：AI 法創黑客松｜NYCU LexLab

- 作品網頁：`index.html`（單一檔案，直接用瀏覽器打開即可）
- 修改紀錄：[CHANGELOG.md](CHANGELOG.md)

## 線上預覽（GitHub Pages）

到 repo 的 **Settings → Pages**，Source 選 `Deploy from a branch`，Branch 選 `main`、資料夾選 `/ (root)`，按 Save。
約一分鐘後，網址會是：`https://zz12777.github.io/lawpocket/`

## AI 模式

網頁右上角「AI 設定」輸入 Google Gemini API 金鑰即可啟用（[取得金鑰](https://aistudio.google.com/apikey)）。
金鑰只存在使用者自己的瀏覽器，**請勿把金鑰寫進程式碼或上傳到 GitHub**。
沒有金鑰時，網頁會使用範例資料與關鍵字比對，並清楚標示。

## 離線顯示

樣式與圖示已打包在 `index.html` 內，沒有網路也能正常顯示（AI 功能仍需網路）。
新增 Tailwind class 後，請執行 `tools/rebuild_css.py` 重新產生樣式。

> 本系統提供法律資訊與文件輔助，不取代律師正式法律意見。
