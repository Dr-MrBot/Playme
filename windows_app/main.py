"""Playme Desktop — Windows Application powered by Microsoft Edge WebView2 & Liquid Glass UI."""

from __future__ import annotations

import ctypes
import json
import os
import sys
import threading
import webbrowser
from pathlib import Path
from typing import Optional
from urllib.parse import urlparse

import clr
import webview

from desktop_bridge import get_document_init_script
from discovery import (
    CUSTOM_UA_SUFFIX,
    DiscoveryResult,
    check_internet,
    discover_endpoints,
    resolve_download_url,
)
from ui_html import build_error_html, build_splash_html

clr.AddReference("System")
clr.AddReference("System.Windows.Forms")
import System
import System.Windows.Forms as WinForms


BASE_DESKTOP_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)
CUSTOM_USER_AGENT = f"{BASE_DESKTOP_UA}{CUSTOM_UA_SUFFIX}"


def resource_path(rel_path: str) -> str:
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, rel_path)


def get_app_storage_dir() -> Path:
    local_app_data = os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local")
    root = Path(local_app_data) / "PlaymeDesktop" / "webview2"
    root.mkdir(parents=True, exist_ok=True)
    return root


def get_downloads_dir() -> Path:
    dl = Path.home() / "Downloads"
    dl.mkdir(parents=True, exist_ok=True)
    return dl


def apply_dark_titlebar(hwnd: int) -> None:
    try:
        dwmapi = ctypes.windll.dwmapi
        val = ctypes.c_int(1)
        dwmapi.DwmSetWindowAttribute(hwnd, 20, ctypes.byref(val), ctypes.sizeof(val))
    except Exception:
        pass


class JsApi:
    """Clean JS-facing API object with no .NET/window public attributes for pywebview."""

    def __init__(self, controller: "DesktopController") -> None:
        self._ctrl = controller

    def rn_post_message(self, message: str) -> None:
        self._ctrl.rn_post_message(message)

    def retry_discovery(self) -> None:
        self._ctrl.start_discovery()

    def go_home(self) -> None:
        self._ctrl.go_home()

    def set_widescreen(self, enabled: bool) -> None:
        self._ctrl.set_widescreen(bool(enabled))

    def zoom_step(self, delta: float) -> None:
        self._ctrl.zoom_step(float(delta))

    def zoom_reset(self) -> None:
        self._ctrl.set_zoom(1.0)

    def set_brightness(self, pct: int) -> None:
        self._ctrl.set_brightness(int(pct))

    def set_muted(self, muted: bool) -> None:
        self._ctrl.set_muted(bool(muted))

    def open_downloads(self) -> None:
        self._ctrl.open_downloads()

    def toggle_fullscreen(self) -> None:
        self._ctrl.toggle_fullscreen()


class DesktopController:
    """Coordinates Edge WebView2 using non-blocking async UI dispatch."""

    def __init__(self, logo_path: str, avatar_path: str) -> None:
        self.logo_path = logo_path
        self.avatar_path = avatar_path
        self.window: Optional[webview.Window] = None
        self.discovery: Optional[DiscoveryResult] = None

        self._form = None
        self._browser = None
        self._wv2 = None
        self._core = None
        self._closing = False
        self._lock = threading.Lock()

        self._widescreen = True
        self._muted = False
        self._zoom = 1.0
        self._brightness = 100
        self._is_fullscreen = False
        self._was_max_before_fs = True
        self._status_text = "Connecting..."
        self._status_ok = True
        self._show_bar = False

    def _run_on_ui(self, fn) -> None:
        form = self._form
        if self._closing or form is None:
            return
        try:
            if form.IsDisposed:
                return
            if form.InvokeRequired:
                form.BeginInvoke(System.Action(fn))
            else:
                fn()
        except Exception:
            pass

    def _exec_js(self, script: str) -> None:
        def _do() -> None:
            if self._closing or self._core is None:
                return
            try:
                self._core.ExecuteScriptAsync(script)
            except Exception:
                pass

        self._run_on_ui(_do)

    def _navigate_url(self, url: str) -> None:
        def _do() -> None:
            if self._closing or self._core is None:
                return
            try:
                self._core.Navigate(url)
            except Exception:
                pass

        self._run_on_ui(_do)

    def _render_html(self, html_content: str) -> None:
        def _do() -> None:
            if self._closing or self._core is None:
                return
            try:
                self._core.NavigateToString(html_content)
            except Exception:
                pass

        self._run_on_ui(_do)

    def _sync_state_to_page(self) -> None:
        state = {
            "widescreen": self._widescreen,
            "muted": self._muted,
            "zoomPct": int(round(self._zoom * 100)),
            "brightness": self._brightness,
            "fullscreen": self._is_fullscreen,
            "statusText": self._status_text,
            "statusOk": self._status_ok,
            "showBar": self._show_bar,
            "isMobile": False,
        }
        self._exec_js(
            f"if (window.__PM_APPLY_HOST_STATE__) window.__PM_APPLY_HOST_STATE__({json.dumps(state)});"
        )

    def show_toast(self, title: str, msg: str, color: str = "#ef4444", duration_ms: int = 4500) -> None:
        self._exec_js(
            f"if (window.__PM_SHOW_TOAST__) window.__PM_SHOW_TOAST__({json.dumps(title)}, {json.dumps(msg)}, {json.dumps(color)}, {duration_ms});"
        )

    def rn_post_message(self, message: str) -> None:
        if not isinstance(message, str):
            return
        if message.startswith("downloadStart"):
            dl_path = message.replace("downloadStart=", "", 1).strip()
            if dl_path:
                self._start_resolved_download(dl_path)
        elif message == "rotate_landscape":
            if not self._is_fullscreen:
                self.toggle_fullscreen()
        elif message == "rotate_portrait":
            if self._is_fullscreen:
                self.toggle_fullscreen()

    def go_home(self) -> None:
        if self.discovery:
            self._show_bar = True
            self._navigate_url(self.discovery.target_url)
        else:
            self.start_discovery()

    def set_widescreen(self, enabled: bool) -> None:
        self._widescreen = enabled

    def zoom_step(self, delta: float) -> None:
        self.set_zoom(self._zoom + delta)

    def set_zoom(self, factor: float) -> None:
        self._zoom = round(max(0.6, min(2.0, factor)), 2)

        def _do() -> None:
            if self._closing or self._wv2 is None:
                return
            try:
                self._wv2.ZoomFactor = self._zoom
            except Exception:
                pass

        self._run_on_ui(_do)
        self._sync_state_to_page()

    def set_brightness(self, pct: int) -> None:
        pct = max(20, min(100, pct))
        self._brightness = pct

        def _worker() -> None:
            applied_hw = False
            try:
                import screen_brightness_control as sbc

                sbc.set_brightness(pct)
                applied_hw = True
            except Exception:
                applied_hw = False

            level = 1.0 if applied_hw else (pct / 100.0)
            self._exec_js(f"if (window.__PM_SET_DIM__) window.__PM_SET_DIM__({level});")

        threading.Thread(target=_worker, daemon=True).start()

    def set_muted(self, muted: bool) -> None:
        self._muted = muted

        def _do() -> None:
            if self._closing or self._core is None:
                return
            try:
                self._core.IsMuted = self._muted
            except Exception:
                pass

        self._run_on_ui(_do)

    def open_downloads(self) -> None:
        def _worker() -> None:
            try:
                os.startfile(str(get_downloads_dir()))
            except Exception:
                pass

        threading.Thread(target=_worker, daemon=True).start()

    def toggle_fullscreen(self) -> None:
        def _do() -> None:
            if self._closing or self._form is None or self._form.IsDisposed:
                return
            try:
                entering = not bool(getattr(self._form, "is_fullscreen", self._is_fullscreen))
                if entering:
                    self._was_max_before_fs = (
                        self._form.WindowState == WinForms.FormWindowState.Maximized
                    )
                self._form.toggle_fullscreen()
                self._is_fullscreen = bool(getattr(self._form, "is_fullscreen", entering))
                if not self._is_fullscreen and self._was_max_before_fs:
                    self._form.WindowState = WinForms.FormWindowState.Maximized
                self._sync_state_to_page()
                if self._is_fullscreen:
                    self.show_toast(
                        "Fullscreen Mode",
                        "Move cursor to top edge for controls, or press F11 / Esc to exit.",
                        "#ef4444",
                        2600,
                    )
            except Exception:
                pass

        self._run_on_ui(_do)

    def on_shown(self) -> None:
        if not self.window:
            return
        self._form = self.window.native
        self._browser = getattr(self._form, "browser", None)
        self._wv2 = getattr(self._form, "webview", None)

        def _init_ui() -> None:
            if self._form is None or self._form.IsDisposed:
                return
            try:
                apply_dark_titlebar(self._form.Handle.ToInt32())
                self._form.WindowState = WinForms.FormWindowState.Maximized
            except Exception:
                pass

            if self._wv2 is not None:
                if self._wv2.CoreWebView2 is None:
                    self._wv2.CoreWebView2InitializationCompleted += (
                        lambda s, a: self._configure_core(s.CoreWebView2)
                    )
                else:
                    self._configure_core(self._wv2.CoreWebView2)

        self._run_on_ui(_init_ui)
        self.start_discovery()

    def on_closing(self) -> None:
        self._closing = True
        self._core = None

    def _configure_core(self, core) -> None:
        if core is None or self._core is core or self._closing:
            return
        self._core = core
        settings = core.Settings
        settings.UserAgent = CUSTOM_USER_AGENT
        settings.IsStatusBarEnabled = False
        settings.AreDefaultContextMenusEnabled = False
        settings.AreDevToolsEnabled = False
        settings.IsZoomControlEnabled = True

        core.AddScriptToExecuteOnDocumentCreatedAsync(
            get_document_init_script(self.logo_path, self.avatar_path)
        )

        def _on_html_fs(sender, args) -> None:
            if self._closing:
                return
            want_fs = bool(sender.ContainsFullScreenElement)
            if want_fs != self._is_fullscreen:
                self.toggle_fullscreen()

        core.ContainsFullScreenElementChanged += _on_html_fs

        def _on_nav_completed(sender, args) -> None:
            if self._closing:
                return
            try:
                src = str(sender.Source or "")
                if not args.IsSuccess and src.startswith("http"):
                    status = str(args.WebErrorStatus)
                    if "OperationCanceled" not in status:
                        self._handle_navigation_error()
                        return
                self._sync_state_to_page()
            except Exception:
                pass

        core.NavigationCompleted += _on_nav_completed

        ad_hosts = (
            "googlesyndication", "doubleclick", "whos.amung.us", "adservice.google",
            "popads", "propellerads", "adsterra", "hilltopads", "onclickads",
            "monetag", "exoclick", "adcash", "trafficjunky", "juicyads", "popcash",
            "t.me/", "telegram.me/",
        )

        def _is_ad_url(raw: str) -> bool:
            low = (raw or "").lower()
            return any(tok in low for tok in ad_hosts)

        def _on_nav_starting(sender, args) -> None:
            if self._closing:
                return
            try:
                uri = str(args.Uri or "")
                if _is_ad_url(uri):
                    args.Cancel = True
            except Exception:
                pass

        core.NavigationStarting += _on_nav_starting

        def _on_new_window(sender, args) -> None:
            if self._closing:
                return
            try:
                uri = str(args.Uri or "")
                low = uri.lower()
                args.Handled = True
                if _is_ad_url(low):
                    return
                if "github.com" in low or "fhivo.com" in low or "instagram.com" in low or "userver." in low or low.startswith("mailto:"):
                    webbrowser.open(uri)
                elif low.startswith("https://") or low.startswith("http://"):
                    if self.discovery and urlparse(self.discovery.target_url).netloc.lower() == urlparse(uri).netloc.lower():
                        self._navigate_url(uri)
                    else:
                        webbrowser.open(uri)
            except Exception:
                pass

        core.NewWindowRequested += _on_new_window

        def _on_download_starting(sender, args) -> None:
            if self._closing:
                return
            try:
                dl_op = args.DownloadOperation
                filename = os.path.basename(args.ResultFilePath or "playme_download")
                target_path = str(get_downloads_dir() / filename)
                args.ResultFilePath = target_path
                args.Handled = True
                self.show_toast("Downloading", f"Saving to Downloads: {filename}", "#38bdf8", 0)

                def _on_state(op, _ev) -> None:
                    if self._closing:
                        return
                    st = str(op.State)
                    if "Completed" in st:
                        self.show_toast("Download Complete", f"Saved: {filename}", "#22c55e", 5500)
                    elif "Interrupted" in st:
                        self.show_toast("Download Failed", filename, "#ef4444", 5000)

                dl_op.StateChanged += _on_state
            except Exception:
                pass

        if self._browser is not None:
            try:
                core.DownloadStarting -= self._browser.on_download_starting
            except Exception:
                pass
        core.DownloadStarting += _on_download_starting

        if self.discovery is not None:
            self._show_bar = True
            self._navigate_url(self.discovery.target_url)

    def on_loaded(self) -> None:
        self._sync_state_to_page()

    def _handle_navigation_error(self) -> None:
        def _worker() -> None:
            online = check_internet()
            self._show_bar = False
            self._status_text = "Offline" if not online else "Server Error"
            self._status_ok = False
            self._render_html(build_error_html(offline=not online, avatar_path=self.avatar_path))

        threading.Thread(target=_worker, daemon=True).start()

    def start_discovery(self) -> None:
        with self._lock:
            self._show_bar = False
            self._status_text = "Connecting..."
            self._status_ok = True
        self._render_html(
            build_splash_html(self.logo_path, self.avatar_path, "Connecting to Playme servers...")
        )

        def _worker() -> None:
            res = discover_endpoints(timeout=5.0)
            if self._closing:
                return
            if res is not None:
                self.discovery = res
                host = urlparse(res.target_url).netloc or "Connected"
                self._status_text = f"Live • {host}"
                self._status_ok = True
                self._show_bar = True
                self._navigate_url(res.target_url)
                return

            online = check_internet()
            if self._closing:
                return
            self._show_bar = False
            self._status_text = "Offline" if not online else "Server Error"
            self._status_ok = False
            self._render_html(build_error_html(offline=not online, avatar_path=self.avatar_path))

        threading.Thread(target=_worker, daemon=True).start()

    def _start_resolved_download(self, dl_path: str) -> None:
        if not self.discovery:
            return
        self.show_toast(
            "Download in Progress",
            "Resolving download mirror (may take up to 30 sec)...",
            "#38bdf8",
            0,
        )

        def _worker() -> None:
            ok, url_or_title, msg = resolve_download_url(
                dl_path,
                self.discovery.stream_sources,
                self.discovery.stape_url,
                CUSTOM_USER_AGENT,
            )
            if self._closing:
                return
            if not ok:
                self.show_toast(url_or_title, msg, "#ef4444", 6000)
                return
            self.show_toast("Download Starting", "Opening download in your browser...", "#22c55e", 5000)
            webbrowser.open(url_or_title)

        threading.Thread(target=_worker, daemon=True).start()


def focus_existing_instance() -> bool:
    try:
        kernel32 = ctypes.windll.kernel32
        user32 = ctypes.windll.user32
        mutex = kernel32.CreateMutexW(None, False, "Local\\PlaymeDesktopSingleInstance")
        if kernel32.GetLastError() == 183:
            hwnd = user32.FindWindowW(None, "Playme")
            if hwnd:
                user32.ShowWindow(hwnd, 9)
                user32.SetForegroundWindow(hwnd)
            return True
        globals()["_INSTANCE_MUTEX"] = mutex
    except Exception:
        pass
    return False


def main() -> int:
    if focus_existing_instance():
        return 0
    webview.settings["OPEN_EXTERNAL_LINKS_IN_BROWSER"] = True
    webview.settings["ALLOW_DOWNLOADS"] = True

    logo_path = resource_path(os.path.join("assets", "playme_logo.png"))
    avatar_path = resource_path(os.path.join("assets", "dev_avatar.jpg"))
    icon_path = resource_path(os.path.join("assets", "playme_icon.ico"))

    controller = DesktopController(logo_path, avatar_path)
    window = webview.create_window(
        "Playme",
        html=build_splash_html(logo_path, avatar_path),
        js_api=JsApi(controller),
        width=1366,
        height=840,
        min_size=(920, 600),
        background_color="#070412",
        resizable=True,
    )
    controller.window = window
    window.events.shown += controller.on_shown
    window.events.loaded += controller.on_loaded
    window.events.closing += controller.on_closing

    webview.start(
        gui="edgechromium",
        user_agent=CUSTOM_USER_AGENT,
        private_mode=False,
        storage_path=str(get_app_storage_dir()),
        icon=icon_path if os.path.isfile(icon_path) else None,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
