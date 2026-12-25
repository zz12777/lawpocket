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


## 法條全文資料（laws.js）

- `laws.js` 收錄 13 部法律的全文（約 3,500 條），由 `tools/build_laws.py` 從**全國法規資料庫開放資料**產生。
  - 來源：法務部「中文法規_法律資料檔」，https://data.gov.tw/dataset/18289
  - 授權：政府資料開放授權條款－第1版，使用時須註明出處（網站首頁「LawPocket 怎麼運作？」已註明）。
- 收錄的法律：民法、著作權法、商標法、營業秘密法、消費者保護法、個人資料保護法、公平交易法、民事訴訟法、鄉鎮市調解條例、法律扶助法、勞動基準法、商業登記法、公司法。
- **上傳 GitHub 時，`index.html` 和 `laws.js` 要放在同一層。** 少了 laws.js，網站仍可運作，但只會用內建的 20 條節錄。
- 更新方式（資料每月更新）：
  1. 下載最新的 ZIP，解壓出 `FalV.xml`。
  2. 執行 `python3 tools/build_laws.py FalV.xml`。
  3. 把新的 `laws.js` 上傳到 GitHub。
- 命令類法規（例如「通訊交易解除權合理例外情事適用準則」）不在這個檔案內，仍使用 index.html 內建的條文，需要人工核對。

## PDF 讀取（vendor/pdfjs）

- `vendor/pdfjs/` 是 Mozilla 的 pdf.js（v3.11.174，Apache-2.0，授權見同資料夾的 LICENSE），用來在瀏覽器讀出 PDF 文字、遮罩個資後才送給 AI。
- 上傳 GitHub 時，`vendor/pdfjs/` 要和 `index.html` 放在同一層。少了這個資料夾，上傳 PDF 會被當成讀不到文字，先提醒使用者再原樣送出。
