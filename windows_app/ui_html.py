"""Liquid Glass HTML screens for Playme splash and offline/server-error states."""

from __future__ import annotations

import html as html_lib
from playme_ui import DEV_INFO, file_to_data_uri


_BASE_BG_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
    width: 100%; height: 100%;
    background: #070412;
    color: #f8fafc;
    font-family: "Segoe UI Variable", "Segoe UI", system-ui, sans-serif;
    display: flex; align-items: center; justify-content: center;
    overflow: hidden;
    user-select: none;
    position: relative;
}
.orb {
    position: fixed;
    border-radius: 50%;
    filter: blur(95px);
    opacity: 0.55;
    pointer-events: none;
    animation: floatOrb 10s ease-in-out infinite alternate;
}
.orb.violet {
    width: 460px; height: 460px;
    background: radial-gradient(circle, #8b5cf6, transparent 70%);
    top: -120px; left: 8%;
}
.orb.magenta {
    width: 480px; height: 480px;
    background: radial-gradient(circle, #d946ef, #3b82f6 55%, transparent 72%);
    bottom: -150px; right: 6%;
    animation-delay: -5s;
}
.wave-glow {
    position: fixed;
    left: -15%; right: -15%; bottom: -8%;
    height: 42%;
    background: radial-gradient(ellipse at 50% 80%, rgba(139, 92, 246, 0.36), rgba(217, 70, 239, 0.14) 45%, transparent 72%);
    filter: blur(42px);
    pointer-events: none;
}
.glass-card {
    position: relative;
    z-index: 2;
    width: min(470px, 90vw);
    padding: 40px 34px;
    border-radius: 28px;
    background: linear-gradient(135deg, rgba(167, 139, 250, 0.22) 0%, rgba(255, 255, 255, 0.06) 38%, rgba(12, 8, 28, 0.78) 100%);
    backdrop-filter: blur(36px) saturate(225%);
    -webkit-backdrop-filter: blur(36px) saturate(225%);
    border: 1px solid rgba(167, 139, 250, 0.32);
    box-shadow:
        0 30px 84px rgba(0, 0, 0, 0.78),
        0 0 42px rgba(139, 92, 246, 0.20),
        inset 0 1.5px 0 rgba(255, 255, 255, 0.44),
        inset 0 -1px 0 rgba(255, 255, 255, 0.08);
    display: flex; flex-direction: column; align-items: center; gap: 14px;
    text-align: center;
    overflow: hidden;
}
.glass-card::before {
    content: "";
    position: absolute;
    inset: 0;
    background: linear-gradient(120deg, rgba(255, 255, 255, 0.24) 0%, rgba(255, 255, 255, 0) 42%);
    pointer-events: none;
}
.brand-word {
    font-size: 34px;
    font-weight: 900;
    letter-spacing: 0.6px;
    color: #ffffff;
    text-shadow: 0 6px 26px rgba(139, 92, 246, 0.45);
}
.brand-word .me {
    background: linear-gradient(135deg, #c084fc, #f472b6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.tagline {
    font-size: 12.5px;
    font-weight: 600;
    letter-spacing: 1.6px;
    color: #cbd5e1;
    margin-top: -6px;
}
.dev-foot {
    margin-top: 4px;
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 5px 12px;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.07);
    border: 1px solid rgba(167, 139, 250, 0.26);
    font-size: 11.5px;
    color: #e2e8f0;
}
.dev-foot img {
    width: 20px; height: 20px; border-radius: 50%; object-fit: cover;
    border: 1px solid #c084fc;
}
@keyframes floatOrb {
    0% { transform: translate(0, 0) scale(1); }
    100% { transform: translate(24px, -18px) scale(1.08); }
}
"""


def build_splash_html(logo_path: str, avatar_path: str = "", status: str = "Connecting to Playme servers...") -> str:
    logo_src = file_to_data_uri(logo_path, "image/png")
    av_src = file_to_data_uri(avatar_path, "image/jpeg") if avatar_path else ""
    logo_img = (
        f'<img class="logo" src="{logo_src}" alt="Playme" />'
        if logo_src
        else '<div class="logo-fallback">P</div>'
    )
    dev_pill = (
        f'<div class="dev-foot"><img src="{av_src}" alt="{DEV_INFO["name"]}">'
        f'<span>Developed by <b>{DEV_INFO["name"]}</b> ({DEV_INFO["handle"]})</span></div>'
        if av_src
        else f'<div class="dev-foot"><span>Developed by <b>{DEV_INFO["name"]}</b> ({DEV_INFO["handle"]})</span></div>'
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1.0" />
<style>
{_BASE_BG_CSS}
.logo {{
    width: 112px; height: 112px; object-fit: contain;
    animation: pulse 2s ease-in-out infinite;
    filter: drop-shadow(0 14px 36px rgba(139, 92, 246, 0.55));
}}
.logo-fallback {{ font-size: 68px; font-weight: 900; color: #a855f7; }}
.spinner {{
    width: 40px; height: 40px;
    border: 3.5px solid rgba(167, 139, 250, 0.16);
    border-top-color: #a855f7;
    border-right-color: #ec4899;
    border-radius: 50%;
    animation: spin 0.85s linear infinite;
}}
.status-pill {{
    padding: 7px 16px;
    border-radius: 999px;
    background: rgba(139, 92, 246, 0.14);
    border: 1px solid rgba(167, 139, 250, 0.28);
    font-size: 12px;
    color: #e9d5ff;
}}
@keyframes spin {{ to {{ transform: rotate(360deg); }} }}
@keyframes pulse {{
    0%, 100% {{ transform: scale(1); }}
    50% {{ transform: scale(1.07); }}
}}
</style>
</head>
<body>
<div class="orb violet"></div>
<div class="orb magenta"></div>
<div class="wave-glow"></div>
<div class="glass-card">
    {logo_img}
    <div class="brand-word">Play<span class="me">me</span></div>
    <div class="tagline">Watch &bull; Enjoy &bull; Repeat</div>
    <div class="spinner"></div>
    <div class="status-pill" id="pm-splash-status">{html_lib.escape(status)}</div>
    {dev_pill}
</div>
</body>
</html>"""


def build_error_html(offline: bool, avatar_path: str = "") -> str:
    if offline:
        icon = "📡"
        heading = "No Internet Connection"
        desc = "You appear to be offline. Please check your Wi-Fi or mobile/Ethernet connection and retry."
    else:
        icon = "⚠️"
        heading = "Unable to Connect to Server"
        desc = "Playme couldn't reach the streaming mirrors right now. Please tap Retry Connection to probe mirrors again."

    av_src = file_to_data_uri(avatar_path, "image/jpeg") if avatar_path else ""
    dev_pill = (
        f'<div class="dev-foot"><img src="{av_src}" alt="{DEV_INFO["name"]}">'
        f'<span>{DEV_INFO["name"]} ({DEV_INFO["handle"]})</span></div>'
        if av_src
        else ""
    )

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1.0" />
<style>
{_BASE_BG_CSS}
.glass-card {{ width: min(500px, 90vw); }}
.icon-badge {{
    width: 78px; height: 78px; border-radius: 22px;
    display: flex; align-items: center; justify-content: center;
    font-size: 38px;
    background: rgba(139, 92, 246, 0.16);
    border: 1px solid rgba(167, 139, 250, 0.34);
}}
h1 {{ font-size: 22px; font-weight: 800; color: #f8fafc; }}
p {{ font-size: 13.5px; color: #cbd5e1; line-height: 1.6; }}
.btn {{
    border: 1px solid rgba(255, 255, 255, 0.34);
    border-radius: 999px; padding: 11px 28px;
    font-size: 13.5px; font-weight: 700; cursor: pointer;
    background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 48%, #d946ef 100%);
    color: #ffffff;
    box-shadow: 0 14px 32px rgba(139, 92, 246, 0.48), inset 0 1.5px 0 rgba(255, 255, 255, 0.48);
}}
.btn:hover {{ filter: brightness(1.1); }}
</style>
</head>
<body>
<div class="orb violet"></div>
<div class="orb magenta"></div>
<div class="wave-glow"></div>
<div class="glass-card">
    <div class="icon-badge">{icon}</div>
    <h1>{html_lib.escape(heading)}</h1>
    <p>{html_lib.escape(desc)}</p>
    <button class="btn" onclick="if(window.PlaymeAndroid)PlaymeAndroid.retry_discovery();else if(window.pywebview)window.pywebview.api.retry_discovery();">↻ Retry Connection</button>
    {dev_pill}
</div>
</body>
</html>"""
