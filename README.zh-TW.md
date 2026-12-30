# xBloom bleUI (v3.0.0)

<p align="center">
  <strong>專為 xBloom Studio 打造的獨立 Android 原生 App 與本機網頁控制器</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Version-3.0.0-orange.svg" alt="Version 3.0.0">
  <img src="https://img.shields.io/badge/Platform-Android%20APK%20%7C%20Web-blue.svg" alt="Platform Android and Web">
  <img src="https://img.shields.io/badge/Hardware-xBloom%20Studio-38bdf8.svg" alt="Hardware xBloom Studio">
  <img src="https://img.shields.io/badge/i18n-7_Languages-brightgreen.svg" alt="i18n Multilingual">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue.svg" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/License-GPLv3-blue.svg" alt="License GPLv3">
</p>

<p align="center">
  🌐 <strong>Language:</strong>
  <a href="README.md"><strong>한국어 (Korean)</strong></a> | 
  <a href="README.en.md"><strong>English</strong></a> | 
  <a href="README.ja.md"><strong>日本語</strong></a> | 
  <a href="README.zh-TW.md"><strong>繁體中文</strong></a>
</p>

<p align="center">
  <img src="docs/img/dashboard-chart.png" alt="xBloom bleUI 即時沖煮儀表板雙曲線圖" width="850">
  <br>
  <em>即時注水量 (Water Pour) 與杯中萃取液 (Coffee Yield) 雙曲線圖＆智慧流速感應注水標記</em>
</p>

---

## v3.0.0 新功能

### 讓機器貼合 bleUI 的自訂韌體（選用）

<p align="center">
  <img src="docs/img/custom-firmware.png" alt="自訂韌體說明、每次注水的反向旋轉與由機器啟動的預約畫面" width="850">
  <br>
  <em>自訂韌體說明、每次注水可選的正向與反向旋轉，以及由機器自行啟動的預約</em>
</p>

**這是讓機器更貼合 xBloom bleUI 的韌體。** 原廠機器需要由 App 控制，或根本做不到的事，改由機器自行完成。在 App 中製作的進階配方與預約會完整存入機器，即使關閉 App，也會照您的設計沖煮。

這是非官方韌體，只有需要的人才安裝。不安裝的話，機器的運作方式與現在相同。

* **每次注水的反向旋轉**：可為每次注水選擇水流旋轉的方向，例如第一次正向、第二次反向。適用於環形與螺旋模式。
* **將進階配方存入插槽**：每次注水的半徑、旋轉方向與步驟時間都能存入機器的 A/B/C 插槽。存好後不需開啟 App 即可沖煮。
* **由機器自行啟動的預約**：預約後機器螢幕會顯示剩餘時間，時間一到就自行啟動。App 可以關閉。機器電源需保持開啟，最多可預約 24 小時後。
* **冰滴**：每次滴下 2ml 未加熱的水，歷時 3 至 8 小時。可在開始前加入悶蒸，滴水期間風扇會關閉。
* **每次注水的半徑**：即使未連接 App，機器也會自行切換每次注水的半徑。
* **磨豆機反轉**：研磨結束後讓磨豆機短暫反轉，抖落殘留的咖啡粉。預設為關閉。
* **螺旋模式**：移動方式與 V300 相同。

<p align="center">
  <img src="docs/img/cold-drip.png" alt="冰滴編輯畫面" width="300">
  <br>
  <em>冰滴編輯</em>
</p>

若要在機器上取消預約或冰滴，請按下右側旋鈕，轉到 ✕ 後再按一次。

#### 安裝之前

* 這不是 xBloom 製作的韌體。安裝風險由使用者自行承擔，故障時可能無法享有保固。目前安裝過的機器也還不多。
* 以藍牙連接機器後，於 **設定 → 🧪 xBloom 實驗室 → 自訂韌體** 安裝。約需 3 分鐘。**安裝期間請勿關閉機器電源。** 若斷電，機器可能無法再次啟動。
* 本儲存庫不含任何韌體檔案。App 會從 xBloom 伺服器下載官方 V12.0D.530，確認後加入功能，再傳送到機器。也可以使用您自己的官方檔案。
* 官方韌體若比 V12.0D.530 更新，則無法安裝。
* 可在同一位置還原為官方韌體。

### 更好用的儀表板 v2

<p align="center">
  <img src="docs/img/dashboard-v2-slots.png" alt="展開的快速沖煮、調整配方順序與潤洗畫面" width="850">
  <br>
  <em>展開快速沖煮、調整配方順序、潤洗</em>
</p>

* **快速沖煮格數不限**：每次可新增一列三格。左右滑動切換，或按**展開**一次看到全部。茶、冰滴與進階配方的編號旁會顯示圖示。
* **所有裝置共用**：連到 PC 伺服器的平板與手機使用相同的快速沖煮。在一台裝置上修改，其他裝置也會立即更新。
* **潤洗**：將熱水卡片切換到**潤洗**，就會以螺旋方式注水潤濕濾紙。溫度與水量會與熱水分開記住。
* **直接輸入數字**：點一下熱水的溫度或水量即可輸入數字。按住 − / + 可快速調整。
* **更多螢幕尺寸**：在 iPhone Safari 等高度較短的畫面上，卡片也不會重疊。

### 調整配方順序

* 可依喜好排列配方。在**調整順序**中拖曳把手並儲存後，所有選擇配方的畫面都會使用相同順序，也可以改回**依名稱**排列。

### 沖煮紀錄

* 在 PC 上，伺服器會從頭到尾記錄每次沖煮。即使關閉瀏覽器，紀錄也會保留。

---

## v2.5.0 新功能

### 儀表板 v2

<p align="center">
  <img src="docs/img/dashboard-v2.png" alt="儀表板 v2 的主畫面、沖煮與熱水畫面" width="850">
  <br>
  <em>適合放在機器旁使用的新畫面（主畫面、沖煮中、熱水）</em>
</p>

* 適合將平板或閒置手機立在機器旁使用，在手機與 PC 上也會依螢幕大小調整。
* 在設定中開啟**使用儀表板 v2**即可切換。每台裝置可分別設定，關閉後會回到原本的畫面。
* **快速沖煮**：放上常用配方，隨時開始，也可以放雲端配方。
* **熱水**：設定溫度（40~95℃）與水量（20~500ml），只出熱水。
* **電子秤與緊急停止**：查看重量並歸零，隨時一鍵停止。
* **計時器與天氣**：計時結束時會發出聲音。選擇城市後會顯示天氣。

<p align="center">
  <img src="docs/img/dashboard-v2-clock.png" alt="儀表板 v2 的三種時鐘畫面" width="850">
  <br>
  <em>閒置時顯示的三種時鐘畫面</em>
</p>

* **時鐘畫面**：不使用時會變成時鐘，樣式可在設定中選擇。若要自動切換，請開啟**螢幕保持開啟**。以 `http://192.168…` 位址連到 PC 伺服器的瀏覽器無法使用此功能。

### 雲端配方清單

* 可在配方工作室查看、匯入及刪除官方雲端中自己的配方。

---

## v2.0.0 新功能

以下是 v2.0.0 新增的功能。畫面中的資料為範例。

### 進階配方

<p align="center">
  <img src="docs/img/advanced-recipe.png" alt="進階配方編輯畫面" width="820">
  <br>
  <em>可為每次注水分別設定半徑與步驟時間的進階配方編輯畫面</em>
</p>

* 可為每次注水設定不同的**半徑(L1~L5)**。萃取時會依出水量切換到下一次注水的半徑。
* 以**步驟時間**取代等待時間:從本次注水開始到下次注水開始的時間,扣除注水時間與攪拌時間(每次 8 秒)後就是機器的等待時間。
* 可在設定中選擇**預設半徑**。一般配方不會由 App 變更半徑。可用**注水半徑校準**放寬或縮小 L1~L5 的半徑。
* 官方韌體 V300 無法在萃取中變更半徑,僅套用第一次注水的半徑。建議使用 V500 以上版本。
* 在設定中開啟進階配方選項後即可使用。

### 茶模式

<p align="center">
  <img src="docs/img/tea-mode.png" alt="茶模式編輯畫面" width="820">
  <br>
  <em>Omni Brewer 專用的茶配方編輯畫面</em>
</p>

* 在配方工作室中切換咖啡與茶。
* 一杯以官方 App 標準的 120ml 計算。輸入的水量不足 120ml 時,會自動補上排水所需的水。

### 報告卡

<p align="center">
  <img src="docs/img/report-card.png" alt="沖煮報告卡" width="420">
  <br>
  <em>由萃取紀錄產生的報告卡</em>
</p>

* 在萃取紀錄中填寫咖啡豆、烘豆坊與杯測筆記後產生圖片。留空的欄位不會顯示在卡片上。
* PC 可複製到剪貼簿或儲存 WebP,Android 可分享或儲存到相簿。

### 萃取比較

<p align="center">
  <img src="docs/img/history-compare.png" alt="萃取比較畫面" width="700">
  <br>
  <em>比較兩筆萃取紀錄的圖表與參數</em>
</p>

* 選擇兩筆萃取紀錄,疊加圖表並以表格查看研磨度、萃取量與時間的差異。
* 可從比較畫面或紀錄直接載入配方。進階配方會在進階編輯器中開啟。

### 其他變更

* **插槽儲存**:只儲存所選的插槽,不影響其他插槽。
* **Android**:支援以上所有功能。首次啟動時會要求鄰近裝置與位置權限。
* **配方清單**:一般編輯器只顯示一般配方,進階編輯器只顯示進階配方。
* **多語言**:新增的畫面與伺服器訊息已翻譯為 7 種語言。

完整變更內容請見[發行說明](https://github.com/ennemate/xBloom-bleUI/releases/tag/v2.0.0)(韓文)。

---

## ☕ 專案簡介

**xBloom bleUI** 透過低功耗藍牙 (Bluetooth LE) 與精品咖啡機 **xBloom Studio** 建立連線，讓您可以在智慧型手機或電腦上遠端控制沖煮參數，並將萃取數據（水溫、注水量、萃取量、粉水比）以動態雙曲線圖即時呈現。

除了提供跨平台網頁介面外，亦支援無需電腦即可由手機直接連線的 **獨立 Android 原生 App (`APK`)**。結合預約自動沖煮、旁路給水 (Bypass) 控制、大容量粉量支援與 AI 配方輔助功能，提供更靈活便捷的手沖咖啡控制體驗。

---

## 👥 貢獻者與致謝 (Contributors & Credits)

本專案的持續演進仰賴開源社群的分享與合作。

| 個人頭像 | 貢獻者 | 角色與主要貢獻 |
| :---: | :---: | :--- |
| <a href="https://github.com/Janczykkkko"><img src="https://github.com/Janczykkkko.png" width="55" style="border-radius:50%;" alt="Janczykkkko"></a> | **[Janczykkkko](https://github.com/Janczykkkko)**<br>*(Original Author)* | • 原作 **[xbloom-ble](https://github.com/Janczykkkko/xbloom-ble)** 專案創始作者<br>• xBloom 藍牙通訊協定逆向工程與核心封包解析基礎建置 |
| <a href="https://github.com/ennemate"><img src="https://github.com/ennemate.png" width="55" style="border-radius:50%;" alt="ennemate"></a> | **[ennemate](https://github.com/ennemate/xBloom-bleUI)** | • **xBloom bleUI** 獨立 Android 原生 App (APK) 與跨平台全端架構設計<br>• 晨間預約自動沖煮（Android Doze 深度休眠喚醒與前景常駐服務）<br>• 旁路給水 (Bypass) 硬體控制與 20g/40g 大容量粉量配方流程<br>• AI 配方擷取與實測遙測連動 AI 咖啡師實驗室<br>• 網頁與行動端 Chart.js 即時雙曲線圖表與智慧流速感應注水標記<br>• 磨豆與注水計時器同步、手沖區間時間補償、官方雲端雙向同步 |

---

## 主要功能 (Core Features)

### 1. 📱 獨立 Android 原生 App (Standalone Android App)

<p align="center">
  <img src="docs/img/mobile-app-preview.png" alt="xBloom bleUI 行動 Android 獨立 App 畫面" width="380">
  <br>
  <em>無需電腦、由智慧型手機單獨直接透過藍牙控制機身的 Android 原生 App</em>
</p>

無需開啟電腦，只要在 Android 手機上安裝應用程式，即可獨立連線並控制咖啡機的正式原生安裝包（`APK`）。

* **完全脫離電腦，藍牙直接連線控制**:
  * 手機內部原生內建純 JavaScript 開發的 xBloom BLE 二進位通訊引擎（`protocol.js`）與行動端本機後端。
  * 啟動 App 即可一鍵搜尋並連線周圍的 xBloom Studio，無需 Python 伺服器中繼，隨時隨地完成即時沖煮、配方編輯與機器控制。
* **官方雲端帳號直接同步**:
  * 可在手機 App 內直接登入 xBloom 官方帳號，一鍵載入雲端專屬配方或將新創作上傳備份。
* **無縫後台遙測與即時通知**:
  * 萃取過程中即使關閉螢幕或切換應用，返回時也能完整還原從0秒累積至今的萃取曲線；狀態列通知可即時查看注水量與萃取量。
* **正式開發者簽章保護**:
  * 採用永久開發者金鑰（`bleui-release.jks`）與 Android APK Signature Scheme v2 完整簽署，安裝安全可靠。
* **行動端最佳化響應式介面**:
  * 針對手機螢幕寬度量身打造單行頂部導航列、清晰醒目的連線狀態徽章，以及防誤觸底部手勢導覽條的安全區域間距。
* **與桌面電腦使用者完美相容**:
  * 偏好大螢幕操作的使用者，依然可以透過 Windows 免安裝綠色便攜版或網頁瀏覽器，在電腦螢幕上享有同等流暢的完整功能。

---

### 2. ⏰ 晨間喚醒 無人預約自動沖煮 (Wake-up Scheduled Auto-Brew)

<p align="center">
  <img src="docs/img/auto-brew-modal.png" alt="預約自動沖煮設定彈窗" width="700">
  <br>
  <em>預約時間選擇器與晨間沖煮事前準備確認清單</em>
</p>

在忙碌早晨的指定時刻，咖啡機自動喚醒並為您沖煮好一杯新鮮香醇手沖咖啡的無人自動排程系統。

* **自動喚醒 Android Doze 深度休眠**:
  * 即使手機處於螢幕關閉、鎖定螢幕或深度休眠狀態，系統原生鬧鐘管理員（`AlarmManager`）仍能在設定時刻準時喚醒應用程式並啟動沖煮。
  * 沖煮過程中啟動前景常駐服務（`BrewForegroundService`），切換應用程式或關閉螢幕也不會中斷藍牙連線，確保即時數據完整紀錄。
* **晨間沖煮事前準備確認清單**:
  * 提供咖啡豆投放、咖啡杯就位與水箱加水的貼心確認提醒，協助您安心完成無人預約沖煮。
* **單次安全機制與歷史封存**:
  * 預約啟用後僅會在指定時間執行一次，沖煮完成後自動重設為待機狀態，防止誤觸重覆執行。
  * 沖煮完成時歷史記錄卡將自動標記 `[⏰ 預約]` 專屬徽章，完整雙曲線圖永久封存。
* **支援 PC 本機排程**:
  * 桌面電腦使用者亦可透過背景排程服務，在指定時間準確執行自動沖煮。

---

### 3. 🧊 旁路給水 (Bypass, 補水加水) 控制＆咖啡粉量 (Dose) 上限解除

<p align="center">
  <img src="docs/img/bypass-water-studio.png" alt="配方工作室旁路給水設定與粉量調整畫面" width="800">
  <br>
  <em>不經過濾杯、直接向分享壺注水的旁路給水開關與大容量咖啡粉設定</em>
</p>

為滿足更多精品手沖配方變化，全面拓展了咖啡機硬體馬達的控制自由度。

* **支援旁路給水 (Bypass)**:
  * 濾杯手臂移至側面，讓純熱水直接注入分享壺而不經過咖啡粉層，實現專業的 Bypass 補水加水流程。
  * 可在配方工作室中自由調配濃淡度（提升純淨度 Clean Cup）、冰咖啡萃取，或美式手沖配方。
* **解除粉量 (Dose) 上限 (20g / 40g 大容量)**:
  * 解除原先 18g 的輸入上限，支援 20g、40g 等雙人份或大容量沖煮配方，並維持精確的粉水比換算與傳輸。

---

### 4. 🧠 智慧 AI 配方擷取＆即時 AI 咖啡師實驗室

<p align="center">
  <img src="docs/img/ai-recipe-extract.png" alt="AI 影片與網頁連結配方解析彈窗" width="700">
  <br>
  <em>將咖啡沖煮影片連結或配方文字一鍵轉換為機器參數的 AI 解析彈窗</em>
</p>

<p align="center">
  <img src="docs/img/ai-barista-lab.png" alt="即時遙測數據連動 AI 咖啡師實驗室彈窗" width="700">
  <br>
  <em>根據真實萃取遙測數據診斷風味並一鍵套用配方修正</em>
</p>

結合先進 AI 語言模型，讓複雜專業的手沖配方調整變得無比簡單精準。

* **影片與網頁連結自動解析配方**:
  * 輸入咖啡教學影片連結或網頁網址，AI 會自動分析字幕與文章內容，提取水溫、水量、注水手法及間隔時間，轉換為標準配方。
  * 單篇內容若同時介紹熱沖、冰沖或不同人份，系統會智慧分拆，供您自由挑選。
  * 精確將 EK43、Comandante C40、Fellow Ode 等主流磨豆機刻度或微米（µm）數據換算為 xBloom 機身格數。
  * 點擊 `[載入至工作室]` 即可將全部參數一鍵填入編輯器。
* **即時 AI 咖啡師實驗室**:
  * 品嚐剛沖煮完的咖啡後，只需給予「尾韻偏苦」或「想增強果酸」等簡單回饋，AI 即可分析萃取原因。
  * 不僅僅是理論建議，更會結合剛剛完成的 **實際注水耗時、注水量、電子秤萃取率（歷史記錄）** 等實測數據精準診斷。
  * 咖啡師建議的修正方案（微調刻度、調降後段水溫、縮短間隔等），點擊 `[一鍵套用修復]` 即可直接寫入配方。
* **支援最新旗艦 AI 模型**:
  * 支援 **Google Gemini**、**OpenAI ChatGPT** 與 **Anthropic Claude**，可於設定面板中選擇想用的模型。
  * YouTube 影片由 Gemini 讀取。使用 ChatGPT 或 Claude 時，若同時登錄 Gemini 金鑰，也能分析影片內容。
* **經嚴謹萃取物理動態驗證**:
  * 包含增加粉量時的粉層水頭阻力力學、多輪修正收斂性等決策邏輯，皆預先通過驗證測試套件驗證。

---

## 功能比較表

| 功能範疇 | 底層通訊函式庫 (`xbloom-ble`) | **xBloom bleUI (v3.0.0)** |
| :--- | :--- | :--- |
| **執行平台** | 終端機命令列 CLI / TUI (Linux 為主) | **獨立 Android 原生 App (APK) ＋ 跨平台 PC 網頁儀表板** |
| **電腦依賴性** | 必須仰賴電腦 Python 環境 | **手機獨立運作（完全無需電腦，手機藍牙直接連線控制）** |
| **自動沖煮** | 不支援 | **晨間鬧鐘喚醒 無人預約自動沖煮（Doze 喚醒與背景無人完工）** |
| **補水控制** | 不支援 | **旁路給水 (Bypass) 與 20g/40g 大容量粉量支援** |
| **AI 智慧功能** | 不支援 | **影片/網址 AI 配方解析 ＆ 實測數據連動 AI 咖啡師實驗室** |
| **萃取動態視覺化** | 終端機 TUI 基礎遙測圖表 | **網頁/行動端高解析 Chart.js 雙曲線圖（注水量 vs 萃取液量）＆智慧流速標記** |
| **手沖區間間隔** | 機身標準等待(`wait`)秒數輸入 | **依總經過時間自動計算注水耗時補償，並轉換為精準待機時間** |
| **雲端同步** | 單向配方傳送 | **雙向同步 ＋ 官方網頁分享連結生成 ＋ 外部分享連結自動解析** |
| **沖煮歷史保存** | 僅即時階段監控 | **本機永久歷史封存、雙曲線圖完整重現、一鍵複製再沖** |
| **自動更新** | 手動 git pull 或重新下載 | **GitHub Releases 一鍵無損自動更新（使用者資料保留）** |
| **多國語系 (i18n)** | 英文為主 | **全球 7 種語系支援（繁體中文、簡體中文、日本語、한국어、English、Deutsch、Français）** |

---

## 主要功能與畫面導覽

### 1. 即時沖煮儀表板
<p align="center">
  <img src="docs/img/dashboard-chart.png" alt="即時沖煮儀表板畫面" width="800">
</p>

* **水溫 / 時間 / 注水量 / 萃取量 4 大即時數據**: 以 0.1 秒頻率接收機身遙測封包。
* **動態雙曲線圖表**: 即時繪製注水量 (Water Pour) 與杯中萃取量 (Coffee Yield)，支援平滑曲線運算。
* **智慧流速與電子秤注水標記**: 即使因加熱延遲或攪拌使出水時間推遲，系統能自動偵測電子秤重量增加的真實瞬間，在圖表上繪製垂直虛線與階段標籤（`1st 00:00`, `2nd 00:40`...）。
* **粉水比自動換算**: 依據即時給水量與咖啡粉量，自動更新當前粉水比（例如 `1 : 16.0`）。
* **緊急停止功能**: 遇到突發狀況時，一鍵立即停止機器動作並安全保留藍牙連線。

---

### 2. 配方工作室 (Recipe Studio)
<p align="center">
  <img src="docs/img/recipe-studio.png" alt="配方工作室編輯畫面" width="800">
</p>

* **精準磨豆機控制與微米(µm)換算標籤**: 刻度 (1~80 clicks) 與 RPM (60~120) 控制，輸入刻度時即時顯示對應微米顆粒尺寸提示（如 `≈ 808 µm`）。
* **豐富注水路徑**: 支援 Center（中心注水）、Ring（同心圓）、Spiral（螺旋外擴）等手法。
* **智慧攪拌 (Agitation)**: 注水前平整粉層攪拌 (`agitation_before`) 與注水後攪拌 (`agitation_after`) 獨立設定。
* **手沖區間精準同步**: 依據目標間隔自動扣除注水所需時間，並在步驟卡片即時顯示換算後的機身待機秒数。
* **標準 YAML 相容**: 支援本機檔案匯出與匯入備份。

---

### 3. 本機配方管理
<p align="center">
  <img src="docs/img/server-recipes.png" alt="伺服器儲存配方清單彈窗" width="600">
</p>

* 快速搜尋本機配方清單，隨時載入編輯或刪除過期配方。
* 遠端將常用配方直接燒錄寫入咖啡機頂部的 **A、B、C 實體快捷按鈕** 快閃記憶體中。

---

### 4. xBloom 官方雲端同步與網頁分享
<p align="center">
  <img src="docs/img/cloud-share.png" alt="雲端上傳成功與網頁分享連結彈窗" width="600">
</p>

* 登入官方帳號後，一鍵將自製配方上傳至 xBloom 官方雲端。
* 上傳成功即刻取得官方網頁分享連結（`https://share-h5.xbloom.com/?id=...`），可直接在瀏覽器預覽或複製給好友。
* 貼上其他咖啡師分享的連結，即可秒速匯入配方工作室。

---

### 5. 沖煮歷史與曲線還原
<p align="center">
  <img src="docs/img/brew-history.png" alt="沖煮歷史與曲線還原彈窗" width="800">
</p>

* 無論正常完成或中途緊急停止的沖煮數據，皆完整保存於本機資料庫。
* 點擊歷史卡片即可重現當時的注水線、萃取線、注水標記點、耗時與粉水比，並可點擊 **[載入此配方至工作室]** 再次沖煮。

---

## 下載與發行版本

請依據您的使用習慣與裝置挑選適合的版本：

| 發行版本 | 適用對象與推薦環境 | 下載連結 |
| :--- | :--- | :--- |
| **Android 正式發行版 APK**<br>*(行動裝置)* | **想擺脫電腦、僅用手機操作咖啡機的使用者**<br>• 下載 APK 檔案後於 Android 手機直接安裝<br>• 具備開發者簽章 (v2 Signature) | [⬇️ 下載 APK (Releases)](https://github.com/ennemate/xBloom-bleUI/releases) |
| **Windows 免安裝便攜版**<br>*(PC)* | **不想在電腦上配置 Python 的 PC 使用者**<br>• 完整內建 Python 3.10 嵌入式環境與必要函式庫<br>• 解壓縮後按兩下 `run.bat` 即可啟動 | [⬇️ 下載最新便攜版 (Releases)](https://github.com/ennemate/xBloom-bleUI/releases) |
| **原始碼發行版**<br>*(Cross-platform)* | **Windows、macOS、Linux 跨平台相容**<br>• 已安裝 Python 3.10+ 的開發者與使用者<br>• 透過 `git clone` 或下載 Source Code ZIP 直接啟動 | [⬇️ Source Code (ZIP / tar.gz)](https://github.com/ennemate/xBloom-bleUI/releases) |

---

## 快速開始

### 系統需求
* **行動端**: Android 8.0 (Oreo) 以上，支援 Bluetooth BLE 之智慧型手機
* **PC 端**: Windows 10/11, macOS, Linux (需具備 Bluetooth 4.2 / 5.0 以上藍牙接收器)
* **硬體設備**: xBloom Studio 已開機並處於連線有效範圍內

---

### 途徑 A. 在 Android 手機安裝 APK (行動端推薦)
1. 使用手機瀏覽器前往 [Releases 頁面](https://github.com/ennemate/xBloom-bleUI/releases)
2. 下載 **`xBloom-bleUI-release.apk`** 並依照指示安裝
3. 開啟 App，點選右上角的 **[藍牙連線]** 按鈕，系統將自動搜尋並直接連線附近的 xBloom Studio。
   首次啟動時會要求鄰近裝置與位置權限,允許後才能連線到機器。

---

### 途徑 B. 執行 Windows 免安裝便攜版 (PC 推薦)
1. 於 [Releases 頁面](https://github.com/ennemate/xBloom-bleUI/releases) 下載 `xBloom-bleUI-v3.0.0-Windows-Portable.zip`
2. 解壓縮至任意資料夾
3. 按兩下資料夾內的 **`run.bat`**
   * 內建的 Python 環境將自動帶起伺服器，並自動在預設瀏覽器開啟 `http://localhost:8000`。

---

### 途徑 C. 原始碼跨平台手動執行 (Windows / macOS / Linux)
1. 複製儲存庫或下載原始碼：
   ```bash
   git clone https://github.com/ennemate/xBloom-bleUI.git
   cd xBloom-bleUI
   ```
2. 安裝必要相依套件：
   ```bash
   pip install -r requirements.txt
   ```
3. 啟動伺服器（將自動開啟預設瀏覽器）：
   ```bash
   # 透過啟動腳本執行
   python run.py

   # 或直接以 uvicorn 啟動
   python server.py --host 0.0.0.0 --port 8000
   ```
4. 在瀏覽器中造訪 `http://localhost:8000`

---

### 版本更新與使用者資料安全保障

* **一鍵線上自動更新**: 網頁介面上方出現更新提示徽章或前往設定 (⚙️) 點擊 [檢查更新]，即可一鍵安全更新至最新發行版本。
* **使用者資料保留**:
  * 更新過程僅會替換原始碼與前端介面檔案，以下重要使用者資料不會被覆寫或刪除：
    * 📂 `recipes/` (自訂調配配方)
    * 📄 `history.json` (過去所有沖煮歷程與雙曲線圖數據)
    * ⚙️ `config.json` (主題、桌布、雲端帳號等偏好設定)
    * 🐍 `python/` (便攜版內建獨立執行環境)
