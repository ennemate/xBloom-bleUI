# xBloom bleUI (v3.0.1)

<p align="center">
  <strong>Standalone Android App & Local Web Controller for xBloom Studio Coffee Machines</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Version-3.0.1-orange.svg" alt="Version 3.0.1">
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
  <img src="docs/img/dashboard-chart.png" alt="xBloom bleUI Real-time Brewing Dashboard Dual Chart" width="850">
  <br>
  <em>Real-time Water Pour & Coffee Yield Dual Curve Chart with Smart Flow Detection Pour Markers</em>
</p>

---

## What's New in v3.0.0

### Custom firmware that fits your machine to bleUI (optional)

<p align="center">
  <img src="docs/img/custom-firmware.png" alt="Custom firmware intro, reverse rotation per pour and machine-side schedule" width="850">
  <br>
  <em>Custom firmware intro, forward or reverse rotation for each pour, and a schedule the machine starts by itself</em>
</p>

**This firmware tailors your machine to xBloom bleUI.** Things that the app had to steer on a stock machine, or that were not possible at all, are now done by the machine itself. The advanced recipes and schedules you make in the app go onto the machine as they are, and it brews them as designed even with the app closed.

It is unofficial and you install it only if you want it. Without it, your machine works as before.

* **Reverse rotation per pour**: Choose which way the water circles for each pour, for example forward for the first and reverse for the second. Works with the ring and spiral patterns.
* **Advanced recipes in slots**: Save every setting to the machine's A/B/C slots, including the radius, direction and step time of each pour. Then brew without the app.
* **Schedules the machine starts itself**: The machine shows the time left and starts on its own. You can close the app. Leave the machine switched on. You can schedule up to 24 hours ahead.
* **Cold drip**: Drips unheated water 2 ml at a time over 3 to 8 hours. You can add a hot bloom first, and the fan stays off while it drips.
* **Radius per pour**: The machine changes the radius for each pour by itself, even with no app connected.
* **Grinder reverse**: Runs the grinder backwards for a moment after grinding to shake out leftover grounds. Off by default.
* **Spiral pattern**: Moves the same way as V300.

<p align="center">
  <img src="docs/img/cold-drip.png" alt="Cold drip editor" width="300">
  <br>
  <em>Cold drip editor</em>
</p>

To cancel a schedule or a cold drip on the machine, press the right knob, turn it to ✕ and press again.

#### Before you install

* xBloom did not make this firmware. You install it at your own risk, and it may void your warranty. Only a small number of machines have it installed so far.
* Connect the machine over Bluetooth, then go to **Settings → 🧪 xBloom Lab → Custom Firmware**. It takes about 3 minutes. **Do not switch the machine off while it installs.** If it loses power, it may not start again.
* This repository contains no firmware files. The app downloads the official V12.0D.530 from xBloom's server, checks it, adds the features and sends it to the machine. You can also use your own copy of the official file.
* You cannot install it on official firmware newer than V12.0D.530.
* You can go back to the official firmware in the same place.

### An easier dashboard v2

<p align="center">
  <img src="docs/img/dashboard-v2-slots.png" alt="Expanded quick brew slots, recipe order editing and rinse screen" width="850">
  <br>
  <em>Expanded quick brew, recipe order and rinse</em>
</p>

* **As many quick brew slots as you like**: Add rows of three. Swipe between rows, or tap **Expand** to see them all at once. Tea, cold drip and advanced recipes have an icon next to the number.
* **The same slots on every device**: Tablets and phones that open the PC server share the same quick brew slots. A change on one device shows on the others right away.
* **Rinse**: Switch the hot water card to **Rinse** to wet the filter with a spiral pour. It keeps its own temperature and volume.
* **Type the numbers**: Tap the hot water temperature or volume to type it. Hold − / + to change it quickly.
* **More screen sizes**: Cards no longer overlap on short screens such as Safari on an iPhone.

### Recipe order

* Put your recipes in the order you want. Tap **Edit order**, drag the handles and save. Every screen where you pick a recipe then uses that order. **By name** brings back the old order.

### Brew history

* On a PC, the server records each brew from start to finish. The record is kept even if you close the browser.

---

## What's New in v2.5.0

### Dashboard v2

<p align="center">
  <img src="docs/img/dashboard-v2.png" alt="Dashboard v2 home, brewing and hot water screens" width="850">
  <br>
  <em>A new screen to keep next to the machine (home, brewing, hot water)</em>
</p>

* Made for a tablet or spare phone that stands next to the machine. It also adapts to phones and PCs.
* Turn on **Use dashboard v2** in Settings. Each device has its own setting, and turning it off brings back the old screen.
* **Quick brew**: keep your favorite recipes ready to start, including recipes from the cloud.
* **Hot water**: pour only hot water at the temperature (40-95°C) and volume (20-500ml) you choose.
* **Scale and emergency stop**: watch the scale, zero it, and stop the machine with one tap at any time.
* **Timer and weather**: the timer rings when it ends. Pick a city to see its weather.

<p align="center">
  <img src="docs/img/dashboard-v2-clock.png" alt="Three clock screens of dashboard v2" width="850">
  <br>
  <em>Three clock screens for when the machine is idle</em>
</p>

* **Clock screen**: the dashboard turns into a clock when it is not in use. Choose the style in Settings. For this to happen automatically, turn on **Screen stays on**, which browsers do not allow when they open the PC server at an `http://192.168…` address.

### Cloud Recipe List

* View, import and delete the recipes saved in your official cloud account from Recipe Studio.

---

## What's New in v2.0.0

These features were added in v2.0.0. The data in the screenshots below is sample data.

### Advanced Recipes

<p align="center">
  <img src="docs/img/advanced-recipe.png" alt="Advanced recipe editor" width="820">
  <br>
  <em>Advanced recipe editor with a separate radius and step time for each pour</em>
</p>

* Set a **pour radius (L1 to L5)** for each pour. During the brew, the app switches to the next radius based on the water dispensed.
* Enter a **step time** instead of a wait: the time from the start of one pour to the start of the next. The machine's wait is what remains after the pour and any agitation (8 seconds per agitation).
* Choose a **default radius** in Settings. The app does not change the radius for normal recipes. **Pour Radius Calibration** widens or narrows the L1 to L5 radii.
* Official firmware V300 cannot change the radius during a brew, so only the first pour's radius applies. V500 or later is recommended.
* Turn on the advanced recipe option in Settings to use this.

### Tea Mode

<p align="center">
  <img src="docs/img/tea-mode.png" alt="Tea mode editor" width="820">
  <br>
  <em>Tea recipe editor for the Omni Brewer</em>
</p>

* Switch between coffee and tea in the Recipe Studio.
* One cup is 120 ml, the official app's standard. If the water you enter is below 120 ml, the app adds the rest automatically to trigger the drain.

### Report Card

<p align="center">
  <img src="docs/img/report-card.png" alt="Brewing report card" width="420">
  <br>
  <em>A report card made from a brew record</em>
</p>

* Add the bean, roastery and cup notes to a brew record and turn it into an image. Fields left blank do not appear on the card.
* On PC you can copy it to the clipboard or save a WebP file. On Android you can share it or save it to your gallery.

### Brew Comparison

<p align="center">
  <img src="docs/img/history-compare.png" alt="Brew comparison screen" width="700">
  <br>
  <em>Charts and parameters of two brew records compared</em>
</p>

* Pick two brew records to overlay their charts and see the differences in grind, yield and time.
* Load a recipe straight from a record or the comparison screen. Advanced recipes open in the advanced editor.

### Other Changes

* **Slot saving**: saves only the slot you choose and leaves the others alone.
* **Android**: supports everything above. On first launch it asks for the Nearby devices and Location permissions.
* **Recipe list**: the normal editor shows normal recipes, and the advanced editor shows advanced recipes.
* **Languages**: new screens and server messages are translated into 7 languages.

See the [release notes](https://github.com/ennemate/xBloom-bleUI/releases/tag/v2.0.0) for the full list (Korean).

---

## Introduction

**xBloom bleUI** connects your **xBloom Studio** coffee machine over Bluetooth Low Energy (BLE), allowing you to precisely control machine operations from your smartphone or PC and visualize real-time extraction telemetry (water temperature, water pour, coffee yield, extraction ratio) with dual live curves.

Starting with **v1.0.1**, it supports a **Standalone Android App (APK)** for direct control without a computer, alongside **Scheduled Auto-Brew**, **Bypass Water Control**, and **AI Recipe Extraction & Barista Tuning Guide**.

---

## Contributors & Credits

This project is built upon open-source community contributions.

| Profile | Contributor | Roles & Contributions |
| :---: | :---: | :--- |
| <a href="https://github.com/Janczykkkko"><img src="https://github.com/Janczykkkko.png" width="55" style="border-radius:50%;" alt="Janczykkkko"></a> | **[Janczykkkko](https://github.com/Janczykkkko)** | • Creator of the foundational **[xbloom-ble](https://github.com/Janczykkkko/xbloom-ble)** library & core BLE communication protocol |
| <a href="https://github.com/ennemate"><img src="https://github.com/ennemate.png" width="55" style="border-radius:50%;" alt="ennemate"></a> | **[ennemate](https://github.com/ennemate/xBloom-bleUI)** | • **xBloom bleUI** Standalone Android App (APK) & web UI development, scheduled brewing & AI recipe features |

---

## Features

### 1. 📱 Standalone Android Native App (APK)

<p align="center">
  <img src="docs/img/mobile-app-preview.png" alt="xBloom bleUI Standalone Android App Screen" width="380">
  <br>
  <em>Standalone Android Native App directly controlling the machine over BLE without a PC</em>
</p>

A dedicated native Android application (`APK`) that eliminates the need to turn on a PC, allowing you to control your xBloom Studio directly from your smartphone.

* **Complete PC Independence & Direct BLE Pairing**:
  * Powered by an embedded pure JavaScript xBloom BLE binary protocol engine (`protocol.js`) and mobile local backend.
  * Connects directly to your machine via Bluetooth upon opening the app—no Python server or PC relay required.
* **Official Cloud Account Sync**:
  * Log in with your official xBloom credentials directly inside the app to load personal cloud recipes or upload new creations.
* **Seamless Background Telemetry & Live Notifications**:
  * Turning off the screen or switching apps preserves the full extraction curve starting from 0s. The status bar notification displays real-time water pour and coffee yield updates.
* **Permanent Developer Signing**:
  * Pre-signed with an official developer key (`bleui-release.jks`) using Android APK Signature Scheme v2 for secure, hassle-free installation.
* **Mobile-Optimized Responsive UX**:
  * Single-row compact header, quick-glance status badges, and safe-area padding avoiding gesture bar interference.
* **Seamless Desktop Companion**:
  * Desktop users can continue enjoying the wide-screen experience via Windows Standalone Portable or standard web browsers.

---

### 2. ⏰ Wake-up Scheduled Auto-Brew

<p align="center">
  <img src="docs/img/auto-brew-modal.png" alt="Wake-up Scheduled Auto-Brew Modal" width="700">
  <br>
  <em>Scheduled time picker and morning brew pre-flight checklist</em>
</p>

An automated morning brew pipeline that wakes the machine up at your designated time to brew fresh specialty coffee.

* **Android Doze-Bypass Alarm & Screen Wake**:
  * Even in deep sleep (Doze mode) or with the screen locked, the native `AlarmManager` wakes the device on the exact second.
  * `BrewForegroundService` guarantees uninterruptible Bluetooth telemetry recording throughout the entire extraction.
* **Pre-flight Preparation Checklist**:
  * Provides an intuitive checklist reminder for coffee beans, cup placement, and water tank fill to ensure safe, unattended morning brewing.
* **One-shot Safety & History Archiving**:
  * Triggers once at the scheduled time and safely disarms upon completion.
  * Brew records automatically receive a `[⏰ Scheduled]` badge with full dual-curve graph data.
* **Desktop Background Scheduler**:
  * PC users running local home servers benefit from an automatic background scheduler executing at the scheduled time.

---

### 3. 🧊 Bypass Water Control & Dose Limit Removal

<p align="center">
  <img src="docs/img/bypass-water-studio.png" alt="Recipe Studio Bypass Water and Dose Settings" width="800">
  <br>
  <em>Bypass toggle dispensing water directly into carafe and large-dose 20g brewing settings</em>
</p>

Expands hardware motor control capabilities for advanced specialty coffee brewing recipes.

* **Hardware Bypass Water Delivery**:
  * Moves the dispenser off-center to deliver pure hot water straight into the server without passing through the coffee bed.
  * Perfect for concentration adjustment (clean cup), iced pour-overs, and Americano-style recipes.
* **Dose Limit Removal (20g / 40g Capacity)**:
  * Overcomes the traditional 18g limitation, enabling full-ratio recipes for 20g, 40g, and multi-cup brewing.

---

### 4. 🧠 Intelligent AI Recipe Extraction & Real-time AI Barista Lab

<p align="center">
  <img src="docs/img/ai-recipe-extract.png" alt="AI Recipe Extraction Modal" width="700">
  <br>
  <em>Auto-converts video links or recipe text into exact machine parameters</em>
</p>

<p align="center">
  <img src="docs/img/ai-barista-lab.png" alt="Real-time AI Barista Lab Modal" width="700">
  <br>
  <em>Evaluates extraction telemetry to diagnose flavor and apply one-click recipe adjustments</em>
</p>

Cutting-edge AI capabilities make specialty brewing intuitive and scientifically reproducible.

* **Link & Text AI Recipe Conversion**:
  * Paste a coffee brewing video URL, blog link, or clipboard screenshot: the AI transcribes speech/text into water temperatures, volumes, pour patterns, and intervals.
  * Automatically separates multi-recipe content (Hot vs Iced, 1-cup vs 2-cup).
  * Accurately converts grind descriptions and microns (µm) from popular grinders (Mahlkönig EK43, Comandante C40, Fellow Ode Gen 2) into exact xBloom physical clicks.
  * One-click import pushes all parameters directly into Recipe Studio.
* **Real-time AI Barista Lab**:
  * Share sensory feedback like *"a bit too bitter"* or *"needs more brightness"*; the AI evaluates actual **extraction time, water poured, and scale yield data** from your latest brew.
  * Offers tailored adjustments (grind tweaks, late-stage temperature drops, interval padding) applied via `[One-Click Patch]`.
* **Flagship Model Support**:
  * Supports **Google Gemini**, **OpenAI ChatGPT** and **Anthropic Claude**. Choose the model you want in Settings.
  * Gemini reads YouTube videos. If you use ChatGPT or Claude, add a Gemini key as well to have the video itself analyzed.
* **Physically Grounded Decision Layer**:
  * Pre-verified against bed resistance hydrodynamics and multi-turn dialing-in convergence benchmarks.

---

## Feature Comparison

| Feature Domain | Foundation Library (`xbloom-ble`) | **xBloom bleUI (v3.0.1)** |
| :--- | :--- | :--- |
| **Execution Platform** | Terminal CLI & TUI (Linux-focused) | **Standalone Android APK + Cross-platform PC Web Dashboard** |
| **PC Dependency** | PC Python environment required | **Smartphone Standalone (Direct BLE connection from phone)** |
| **Automated Brewing** | Not supported | **Wake-up Scheduled Auto-Brew (Doze-bypass & Background Completion)** |
| **Water Bypass** | Not supported | **Bypass water delivery & 20g/40g large-dose support** |
| **AI Capabilities** | Not supported | **Video/Web Link AI Recipe Extraction & Real-time AI Barista Lab** |
| **Extraction Visualization** | Terminal TUI real-time telemetry graph | **High-resolution Chart.js Dual Curves (Water vs Yield) & Smart Flow Markers** |
| **Hand-Drip Intervals** | Standard pause (`wait`) seconds | **Automatic cumulative interval tracking & overhead subtraction** |
| **Cloud Integration** | One-way recipe upload | **2-way cloud sync + Official Web Share URL generator & parser** |
| **Brew Log Archiving** | Session-only monitoring | **Permanent local history, interactive chart restoration, 1-click re-brew** |
| **Auto Update** | Manual git pull or re-download | **GitHub Release 1-click update with 100% user data preservation** |
| **Multilingual (i18n)** | English based | **Global 7 languages (Korean, English, Japanese, Traditional/Simplified Chinese, German, French)** |

---

## Interface Showcase

### 1. 📊 Real-time Brewing Dashboard
<p align="center">
  <img src="docs/img/dashboard-chart.png" alt="Real-time Brewing Dashboard Screen" width="800">
</p>

* **4 Live Metrics**: 0.1s refresh rate for Water Temp, Elapsed Time, Water Poured, and Yield Weight.
* **Dual Live Curves**: Simultaneous tracking of Water Pour and Coffee Yield with spline curve smoothing.
* **Smart Flow Detection Markers**: Accurately detects the exact moment water impacts the scale bed, pinning numbered markers (`1st 00:00`, `2nd 00:35`...).
* **Real-time Ratio Calculation**: Live brew ratio updating (e.g. `1 : 16.0`).
* **Emergency Stop Guard**: Immediate motor shut-off upon emergency button click while preserving BLE connection.

---

### 2. 🎛️ Recipe Studio
<p align="center">
  <img src="docs/img/recipe-studio.png" alt="Recipe Studio Editor" width="800">
</p>

* **Precision Grinder Control**: 1~80 clicks & 60~120 RPM control with real-time micron (`≈ 808 µm`) banner.
* **Pour Patterns**: Center, Ring, and Spiral rotation modes.
* **Smart Agitation**: Separate pre-pour leveling and post-pour agitation settings.
* **Hand-Drip Interval Sync**: Live hints showing actual pause times minus pouring duration.
* **YAML Compatibility**: Local file import and export.

---

### 3. 📋 Saved Recipes
<p align="center">
  <img src="docs/img/server-recipes.png" alt="Saved Recipes Modal" width="600">
</p>

* Manage, search, and recall saved recipes instantly.
* Remotely flash recipes into machine physical **A, B, C hardware buttons**.

---

### 4. ☁️ xBloom Cloud Sync & Web Sharing
<p align="center">
  <img src="docs/img/cloud-share.png" alt="Cloud Upload Success and Web Share Modal" width="600">
</p>

* 1-click sync with your official xBloom cloud account.
* Auto-generates official share URLs (`https://share-h5.xbloom.com/?id=...`).
* Paste any shared xBloom URL to import directly into the Studio.

---

### 5. 📜 Permanent Brew History Archive
<p align="center">
  <img src="docs/img/brew-history.png" alt="Brew History and Chart Restoration Modal" width="800">
</p>

* Archives every brew session, including emergency-stopped runs.
* Full dual-curve restoration with pour markers and 1-click recipe reload.

---

## 📦 Downloads & Releases

Choose the distribution suited for your setup:

| Edition | Recommended For | Download Link |
| :--- | :--- | :--- |
| **📱 Android Release APK**<br>*(Highly Recommended for Mobile ⭐)* | **Control without a PC directly from smartphone**<br>• Download APK & install directly on Android<br>• Fully signed with v2 Signature Scheme | [⬇️ Download APK (Releases)](https://github.com/ennemate/xBloom-bleUI/releases) |
| **🚀 Windows Standalone Portable**<br>*(Recommended for PC ⭐)* | **Zero Python setup required on Windows**<br>• Embedded Python 3.10 runtime & dependencies pre-packaged<br>• Unzip and double-click `run.bat` | [⬇️ Download Portable ZIP (Releases)](https://github.com/ennemate/xBloom-bleUI/releases) |
| **💻 Standard Source Edition**<br>*(Cross-platform)* | **Windows, macOS, Linux**<br>• Python 3.10+ installed<br>• Run via `git clone` or source ZIP | [⬇️ Source Code (ZIP / tar.gz)](https://github.com/ennemate/xBloom-bleUI/releases) |

---

## Quick Start

### System Requirements
* **Mobile**: Android 8.0 (Oreo) or higher with Bluetooth BLE
* **PC**: Windows 10/11, macOS, Linux (Bluetooth 4.2 / 5.0+ adapter required)
* **Machine**: xBloom Studio powered on and in range

---

### Method A. Install APK on Android (Recommended)
1. Open [Releases Page](https://github.com/ennemate/xBloom-bleUI/releases) on your smartphone.
2. Download **`xBloom-bleUI-release.apk`** and install.
3. Open the app and tap **[Connect BLE]** at the top right to discover and pair with your machine.
   On first launch the app asks for the Nearby devices and Location permissions. Allow them to connect to the machine.

---

### Method B. Windows Standalone Portable (PC Recommended)
1. Download `xBloom-bleUI-v3.0.1-Windows-Portable.zip` from [Releases](https://github.com/ennemate/xBloom-bleUI/releases).
2. Unzip into any directory.
3. Double-click **`run.bat`**.
   * The server starts automatically and opens your default browser at `http://localhost:8000`.

---

### Method C. Run from Source (Cross-Platform)
1. Clone the repository:
   ```bash
   git clone https://github.com/ennemate/xBloom-bleUI.git
   cd xBloom-bleUI
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the server:
   ```bash
   python run.py
   ```
4. Access `http://localhost:8000` in your browser.

---

### 🔄 Data-Safe Updates
* **1-Click Update**: Upgrade seamlessly via the top update notification badge or Settings (⚙️).
* **100% User Data Preserved**:
  * Updates never overwrite your user data:
    * 📂 `recipes/` (custom recipes)
    * 📄 `history.json` (all past extraction logs & dual curves)
    * ⚙️ `config.json` (themes, wallpaper, cloud settings)
    * 🐍 `python/` (embedded runtime in portable editions)
