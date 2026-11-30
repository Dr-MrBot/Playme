<div align="center">

<img src="windows_app/assets/playme_logo.png" alt="Playme Logo" width="112" />

# Playme

### **Watch • Enjoy • Repeat**

*A cross-platform **Liquid Glass OTT Streaming Client** for **Windows** and **Android**, featuring unified multi-platform search, full-viewport playback, ad-banner & tracker cleanup, and hardware-accelerated H.264/HLS rendering.*

<p>
  <img src="https://img.shields.io/badge/Platform-Windows%2010%2F11%20%7C%20Android%207%2B-8B5CF6?style=flat-square" alt="Platforms" />
  <img src="https://img.shields.io/badge/Version-v1.0.0-EC4899?style=flat-square" alt="Version" />
  <img src="https://img.shields.io/badge/UI-Liquid%20Glass-7C3AED?style=flat-square" alt="UI" />
  <img src="https://img.shields.io/badge/Author-%40Dr--MrBot-10B981?style=flat-square" alt="Author" />
</p>

<br />

<!-- Direct Download Buttons -->
<p>
  <a href="https://github.com/Dr-MrBot/Playme/raw/main/Playme.apk">
    <img src="https://img.shields.io/badge/Download_for_Android-Playme.apk-8B5CF6?style=for-the-badge&logo=android&logoColor=white" alt="Download Playme for Android (.apk)" height="44" />
  </a>
  &nbsp;&nbsp;
  <a href="https://github.com/Dr-MrBot/Playme/raw/main/Playme.exe">
    <img src="https://img.shields.io/badge/Download_for_Windows-Playme.exe-EC4899?style=for-the-badge&logo=windows11&logoColor=white" alt="Download Playme for Windows (.exe)" height="44" />
  </a>
</p>

</div>

---

## Downloads

| Platform | Package | Size | Requirements | Direct Download |
| :--- | :--- | :--- | :--- | :--- |
| **Android** | `Playme.apk` (`app.playme.streaming`) | ~525 KB | Android 7.0+ (API 24+) | [**Download Playme.apk**](https://github.com/Dr-MrBot/Playme/raw/main/Playme.apk) |
| **Windows** | `Playme.exe` (x64 Portable) | ~19.5 MB | Windows 10 / 11 + WebView2 Runtime | [**Download Playme.exe**](https://github.com/Dr-MrBot/Playme/raw/main/Playme.exe) |

> **Android Install Tip:** After downloading `Playme.apk`, allow **"Install from Unknown Sources"** if prompted by Android package installer and open **Playme**.

---

## Screenshots

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/screenshots/hero-spotlight.jpg" alt="Playme Hero Spotlight & OTT Channels" />
      <br />
      <sub><b>Hero Spotlight & OTT Platforms Shelf</b></sub>
    </td>
    <td align="center" width="50%">
      <img src="docs/screenshots/browse-catalog.jpg" alt="Playme Franchise Catalog & Continue Watching" />
      <br />
      <sub><b>Franchise Shelves & Continue Watching</b></sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="docs/screenshots/title-details.jpg" alt="Playme Series Details & Season Selector" />
      <br />
      <sub><b>Series / Movie Sheet, Episodes & Seasons</b></sub>
    </td>
    <td align="center" width="50%">
      <img src="docs/screenshots/cinema-rows.jpg" alt="Playme Multi-Row Catalog Feed" />
      <br />
      <sub><b>Multi-Row Cinema Feed & Liquid Glass Top Dock</b></sub>
    </td>
  </tr>
</table>

---

## Key Features

- **Liquid Glass UI Architecture**
  - Frosted translucent midnight-violet glass panels (`backdrop-filter: blur(...) saturate(...)`), specular rim highlights, single unified top dock, and responsive layouts tailored separately for desktop widescreen and phone screens.
- **Unified Multi-OTT Search & Smart OTT Switcher (`Ctrl+K`)**
  - Search titles across **Netflix**, **Prime Video**, **Disney+ Hotstar**, and every discovered OTT platform in one modal (`ADSearch=true`) with platform filter tabs and instant **Popular Searches** chips.
  - Clicking a title that belongs to a different OTT automatically opens a **Cross-OTT Prompt Popup** showing the detected platform (`Switch to <OTT> & Watch`), plus an anytime **OTT Switcher** button in the top dock to jump between all OTT platforms cleanly.
- **Edge-to-Edge Fill Screen & Playback Controls**
  - Full-viewport video (`100vw × 100vh`) removing black 4-sided margins, defaulting to **Fill Screen (`cover`)** on Android with cutout-aware `SHORT_EDGES` immersive landscape display and a floating **Fill Screen / Fit Screen** (`V`) toggle, **Widescreen / Compact** view toggle, WebView zoom (`Ctrl +/-/0`), brightness slider, quick lock (`Ctrl+L`), mute (`M`), and `F11` fullscreen.
- **Mobile Pro OTT Dock (`Playme.apk`)**
  - Clean single-row floating glass bottom navigation (**Home | Series | Playme Logo | Movies | Setting | Dev**), immersive landscape video fullscreen handling (`onShowCustomView`), Android `DownloadManager` integration, and persistent cookies.
- **Client-Side Ad & Tracker Cleanup**
  - Strips client-side ad banners, tracker scripts, Telegram channel join prompts, and unwanted redirect popups across both Android `WebView` and Windows `CoreWebView2`.

---

## Architecture & Project Structure

```text
Playme/
├── Playme.apk                         # Signed Android APK (v2/v3, API 24–34)
├── Playme.exe                         # Portable Windows x64 executable (Edge WebView2)
├── API_DOCUMENTATION.md               # Endpoint & catalog API reference
├── README.md                          # Project documentation
├── docs/
│   └── screenshots/                   # Application showcase images
├── windows_app/                       # Windows desktop client (Python + Edge WebView2)
│   ├── main.py                        # WinForms / WebView2 host controller & native bridges
│   ├── playme_ui.py                   # Shared Liquid Glass CSS, Unified Search & Dev modal JS
│   ├── ui_html.py                     # Liquid Glass splash & offline/retry pages
│   ├── desktop_bridge.py              # Document-created WebView2 script injection helper
│   ├── discovery.py                   # Dynamic endpoint probe & download resolver
│   ├── Playme.spec                    # PyInstaller packaging spec
│   ├── requirements.txt               # Python dependencies
│   └── assets/                        # Transparent Playme logo, ICO, and dev avatar
└── android_app/                       # Native Java Android WebView client
    ├── build_apk.ps1                  # Direct SDK build pipeline (aapt2 + javac + d8 + apksigner)
    └── app/src/main/
        ├── AndroidManifest.xml
        ├── assets/                    # Synced Playme JS/HTML assets
        ├── java/app/playme/streaming/
        │   ├── MainActivity.java      # Edge-to-edge WebView, JS bridge & fullscreen video
        │   └── DiscoveryHelper.java   # Mirror probe & connectivity checks
        └── res/                       # Mipmap launcher icons (mdpi–xxxhdpi) & dark theme
```

---

## Build From Source

### Windows (`Playme.exe`)

```powershell
cd windows_app
pip install -r requirements.txt

# Run directly from source
python main.py

# Or bundle single-file Windows executable
cd ..
python -m PyInstaller --noconfirm --clean --windowed --onefile --name "Playme" `
  --icon "windows_app\assets\playme_icon.ico" `
  --add-data "windows_app\assets;assets" `
  --paths "windows_app" `
  --collect-all "webview" --collect-all "pythonnet" --collect-all "clr_loader" --collect-all "screen_brightness_control" `
  --exclude-module "PySide6" --exclude-module "shiboken6" `
  --distpath "." "windows_app\main.py"
```

### Android (`Playme.apk`)

Requires **Android SDK Build Tools 34.0.0** (`aapt2`, `d8`, `zipalign`, `apksigner`), **Android Platform 34**, and **JDK 17**:

```powershell
powershell -ExecutionPolicy Bypass -File "android_app\build_apk.ps1"
```

---

## Keyboard Shortcuts (Windows)

| Shortcut | Action |
| :--- | :--- |
| `Ctrl + K` | Open Unified All-OTT Search |
| `F11` / `Esc` | Toggle / Exit Fullscreen |
| `V` | Toggle Video **Fit / Cover** |
| `Space` / `←` / `→` | Play / Pause & Seek ±10s |
| `M` | Mute / Unmute Audio |
| `Ctrl + L` | Lock Screen Overlay |
| `Ctrl + +` / `-` / `0` | Zoom In / Out / Reset |
| `F5` / `Alt + ←` | Reload / Back |

---

## Developer

<table width="100%">
  <tr>
    <td width="110" align="center">
      <img src="windows_app/assets/dev_avatar.jpg" width="90" alt="MOHAMMAD FAHAD" style="border-radius: 50%;" />
    </td>
    <td>
      <h3>MOHAMMAD FAHAD (<code>@Dr-MrBot</code>)</h3>
      <p><b>Tech Entrepreneur • Full-Stack Developer • Python Programmer • Cybersecurity Student</b></p>
      <p>Building <b>FHIVO</b> — an accounting and business management platform. Passionate about secure web development, network defense, and practical software from the ground up.</p>
      <p>
        <a href="https://www.instagram.com/dr_mr.bot/"><img src="https://img.shields.io/badge/Instagram-%40dr__mr.bot-E4405F?style=flat-square&logo=instagram&logoColor=white" alt="Instagram" /></a>
        <a href="https://github.com/Dr-MrBot"><img src="https://img.shields.io/badge/GitHub-%40Dr--MrBot-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub" /></a>
        <a href="https://fhivo.com/"><img src="https://img.shields.io/badge/Website-fhivo.com-10B981?style=flat-square" alt="Website" /></a>
        <a href="mailto:gwsenior786@gmail.com"><img src="https://img.shields.io/badge/Email-gwsenior786%40gmail.com-3B82F6?style=flat-square&logo=gmail&logoColor=white" alt="Email" /></a>
      </p>
    </td>
  </tr>
</table>
