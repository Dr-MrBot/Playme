"""Shared Playme Liquid Glass UI, Ad-Cleanup, Unified Multi-OTT Search, & Developer Info script."""

from __future__ import annotations

import base64
import json
from pathlib import Path


DEV_INFO = {
    "name": "MOHAMMAD FAHAD",
    "handle": "@Dr-MrBot",
    "role": "Tech Entrepreneur • Full-Stack Developer • Python Programmer • Cybersecurity Student",
    "bio": "Building FHIVO — an accounting and business management platform. Passionate about secure web development, network defense, and practical software from the ground up.",
    "github": "https://github.com/Dr-MrBot",
    "instagram": "https://www.instagram.com/dr_mr.bot/",
    "insta_handle": "@dr_mr.bot",
    "website": "https://fhivo.com/",
    "email": "gwsenior786@gmail.com",
    "skills": ["Python", "JavaScript", "HTML / CSS", "Android", "Linux", "Cybersecurity"],
    "projects": [
        {"name": "Fightkro", "lang": "HTML", "url": "https://github.com/Dr-MrBot/Fightkro"},
        {"name": "Voxel_Verse", "lang": "JavaScript", "url": "https://github.com/Dr-MrBot/Voxel_Verse"},
        {"name": "MONSTER_URL", "lang": "HTML", "url": "https://github.com/Dr-MrBot/MONSTER_URL"},
        {"name": "DarkTunnel", "lang": "Shell", "url": "https://github.com/Dr-MrBot/DarkTunnel"},
        {"name": "Solpet-Maper", "lang": "Shell", "url": "https://github.com/Dr-MrBot/Solpet-Maper"},
        {"name": "INETAGTE", "lang": "Python", "url": "https://github.com/Dr-MrBot/INETAGTE"},
    ],
}


def file_to_data_uri(path: str, mime: str) -> str:
    p = Path(path)
    if p.is_file():
        return f"data:{mime};base64,{base64.b64encode(p.read_bytes()).decode('ascii')}"
    return ""


PLAYME_CSS = r"""
/* ==================== Playme Deep Violet Obsidian Canvas & Single Unified Header ==================== */
html, body,
html.pm-widescreen,
html.pm-widescreen body {
    background: #070412 !important;
    background-image: radial-gradient(ellipse 85% 45% at 50% -10%, rgba(139, 92, 246, 0.24), transparent 70%) !important;
    background-attachment: fixed !important;
    margin: 0 !important;
    padding: 0 !important;
    width: 100% !important;
    max-width: 100% !important;
    overflow-x: hidden !important;
}

/* Always remove duplicate logo/search/account inside .header so ONLY ONE Playme header exists */
.header .nav-logo,
.header .search-container,
.header .account,
.header .download-app-container {
    display: none !important;
}
html.pm-header-empty .header {
    display: none !important;
}
html.pm-has-bar .header {
    top: 62px !important;
}
html.pm-fullscreen .header,
html.pm-video-playing .header {
    top: 0 !important;
}
html.pm-video-playing .header,
html.pm-video-playing .bottom-navigation-container {
    opacity: 0 !important;
    pointer-events: none !important;
}

/* Native CTAs upgraded to Playme Neon Violet Liquid Glass */
.btn-home,
.play-btn,
.open-support,
button.open-support {
    background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 48%, #d946ef 100%) !important;
    border: 1px solid rgba(255, 255, 255, 0.34) !important;
    border-radius: 999px !important;
    color: #ffffff !important;
    box-shadow: 0 10px 28px rgba(139, 92, 246, 0.48), inset 0 1.5px 0 rgba(255, 255, 255, 0.46) !important;
}

/* Remove third-party ad clutter, trackers & NetMirror download promos cleanly */
/* Note: .telegram-btn & .telegram-msg are replaced with Playme Developer + Instagram (@dr_mr.bot) CTA */
.adblock,
#trackamung,
ins.adsbygoogle,
iframe[src*="ads"],
[class*="ad-banner"],
.app-download {
    display: none !important;
}
/* Keep .appdownload & #ad-banner-test non-display-none so server DOM checks don't trip */
.appdownload,
#ad-banner-test {
    opacity: 0 !important;
    pointer-events: none !important;
    width: 1px !important;
    height: 1px !important;
    overflow: hidden !important;
    position: absolute !important;
    left: -9999px !important;
}

::-webkit-scrollbar { width: 8px; height: 8px; }
::-webkit-scrollbar-track { background: rgba(7, 4, 18, 0.85); }
::-webkit-scrollbar-thumb {
    background: rgba(167, 139, 250, 0.32);
    border-radius: 999px;
    border: 2px solid transparent;
}
::-webkit-scrollbar-thumb:hover { background: rgba(168, 85, 247, 0.9); }

/* ==================== Liquid Glass Enhancements (Desktop & PC Screens) ==================== */
@media (min-width: 768px) {
    html.pm-widescreen .app {
        max-width: 100% !important;
        width: 100% !important;
        margin: 0 !important;
        padding: 0 0 108px 0 !important;
    }

    html.pm-widescreen .spotlight {
        max-width: 100% !important;
        width: 100% !important;
        height: 84vh !important;
        min-height: 540px !important;
        margin: 0 !important;
        border: none !important;
        background-size: cover !important;
        background-position: center top !important;
    }

    html.pm-widescreen .spotlight .header-poster {
        width: calc(100% - 28px) !important;
        max-width: min(1480px, calc(100vw - 24px)) !important;
        left: 0 !important;
        right: 0 !important;
        top: 68px !important;
        bottom: 12px !important;
        height: auto !important;
        margin: 0 auto !important;
        border-radius: 24px !important;
        box-shadow:
            0 26px 70px rgba(0, 0, 0, 0.72),
            0 0 0 1px rgba(167, 139, 250, 0.24) !important;
    }
    html.pm-widescreen:not(.pm-header-empty) .spotlight .header-poster {
        top: 112px !important;
    }

    html.pm-widescreen .spotlight .info {
        width: calc(100% - 28px) !important;
        max-width: min(1480px, calc(100vw - 24px)) !important;
        margin-left: auto !important;
        margin-right: auto !important;
        left: 0 !important;
        right: 0 !important;
    }

    /* Slim category sub-strip only when nav items exist (no second Playme logo header) */
    html.pm-widescreen .header {
        left: 50% !important;
        right: auto !important;
        transform: translateX(-50%) !important;
        width: fit-content !important;
        max-width: min(1480px, calc(100vw - 24px)) !important;
        min-height: 0 !important;
        height: auto !important;
        padding: 4px 14px !important;
        background: linear-gradient(135deg, rgba(167, 139, 250, 0.16) 0%, rgba(12, 8, 28, 0.68) 100%) !important;
        backdrop-filter: blur(28px) saturate(210%) !important;
        -webkit-backdrop-filter: blur(28px) saturate(210%) !important;
        border: 1px solid rgba(167, 139, 250, 0.24) !important;
        border-radius: 999px !important;
        box-shadow: 0 10px 28px rgba(0, 0, 0, 0.42), inset 0 1px 0 rgba(255, 255, 255, 0.30) !important;
    }
    html.pm-widescreen .header .nav-container {
        margin-top: 0 !important;
        padding: 2px !important;
    }

    html.pm-widescreen .bottom-navigation-container {
        bottom: 14px !important;
        left: 50% !important;
        right: auto !important;
        transform: translateX(-50%) !important;
        width: min(620px, 90vw) !important;
        max-width: 620px !important;
        border-radius: 26px !important;
        background: linear-gradient(135deg, rgba(167, 139, 250, 0.20) 0%, rgba(255, 255, 255, 0.05) 40%, rgba(12, 8, 28, 0.80) 100%) !important;
        backdrop-filter: blur(32px) saturate(220%) !important;
        -webkit-backdrop-filter: blur(32px) saturate(220%) !important;
        border: 1px solid rgba(167, 139, 250, 0.28) !important;
        box-shadow: 0 22px 54px rgba(0, 0, 0, 0.72), 0 0 28px rgba(139, 92, 246, 0.18), inset 0 1.5px 0 rgba(255, 255, 255, 0.40) !important;
        padding: 4px 12px !important;
        z-index: 2147483639 !important;
        transition: opacity 0.2s ease !important;
    }

    html.pm-widescreen .info2 {
        background: linear-gradient(135deg, rgba(167, 139, 250, 0.18) 0%, rgba(255, 255, 255, 0.05) 38%, rgba(12, 8, 28, 0.76) 100%) !important;
        backdrop-filter: blur(32px) saturate(220%) !important;
        -webkit-backdrop-filter: blur(32px) saturate(220%) !important;
        border: 1px solid rgba(167, 139, 250, 0.28) !important;
        border-radius: 26px !important;
        max-width: min(740px, 90vw) !important;
        height: auto !important;
        min-height: 400px !important;
        padding: 36px 28px !important;
        margin-top: 84px !important;
        margin-bottom: 30px !important;
        box-shadow: 0 26px 72px rgba(0, 0, 0, 0.68), 0 0 38px rgba(139, 92, 246, 0.16), inset 0 1.5px 0 rgba(255, 255, 255, 0.36) !important;
    }

    html.pm-widescreen .adboxing,
    html.pm-widescreen .modal-content,
    html.pm-widescreen .pop-alert,
    html.pm-widescreen .dl-box {
        background: linear-gradient(145deg, rgba(255, 255, 255, 0.10), rgba(12, 18, 34, 0.78)) !important;
        backdrop-filter: blur(30px) saturate(200%) !important;
        -webkit-backdrop-filter: blur(30px) saturate(200%) !important;
        border: 1px solid rgba(255, 255, 255, 0.18) !important;
        border-radius: 24px !important;
        box-shadow: 0 28px 75px rgba(0, 0, 0, 0.7), inset 0 1px 0 rgba(255, 255, 255, 0.2) !important;
    }

    html.pm-widescreen .tray-container,
    html.pm-widescreen .slider-container,
    html.pm-widescreen .content-grid,
    html.pm-widescreen .movies-grid,
    html.pm-widescreen .episodes-list,
    html.pm-widescreen main,
    html.pm-widescreen section {
        max-width: 100% !important;
        padding-left: 20px !important;
        padding-right: 20px !important;
    }

    html.pm-widescreen .slick-slide img,
    html.pm-widescreen .card,
    html.pm-widescreen .movie-card {
        border-radius: 14px !important;
        transition: transform 0.22s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.22s ease !important;
    }
    html.pm-widescreen .slick-slide img:hover,
    html.pm-widescreen .card:hover,
    html.pm-widescreen .movie-card:hover {
        transform: scale(1.04) !important;
        box-shadow: 0 16px 36px rgba(0, 0, 0, 0.6), 0 0 0 1.5px rgba(255, 255, 255, 0.26) !important;
    }
}

/* ==================== Full-Screen Cover Video Player (Desktop + Mobile Unified) ==================== */
html.pm-widescreen #player:not(.hide),
html.pm-widescreen .player:not(.hide),
html.pm-mobile #player:not(.hide),
html.pm-mobile .player:not(.hide) {
    position: fixed !important;
    inset: 0 !important;
    left: 0 !important;
    top: 0 !important;
    right: 0 !important;
    bottom: 0 !important;
    width: 100vw !important;
    height: 100vh !important;
    max-width: 100vw !important;
    max-height: 100vh !important;
    margin: 0 !important;
    padding: 0 !important;
    background: #000000 !important;
    z-index: 2147483630 !important;
    overflow: hidden !important;
}
html.pm-widescreen #player:not(.hide) .player-box,
html.pm-widescreen #player:not(.hide) #jw,
html.pm-widescreen #player:not(.hide) .jwplayer,
html.pm-widescreen #player:not(.hide) .jw-wrapper,
html.pm-widescreen #player:not(.hide) .jw-media,
html.pm-widescreen #player:not(.hide) iframe,
html.pm-widescreen .player:not(.hide) .player-box,
html.pm-widescreen .player:not(.hide) .jwplayer,
html.pm-widescreen .player:not(.hide) .jw-wrapper,
html.pm-widescreen .player:not(.hide) .jw-media,
html.pm-widescreen .player:not(.hide) iframe,
html.pm-mobile #player:not(.hide) .player-box,
html.pm-mobile #player:not(.hide) #jw,
html.pm-mobile #player:not(.hide) .jwplayer,
html.pm-mobile #player:not(.hide) .jw-wrapper,
html.pm-mobile #player:not(.hide) .jw-media,
html.pm-mobile #player:not(.hide) iframe,
html.pm-mobile .player:not(.hide) .player-box,
html.pm-mobile .player:not(.hide) .jwplayer,
html.pm-mobile .player:not(.hide) .jw-wrapper,
html.pm-mobile .player:not(.hide) .jw-media,
html.pm-mobile .player:not(.hide) iframe,
.nm-player-ancestor {
    position: relative !important;
    width: 100% !important;
    height: 100% !important;
    max-width: 100vw !important;
    max-height: 100vh !important;
    margin: 0 !important;
    padding: 0 !important;
    transform: none !important;
}
#player:not(.hide) .jw-aspect,
.player:not(.hide) .jw-aspect {
    display: none !important;
    padding-top: 0 !important;
}
html.pm-widescreen #player:not(.hide) .jwplayer.jw-stretch-uniform video,
html.pm-widescreen #player:not(.hide) video,
html.pm-widescreen .player:not(.hide) video,
html.pm-widescreen video,
html.pm-mobile #player:not(.hide) .jwplayer video,
html.pm-mobile #player:not(.hide) video,
html.pm-mobile .player:not(.hide) video,
html.pm-mobile video {
    position: absolute !important;
    inset: 0 !important;
    width: 100% !important;
    height: 100% !important;
    max-width: none !important;
    max-height: none !important;
    margin: 0 !important;
    object-fit: contain !important;
    background: #000000 !important;
}
html.pm-video-fill #player:not(.hide) .jwplayer video,
html.pm-video-fill #player:not(.hide) video,
html.pm-video-fill .player:not(.hide) video,
html.pm-video-fill video {
    object-fit: cover !important;
}

#pm-player-fit-btn {
    position: fixed;
    top: 14px;
    left: 16px;
    z-index: 2147483642;
    height: 32px;
    padding: 0 12px;
    border-radius: 999px;
    border: 1px solid rgba(167, 139, 250, 0.45);
    background: linear-gradient(135deg, rgba(139, 92, 246, 0.35), rgba(12, 8, 28, 0.72));
    backdrop-filter: blur(18px) saturate(180%);
    -webkit-backdrop-filter: blur(18px) saturate(180%);
    color: #f8fafc;
    font-family: "Segoe UI Variable", "Segoe UI", system-ui, sans-serif;
    font-size: 11.5px;
    font-weight: 700;
    cursor: pointer;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.55), inset 0 1px 0 rgba(255, 255, 255, 0.32);
    display: none;
    align-items: center;
    gap: 5px;
}
html.pm-video-playing #pm-player-fit-btn {
    display: inline-flex;
}
#pm-player-fit-btn.active {
    background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 48%, #d946ef 100%);
    border-color: rgba(255, 255, 255, 0.48);
}

/* ==================== Mobile Shiny Violet Liquid Glass Styling (< 768px / Phone Screens) ==================== */
@media (max-width: 767px) {
    html, body {
        background: #070412 !important;
        width: 100vw !important;
        max-width: 100vw !important;
        overflow-x: hidden !important;
        -webkit-tap-highlight-color: transparent !important;
    }
    html.pm-mobile.pm-has-bar body {
        padding-top: 72px !important;
        padding-bottom: 90px !important;
    }
    html.pm-mobile.pm-has-bar:not(.pm-header-empty) body {
        padding-top: 116px !important;
    }
    html.pm-mobile.pm-has-bar .spotlight {
        margin-top: -72px !important;
    }
    html.pm-mobile.pm-has-bar:not(.pm-header-empty) .spotlight {
        margin-top: -116px !important;
    }
    html.pm-mobile:has(.info2) .spotlight {
        position: fixed !important;
        inset: 0 !important;
        width: 100vw !important;
        height: 100vh !important;
        max-height: none !important;
        margin: 0 !important;
        z-index: 0 !important;
    }
    html.pm-mobile .info2 {
        position: relative !important;
        z-index: 2 !important;
        top: auto !important;
        bottom: auto !important;
        left: auto !important;
        right: auto !important;
        height: auto !important;
        min-height: 0 !important;
        display: block !important;
        width: calc(100vw - 20px) !important;
        margin: 6px auto 24px !important;
        padding: 20px 16px !important;
        border-radius: 22px !important;
        background: linear-gradient(135deg, rgba(167, 139, 250, 0.18) 0%, rgba(12, 8, 28, 0.80) 100%) !important;
        backdrop-filter: blur(28px) saturate(215%) !important;
        -webkit-backdrop-filter: blur(28px) saturate(215%) !important;
        border: 1px solid rgba(167, 139, 250, 0.28) !important;
        box-shadow: 0 20px 50px rgba(0, 0, 0, 0.65), inset 0 1.5px 0 rgba(255, 255, 255, 0.34) !important;
    }
    .app {
        max-width: 100vw !important;
        width: 100vw !important;
        padding-bottom: 94px !important;
    }
    html.pm-has-bar .header {
        top: 68px !important;
        left: 50% !important;
        right: auto !important;
        transform: translateX(-50%) !important;
        width: fit-content !important;
        max-width: calc(100vw - 14px) !important;
        min-height: 0 !important;
        height: auto !important;
        padding: 3px 10px !important;
        border-radius: 999px !important;
        background: linear-gradient(135deg, rgba(167, 139, 250, 0.16) 0%, rgba(12, 8, 28, 0.72) 100%) !important;
        backdrop-filter: blur(24px) saturate(210%) !important;
        -webkit-backdrop-filter: blur(24px) saturate(210%) !important;
        border: 1px solid rgba(167, 139, 250, 0.24) !important;
        box-shadow: 0 10px 28px rgba(0, 0, 0, 0.45), inset 0 1px 0 rgba(255, 255, 255, 0.32) !important;
    }
    .header .nav-container {
        margin-top: 0 !important;
        padding: 2px !important;
    }
    .spotlight {
        width: 100vw !important;
        max-width: 100vw !important;
        height: 66vh !important;
        min-height: 420px !important;
        max-height: 580px !important;
    }
    .spotlight .header-poster {
        top: 70px !important;
        left: 10px !important;
        right: 10px !important;
        width: calc(100vw - 20px) !important;
        border-radius: 18px !important;
        box-shadow: 0 18px 44px rgba(0, 0, 0, 0.65), 0 0 0 1px rgba(167, 139, 250, 0.22) !important;
    }
    html.pm-mobile:not(.pm-header-empty) .spotlight .header-poster {
        top: 114px !important;
    }
    .spotlight .info h1 {
        font-size: clamp(22px, 6.2vw, 32px) !important;
        margin: 10px 6% !important;
    }
    .spotlight .info .desc {
        font-size: 13px !important;
        margin: 8px 6% 16px !important;
        display: -webkit-box !important;
        -webkit-line-clamp: 3 !important;
        -webkit-box-orient: vertical !important;
        overflow: hidden !important;
    }
    .tray-container,
    .slider-container,
    .episodes-list {
        padding-left: 10px !important;
        padding-right: 10px !important;
    }
    .slick-slide img,
    .card,
    .movie-card {
        border-radius: 12px !important;
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.5), 0 0 0 1px rgba(255, 255, 255, 0.12) !important;
    }
    /* Keep native .bottom-navigation-container alive off-screen for click proxying; Playme renders crisp #pm-mobile-bottom-nav */
    .bottom-navigation-container {
        position: fixed !important;
        left: -9999px !important;
        bottom: -240px !important;
        opacity: 0 !important;
        pointer-events: none !important;
        z-index: -1 !important;
    }
    /* Pro Android OTT Details Sheet, Episodes, & Settings Drawer */
    .modal-content,
    #setting-box,
    .search,
    .adboxing,
    .dl-box {
        background: linear-gradient(155deg, rgba(24, 16, 48, 0.96), rgba(7, 4, 18, 0.98)) !important;
        backdrop-filter: blur(30px) saturate(210%) !important;
        -webkit-backdrop-filter: blur(30px) saturate(210%) !important;
        border: 1px solid rgba(167, 139, 250, 0.28) !important;
        border-radius: 22px !important;
        color: #f8fafc !important;
    }
    .model-btn-play,
    .btn-play,
    .season-box {
        background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 48%, #d946ef 100%) !important;
        border: 1px solid rgba(255, 255, 255, 0.30) !important;
        border-radius: 999px !important;
        color: #ffffff !important;
        box-shadow: 0 8px 22px rgba(139, 92, 246, 0.42), inset 0 1px 0 rgba(255, 255, 255, 0.4) !important;
    }
    .ep-solo {
        background: rgba(255, 255, 255, 0.04) !important;
        border: 1px solid rgba(167, 139, 250, 0.16) !important;
        border-radius: 14px !important;
        padding: 8px !important;
        margin-bottom: 8px !important;
    }
    .ep-bar {
        accent-color: #a855f7 !important;
    }
    #pm-search-modal,
    #pm-dev-modal {
        padding: 58px 10px 16px !important;
    }
    .pm-glass-panel {
        padding: 15px !important;
        border-radius: 22px !important;
    }
    .pm-modal-title {
        font-size: 15px !important;
    }
    .pm-search-grid {
        grid-template-columns: repeat(3, minmax(0, 1fr)) !important;
        gap: 8px !important;
        max-height: 62vh !important;
    }
    .pm-dev-repos {
        grid-template-columns: 1fr !important;
    }
}
@media (max-width: 379px) {
    .pm-search-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
    }
}

/* Video Fullscreen CSS handled uniformly above for both Desktop and Mobile */

/* ==================== Playme Floating Shiny Liquid Glass Dock ==================== */
#pm-glass-bar {
    position: fixed;
    top: 10px;
    left: 50%;
    transform: translateX(-50%);
    width: min(1480px, calc(100vw - 24px));
    height: 48px;
    padding: 0 12px;
    border-radius: 18px;
    background: linear-gradient(135deg, rgba(167, 139, 250, 0.22) 0%, rgba(255, 255, 255, 0.06) 36%, rgba(12, 8, 28, 0.78) 100%);
    backdrop-filter: blur(34px) saturate(230%);
    -webkit-backdrop-filter: blur(34px) saturate(230%);
    border: 1px solid rgba(167, 139, 250, 0.32);
    box-shadow:
        0 18px 46px rgba(0, 0, 0, 0.62),
        0 0 28px rgba(139, 92, 246, 0.18),
        inset 0 1.5px 0 rgba(255, 255, 255, 0.46),
        inset 0 -1px 0 rgba(255, 255, 255, 0.08);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    z-index: 2147483640;
    font-family: "Segoe UI Variable", "Segoe UI", system-ui, -apple-system, sans-serif;
    color: #f8fafc;
    user-select: none;
    overflow: visible;
    transition: transform 0.25s cubic-bezier(0.22, 1, 0.36, 1), opacity 0.22s ease;
}
#pm-glass-bar::before,
.pm-glass-panel::before {
    content: "";
    position: absolute;
    inset: 0;
    border-radius: inherit;
    background: linear-gradient(115deg, rgba(255, 255, 255, 0.22) 0%, rgba(255, 255, 255, 0.03) 34%, transparent 60%);
    pointer-events: none;
}

#pm-glass-bar.pm-bar-hidden {
    transform: translate(-50%, -88px);
    opacity: 0;
    pointer-events: none;
}

.pm-bar-group {
    display: flex;
    align-items: center;
    gap: 6px;
    min-width: 0;
}

.pm-brand {
    display: flex;
    align-items: center;
    gap: 8px;
    padding-right: 4px;
    font-weight: 900;
    font-size: 15px;
    letter-spacing: 0.3px;
    color: #ffffff;
    white-space: nowrap;
}
.pm-brand .pm-me {
    background: linear-gradient(135deg, #c084fc, #f472b6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.pm-brand img {
    width: 26px;
    height: 26px;
    object-fit: contain;
    filter: drop-shadow(0 3px 10px rgba(139, 92, 246, 0.55));
}

.pm-status-pill {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 4px 10px;
    border-radius: 999px;
    background: rgba(16, 185, 129, 0.16);
    border: 1px solid rgba(52, 211, 153, 0.30);
    color: #6ee7b7;
    font-size: 11px;
    font-weight: 600;
    white-space: nowrap;
}
.pm-status-pill.offline {
    background: rgba(239, 68, 68, 0.18);
    border-color: rgba(248, 113, 113, 0.34);
    color: #fca5a5;
}
.pm-status-dot {
    width: 6px; height: 6px; border-radius: 50%;
    background: currentColor;
    box-shadow: 0 0 8px currentColor;
}

.pm-gbtn {
    appearance: none;
    border: 1px solid rgba(255, 255, 255, 0.20);
    background: linear-gradient(145deg, rgba(255, 255, 255, 0.14), rgba(255, 255, 255, 0.04));
    color: #f1f5f9;
    border-radius: 11px;
    height: 31px;
    padding: 0 10px;
    font-family: inherit;
    font-size: 11.5px;
    font-weight: 600;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 5px;
    white-space: nowrap;
    box-shadow: inset 0 1.5px 0 rgba(255, 255, 255, 0.28), 0 4px 12px rgba(0, 0, 0, 0.24);
    transition: background 0.15s ease, border-color 0.15s ease, transform 0.12s ease, color 0.15s ease;
}
.pm-gbtn:hover {
    background: linear-gradient(145deg, rgba(255, 255, 255, 0.24), rgba(255, 255, 255, 0.09));
    border-color: rgba(255, 255, 255, 0.42);
    color: #ffffff;
    transform: translateY(-0.5px);
}
.pm-gbtn.active {
    background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 48%, #d946ef 100%);
    border-color: rgba(255, 255, 255, 0.38);
    color: #ffffff;
    box-shadow: 0 6px 20px rgba(139, 92, 246, 0.48), inset 0 1.5px 0 rgba(255, 255, 255, 0.46);
}
.pm-gbtn.search-cta {
    background: linear-gradient(135deg, rgba(139, 92, 246, 0.42), rgba(217, 70, 239, 0.34));
    border-color: rgba(196, 181, 253, 0.38);
    color: #ffffff;
    box-shadow: inset 0 1.5px 0 rgba(255, 255, 255, 0.40), 0 4px 16px rgba(139, 92, 246, 0.28);
}
.pm-gbtn.search-cta:hover {
    background: linear-gradient(135deg, rgba(139, 92, 246, 0.62), rgba(217, 70, 239, 0.50));
}

.pm-dev-avatar-mini {
    width: 18px;
    height: 18px;
    border-radius: 50%;
    object-fit: cover;
    border: 1px solid rgba(52, 211, 153, 0.7);
}

.pm-pill-group {
    display: inline-flex;
    align-items: center;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-radius: 11px;
    padding: 2px;
    gap: 2px;
    height: 31px;
}
.pm-pill-group .pm-gbtn {
    border: none;
    background: transparent;
    box-shadow: none;
    height: 25px;
    padding: 0 8px;
    border-radius: 8px;
}
.pm-pill-group .pm-gbtn:hover {
    background: rgba(255, 255, 255, 0.14);
    transform: none;
}
.pm-zoom-val {
    font-size: 11px;
    font-weight: 700;
    color: #cbd5e1;
    min-width: 34px;
    text-align: center;
}

@media (max-width: 980px) {
    .pm-desktop-only { display: none !important; }
    #pm-glass-bar {
        width: calc(100vw - 14px);
        top: 8px;
        height: 54px;
        padding: 0 12px;
        gap: 6px;
        border-radius: 18px;
    }
    .pm-bar-group { gap: 6px; }
    .pm-brand { gap: 7px; padding-right: 2px; font-size: 17px; }
    .pm-brand img { width: 28px; height: 28px; }
    .pm-gbtn { height: 36px; padding: 0 11px; font-size: 12.5px; border-radius: 12px; gap: 5px; }
    .pm-gbtn svg { width: 16px; height: 16px; }
    .pm-pill-group { height: 36px; border-radius: 12px; }
    .pm-pill-group .pm-gbtn { height: 30px; padding: 0 9px; border-radius: 9px; }
    .pm-dev-avatar-mini { width: 21px; height: 21px; }
    .pm-status-pill { display: none !important; }
}
@media (max-width: 440px) {
    .pm-mobile-hide-extra,
    .pm-dev-lbl { display: none !important; }
    #pm-btn-reload { display: none !important; }
    #pm-glass-bar { padding: 0 8px; gap: 3px; }
    .pm-bar-group { gap: 4px; }
    .pm-brand { font-size: 14.5px; gap: 4px; }
    .pm-brand img { width: 22px; height: 22px; }
    .pm-gbtn { height: 34px; padding: 0 7px; font-size: 11px; gap: 3px; }
    .pm-pill-group { height: 34px; }
    .pm-pill-group .pm-gbtn { height: 28px; padding: 0 7px; }
}
@media (max-width: 375px) {
    .pm-search-lbl { display: none !important; }
}

/* Brightness Popover */
#pm-bright-wrap { position: relative; }
#pm-bright-popover {
    position: absolute;
    top: 42px;
    right: 0;
    width: 220px;
    padding: 14px;
    border-radius: 18px;
    background: linear-gradient(145deg, rgba(255, 255, 255, 0.12), rgba(12, 18, 34, 0.85));
    backdrop-filter: blur(30px) saturate(200%);
    -webkit-backdrop-filter: blur(30px) saturate(200%);
    border: 1px solid rgba(255, 255, 255, 0.18);
    box-shadow: 0 20px 48px rgba(0, 0, 0, 0.65), inset 0 1px 0 rgba(255, 255, 255, 0.2);
    display: none;
    flex-direction: column;
    gap: 10px;
    z-index: 2147483643;
}
#pm-bright-popover.open { display: flex; }
.pm-bright-head { display: flex; justify-content: space-between; font-size: 12px; font-weight: 600; color: #f1f5f9; }
#pm-bright-range { width: 100%; accent-color: #ef4444; cursor: pointer; }

/* ==================== Playme Unified All-OTT Search, OTT Switcher & Dev Modals ==================== */
#pm-search-modal,
#pm-dev-modal,
#pm-ott-modal,
#pm-ott-switch-modal {
    position: fixed;
    inset: 0;
    z-index: 2147483645;
    background: rgba(3, 6, 14, 0.65);
    backdrop-filter: blur(18px) saturate(160%);
    -webkit-backdrop-filter: blur(18px) saturate(160%);
    display: none;
    align-items: flex-start;
    justify-content: center;
    padding: 72px 16px 24px;
    font-family: "Segoe UI Variable", "Segoe UI", system-ui, -apple-system, sans-serif;
    color: #f8fafc;
    overflow-y: auto;
}
#pm-search-modal.open,
#pm-dev-modal.open,
#pm-ott-modal.open,
#pm-ott-switch-modal.open {
    display: flex;
}
#pm-dev-modal,
#pm-ott-modal,
#pm-ott-switch-modal {
    align-items: center;
    padding: 58px 16px 28px;
}
#pm-dev-modal .pm-dev-panel,
#pm-ott-modal .pm-glass-panel,
#pm-ott-switch-modal .pm-glass-panel {
    margin: auto;
}
.pm-ott-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(135px, 1fr));
    gap: 10px;
    margin-top: 12px;
}
.pm-ott-card {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 8px;
    padding: 14px 10px;
    border-radius: 16px;
    border: 1px solid rgba(167, 139, 250, 0.24);
    background: rgba(255, 255, 255, 0.06);
    color: #f8fafc;
    font-size: 12.5px;
    font-weight: 700;
    cursor: pointer;
    text-align: center;
    transition: transform 0.14s ease, border-color 0.14s ease, background 0.14s ease;
}
.pm-ott-card:hover {
    transform: translateY(-2px);
    background: rgba(139, 92, 246, 0.24);
    border-color: rgba(192, 132, 252, 0.65);
}
.pm-ott-card.active {
    background: linear-gradient(135deg, rgba(139, 92, 246, 0.42), rgba(217, 70, 239, 0.30));
    border-color: rgba(232, 121, 249, 0.72);
    box-shadow: 0 8px 24px rgba(139, 92, 246, 0.35);
}
.pm-ott-card img {
    width: 42px;
    height: 42px;
    border-radius: 10px;
    object-fit: contain;
}
.pm-ott-cta-big {
    width: 100%;
    height: 44px;
    border-radius: 999px;
    border: 1px solid rgba(255, 255, 255, 0.36);
    background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 48%, #d946ef 100%);
    color: #ffffff;
    font-size: 13.5px;
    font-weight: 800;
    cursor: pointer;
    box-shadow: 0 10px 28px rgba(139, 92, 246, 0.45), inset 0 1.5px 0 rgba(255, 255, 255, 0.42);
    margin: 12px 0 8px;
}

.pm-glass-panel {
    position: relative;
    overflow: hidden;
    width: min(1040px, 100%);
    border-radius: 26px;
    background: linear-gradient(135deg, rgba(255, 255, 255, 0.19) 0%, rgba(255, 255, 255, 0.05) 38%, rgba(11, 17, 32, 0.84) 100%);
    backdrop-filter: blur(38px) saturate(225%);
    -webkit-backdrop-filter: blur(38px) saturate(225%);
    border: 1px solid rgba(255, 255, 255, 0.26);
    box-shadow:
        0 34px 88px rgba(0, 0, 0, 0.78),
        inset 0 1.5px 0 rgba(255, 255, 255, 0.42),
        inset 0 -1px 0 rgba(255, 255, 255, 0.08);
    padding: 22px;
}

.pm-modal-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    margin-bottom: 16px;
}
.pm-modal-title {
    font-size: 18px;
    font-weight: 800;
    display: flex;
    align-items: center;
    gap: 10px;
}
.pm-close-x {
    width: 34px;
    height: 34px;
    border-radius: 50%;
    border: 1px solid rgba(255, 255, 255, 0.18);
    background: rgba(255, 255, 255, 0.08);
    color: #f8fafc;
    font-size: 16px;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
}
.pm-close-x:hover { background: rgba(168, 85, 247, 0.85); }

.pm-search-input-wrap {
    display: flex;
    gap: 10px;
    margin-bottom: 12px;
}
#pm-unified-input {
    flex: 1;
    height: 46px;
    border-radius: 14px;
    border: 1px solid rgba(167, 139, 250, 0.28);
    background: rgba(255, 255, 255, 0.07);
    color: #ffffff;
    padding: 0 16px;
    font-size: 14.5px;
    outline: none;
    box-shadow: inset 0 1px 4px rgba(0, 0, 0, 0.28);
}
#pm-unified-input:focus {
    border-color: rgba(192, 132, 252, 0.88);
    box-shadow: 0 0 18px rgba(139, 92, 246, 0.28);
    background: rgba(255, 255, 255, 0.11);
}
#pm-unified-input::placeholder { color: #94a3b8; }

.pm-pop-chips {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 6px;
    margin-bottom: 12px;
}
.pm-pop-lbl {
    font-size: 11px;
    font-weight: 700;
    color: #c4b5fd;
    margin-right: 2px;
}
.pm-pop-chip {
    padding: 4px 11px;
    border-radius: 999px;
    border: 1px solid rgba(167, 139, 250, 0.24);
    background: rgba(139, 92, 246, 0.14);
    color: #e9d5ff;
    font-size: 11px;
    font-weight: 600;
    cursor: pointer;
}
.pm-pop-chip:hover {
    background: rgba(168, 85, 247, 0.34);
    border-color: rgba(216, 180, 254, 0.48);
    color: #ffffff;
}

.pm-ott-tabs {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 14px;
}
.pm-ott-tab {
    padding: 6px 14px;
    border-radius: 999px;
    border: 1px solid rgba(167, 139, 250, 0.22);
    background: rgba(255, 255, 255, 0.06);
    color: #cbd5e1;
    font-size: 12px;
    font-weight: 700;
    cursor: pointer;
}
.pm-ott-tab.active {
    background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 48%, #d946ef 100%);
    border-color: rgba(255, 255, 255, 0.38);
    color: #ffffff;
    box-shadow: 0 6px 18px rgba(139, 92, 246, 0.42), inset 0 1px 0 rgba(255, 255, 255, 0.35);
}

.pm-search-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(145px, 1fr));
    gap: 14px;
    max-height: 55vh;
    overflow-y: auto;
    padding-right: 4px;
}
.pm-search-card {
    position: relative;
    border-radius: 14px;
    overflow: hidden;
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(167, 139, 250, 0.18);
    cursor: pointer;
    transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
    aspect-ratio: 2 / 3;
}
.pm-search-card:hover {
    transform: translateY(-4px) scale(1.02);
    border-color: rgba(192, 132, 252, 0.85);
    box-shadow: 0 16px 34px rgba(139, 92, 246, 0.34);
}
.pm-search-card img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
}
.pm-ott-badge {
    position: absolute;
    top: 8px;
    left: 8px;
    padding: 3px 8px;
    border-radius: 8px;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 0.3px;
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.22);
    color: #fff;
}
.pm-ott-badge.nf { background: rgba(229, 9, 20, 0.85); }
.pm-ott-badge.pv { background: rgba(0, 168, 225, 0.85); }
.pm-ott-badge.hs { background: rgba(16, 185, 129, 0.85); }

.pm-card-cap {
    position: absolute;
    left: 0; right: 0; bottom: 0;
    padding: 24px 8px 8px;
    background: linear-gradient(transparent, rgba(0, 0, 0, 0.92));
    font-size: 11.5px;
    font-weight: 700;
    color: #f8fafc;
    line-height: 1.25;
}
.pm-search-status {
    grid-column: 1 / -1;
    text-align: center;
    padding: 36px 12px;
    color: #94a3b8;
    font-size: 13.5px;
}

/* ==================== Developer Info Liquid Glass Card ==================== */
.pm-dev-panel {
    width: min(560px, 100%);
    text-align: center;
}
.pm-dev-header {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 10px;
    margin-bottom: 16px;
}
.pm-dev-avatar {
    width: 96px;
    height: 96px;
    border-radius: 50%;
    object-fit: cover;
    border: 2.5px solid #34d399;
    box-shadow: 0 0 28px rgba(52, 211, 153, 0.38);
}
.pm-dev-name {
    font-size: 21px;
    font-weight: 800;
    letter-spacing: 0.5px;
    color: #ffffff;
}
.pm-dev-handle {
    display: inline-block;
    padding: 3px 12px;
    border-radius: 999px;
    background: rgba(52, 211, 153, 0.14);
    border: 1px solid rgba(52, 211, 153, 0.35);
    color: #6ee7b7;
    font-size: 12px;
    font-weight: 700;
}
.pm-dev-role {
    font-size: 12.5px;
    color: #cbd5e1;
    font-weight: 600;
}
.pm-dev-bio {
    font-size: 13px;
    color: #94a3b8;
    line-height: 1.55;
    margin: 0 auto 16px;
    max-width: 480px;
}
.pm-dev-chips {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 6px;
    margin-bottom: 16px;
}
.pm-dev-chip {
    padding: 4px 11px;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 255, 255, 0.14);
    font-size: 11px;
    font-weight: 600;
    color: #e2e8f0;
}
.pm-dev-repos {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 8px;
    margin-bottom: 18px;
    text-align: left;
}
.pm-repo-card {
    padding: 10px 12px;
    border-radius: 12px;
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.12);
    text-decoration: none;
    color: #f8fafc;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 12px;
    font-weight: 700;
}
.pm-repo-card:hover {
    background: rgba(255, 255, 255, 0.14);
    border-color: rgba(52, 211, 153, 0.45);
}
.pm-repo-lang {
    font-size: 10.5px;
    color: #94a3b8;
    font-weight: 600;
}
.pm-dev-actions {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 10px;
}
.pm-dev-link {
    padding: 9px 18px;
    border-radius: 12px;
    border: 1px solid rgba(255, 255, 255, 0.18);
    background: rgba(255, 255, 255, 0.09);
    color: #ffffff;
    font-size: 12.5px;
    font-weight: 700;
    text-decoration: none;
    cursor: pointer;
}
.pm-dev-link.primary {
    background: linear-gradient(135deg, rgba(16, 185, 129, 0.85), rgba(5, 150, 105, 0.9));
    border-color: rgba(52, 211, 153, 0.45);
}
.pm-dev-link.insta,
.pm-insta-btn {
    background: linear-gradient(135deg, #f58529 0%, #dd2a7b 52%, #8134af 100%) !important;
    border: 1px solid rgba(255, 255, 255, 0.38) !important;
    color: #ffffff !important;
    box-shadow: 0 8px 22px rgba(221, 42, 123, 0.42), inset 0 1.5px 0 rgba(255, 255, 255, 0.42) !important;
    text-decoration: none !important;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 7px;
    border-radius: 999px;
    padding: 9px 18px;
    font-size: 12.5px;
    font-weight: 700;
    cursor: pointer;
}
.pm-dev-link:hover,
.pm-insta-btn:hover { filter: brightness(1.12); }

/* Replaced Telegram / Contact Developer Glossy Box */
.pm-insta-contact-box {
    display: flex !important;
    flex-direction: column !important;
    align-items: center !important;
    gap: 10px !important;
    padding: 16px 14px !important;
    border-radius: 18px !important;
    background: linear-gradient(135deg, rgba(167, 139, 250, 0.16) 0%, rgba(12, 8, 28, 0.82) 100%) !important;
    border: 1px solid rgba(167, 139, 250, 0.28) !important;
    box-shadow: 0 14px 36px rgba(0, 0, 0, 0.55), inset 0 1px 0 rgba(255, 255, 255, 0.28) !important;
    margin: 12px auto !important;
    width: 100% !important;
    max-width: min(520px, 100%) !important;
    box-sizing: border-box !important;
    text-align: center !important;
}
.pm-insta-row {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 8px;
}

#pm-mobile-bottom-nav {
    position: fixed;
    bottom: 10px;
    left: 50%;
    transform: translateX(-50%);
    width: calc(100vw - 14px);
    max-width: 560px;
    height: 60px;
    border-radius: 24px;
    padding: 0 6px;
    background: linear-gradient(135deg, rgba(167, 139, 250, 0.22) 0%, rgba(255, 255, 255, 0.05) 38%, rgba(12, 8, 28, 0.92) 100%);
    backdrop-filter: blur(30px) saturate(225%);
    -webkit-backdrop-filter: blur(30px) saturate(225%);
    border: 1px solid rgba(167, 139, 250, 0.30);
    box-shadow: 0 18px 44px rgba(0, 0, 0, 0.72), 0 0 24px rgba(139, 92, 246, 0.16), inset 0 1.5px 0 rgba(255, 255, 255, 0.40);
    display: none;
    flex-direction: row;
    flex-wrap: nowrap;
    align-items: center;
    justify-content: space-between;
    z-index: 2147483639;
    font-family: "Segoe UI Variable", "Segoe UI", system-ui, sans-serif;
    box-sizing: border-box;
}
html.pm-mobile.pm-has-bar #pm-mobile-bottom-nav {
    display: flex;
}
.pm-mob-tab {
    flex: 1 1 0;
    min-width: 0;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 2px;
    background: transparent;
    border: none;
    color: #cbd5e1;
    font-size: 10px;
    font-weight: 700;
    cursor: pointer;
    padding: 4px 2px;
    text-decoration: none;
    white-space: nowrap;
}
.pm-mob-tab.active {
    color: #c084fc;
}
.pm-mob-center-logo {
    flex: 0 0 42px;
    width: 42px;
    height: 42px;
    border-radius: 50%;
    background: linear-gradient(135deg, rgba(139, 92, 246, 0.45), rgba(217, 70, 239, 0.35));
    border: 1px solid rgba(255, 255, 255, 0.38);
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 2px;
    box-shadow: 0 6px 18px rgba(139, 92, 246, 0.48);
    cursor: pointer;
}
.pm-mob-center-logo img {
    width: 24px;
    height: 24px;
    object-fit: contain;
}
.pm-inline-dev-foot {
    margin-top: 14px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 8px;
    padding: 10px 14px;
    border-radius: 16px;
    background: rgba(139, 92, 246, 0.12);
    border: 1px solid rgba(167, 139, 250, 0.24);
    font-size: 12px;
    color: #e9d5ff;
}

/* ==================== Toast, Lock & Dimmer Overlays ==================== */
#pm-toast-box {
    position: fixed;
    right: 22px;
    bottom: 22px;
    width: min(340px, calc(100vw - 32px));
    background: linear-gradient(135deg, rgba(255, 255, 255, 0.11), rgba(15, 23, 42, 0.78));
    backdrop-filter: blur(26px) saturate(190%);
    -webkit-backdrop-filter: blur(26px) saturate(190%);
    border: 1px solid rgba(255, 255, 255, 0.18);
    border-left: 3.5px solid #ef4444;
    border-radius: 16px;
    padding: 13px 16px;
    color: #f8fafc;
    font-family: "Segoe UI Variable", "Segoe UI", sans-serif;
    box-shadow: 0 18px 42px rgba(0, 0, 0, 0.58), inset 0 1px 0 rgba(255, 255, 255, 0.18);
    z-index: 2147483646;
    display: none;
}
#pm-toast-box .pm-toast-title { font-size: 13px; font-weight: 700; margin-bottom: 4px; }
#pm-toast-box .pm-toast-msg { font-size: 12px; color: #cbd5e1; line-height: 1.45; }

#pm-lock-overlay {
    position: fixed;
    inset: 0;
    z-index: 2147483647;
    background: rgba(0, 0, 0, 0.01);
    display: none;
}
#pm-unlock-btn {
    position: fixed;
    right: 28px;
    bottom: 34px;
    background: rgba(15, 23, 42, 0.78);
    backdrop-filter: blur(22px) saturate(180%);
    -webkit-backdrop-filter: blur(22px) saturate(180%);
    color: #ffffff;
    border: 1px solid rgba(255, 255, 255, 0.22);
    border-radius: 999px;
    padding: 11px 22px;
    font-size: 13px;
    font-weight: 700;
    cursor: pointer;
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.55);
}
#pm-unlock-btn:hover { background: rgba(239, 68, 68, 0.9); }

#pm-dim-overlay {
    position: fixed;
    inset: 0;
    z-index: 2147483644;
    background: rgba(0, 0, 0, 0);
    pointer-events: none;
    display: none;
}
"""

_SCRIPT_TEMPLATE = r"""
(function () {
    if (window.__PLAYME_BRIDGE_INIT__) return;
    window.__PLAYME_BRIDGE_INIT__ = true;

    var PLAYME_LOGO_URI = __PLAYME_LOGO_JSON__;
    var DEV_AVATAR_URI = __DEV_AVATAR_JSON__;
    var DEV_INFO = __DEV_INFO_JSON__;
    var isTopFrame = false;
    try { isTopFrame = (window.self === window.top); } catch (e) { isTopFrame = false; }

    var isAndroidHost = !!(window.PlaymeAndroid);
    window.__PM_STATE__ = window.__PM_STATE__ || {
        widescreen: !isAndroidHost,
        videoFill: isAndroidHost,
        muted: false,
        zoomPct: 100,
        brightness: 100,
        fullscreen: false,
        videoPlaying: false,
        statusText: "Connecting...",
        statusOk: true,
        showBar: true,
        isMobile: isAndroidHost
    };

    // 1. Unified Host Bridge (Windows pywebview + Android PlaymeAndroid + ReactNativeWebView shim)
    var pendingMessages = [];
    function callHost(name) {
        var args = Array.prototype.slice.call(arguments, 1);
        if (window.PlaymeAndroid && typeof window.PlaymeAndroid[name] === "function") {
            try { return window.PlaymeAndroid[name].apply(window.PlaymeAndroid, args); } catch (e) {}
        }
        if (window.pywebview && window.pywebview.api && typeof window.pywebview.api[name] === "function") {
            try { return window.pywebview.api[name].apply(window.pywebview.api, args); } catch (e) {}
        }
        return null;
    }

    function flushPending() {
        while (pendingMessages.length > 0) {
            var m = pendingMessages.shift();
            if (window.PlaymeAndroid && typeof window.PlaymeAndroid.rn_post_message === "function") {
                callHost("rn_post_message", m);
            } else if (window.pywebview && window.pywebview.api && typeof window.pywebview.api.rn_post_message === "function") {
                callHost("rn_post_message", m);
            } else {
                pendingMessages.unshift(m);
                break;
            }
        }
    }

    window.ReactNativeWebView = {
        postMessage: function (msg) {
            var payload = (typeof msg === "string") ? msg : JSON.stringify(msg);
            if ((window.PlaymeAndroid && window.PlaymeAndroid.rn_post_message) ||
                (window.pywebview && window.pywebview.api && window.pywebview.api.rn_post_message)) {
                callHost("rn_post_message", payload);
            } else {
                pendingMessages.push(payload);
            }
        }
    };
    window.addEventListener("pywebviewready", flushPending);

    var AD_REDIRECT_PATTERNS = [
        "googlesyndication", "doubleclick", "adservice.google", "whos.amung.us",
        "popads", "propellerads", "adsterra", "hilltopads", "onclickads",
        "monetag", "exoclick", "adcash", "trafficjunky", "juicyads", "popcash",
        "t.me/", "telegram.me/"
    ];
    function isAdRedirectUrl(u) {
        if (!u) return false;
        var low = String(u).toLowerCase();
        for (var i = 0; i < AD_REDIRECT_PATTERNS.length; i++) {
            if (low.indexOf(AD_REDIRECT_PATTERNS[i]) !== -1) return true;
        }
        return false;
    }

    if (!window.__pmOpenPatched) {
        window.__pmOpenPatched = true;
        var origOpen = window.open;
        window.open = function (url, target) {
            if (isAdRedirectUrl(url)) return null;
            var s = String(url || "");
            if (isAndroidHost && window.PlaymeAndroid && typeof window.PlaymeAndroid.open_external === "function" &&
                (s.indexOf("http://") === 0 || s.indexOf("https://") === 0)) {
                try {
                    window.PlaymeAndroid.open_external(s);
                    return { closed: false, focus: function () {} };
                } catch (e) {}
            }
            return origOpen ? origOpen.apply(window, arguments) : null;
        };
        document.addEventListener("click", function (e) {
            var a = e.target && e.target.closest ? e.target.closest("a[href]") : null;
            if (a && isAdRedirectUrl(a.getAttribute("href"))) {
                e.preventDefault();
                e.stopPropagation();
            }
        }, true);
    }

    // 2. Rebrand NetMirror -> Playme & Clean Client Ad/Tracker Clutter
    function applyBrandingAndAdClean() {
        try {
            if (document.title && /netmirror/i.test(document.title)) {
                document.title = document.title.replace(/netmirror/gi, "Playme");
            }
        } catch (e) {}

        // Neutralize NetMirror update-check & tracker functions safely
        window.checkHeader = function () {};
        window.trackamung = function () {};
        window.showAdblockMessage = function () {};

        var logoLink = document.querySelector(".nav-logo a");
        if (logoLink && !logoLink.dataset.pmBranded) {
            logoLink.dataset.pmBranded = "1";
            logoLink.innerHTML = '<span style="display:inline-flex;align-items:center;gap:8px;color:#fff;font-weight:800;font-size:19px;"><img src="' + PLAYME_LOGO_URI + '" style="width:26px;height:26px;object-fit:contain;">Playme</span>';
        }

        var hdr = document.querySelector(".header");
        if (hdr && document.documentElement) {
            var navKids = hdr.querySelectorAll(".nav-container > *:not(.nav-logo):not(.search-container):not(.account):not(.download-app-container)");
            var hasVisibleNav = false;
            for (var k = 0; k < navKids.length; k++) {
                if ((navKids[k].textContent || "").trim().length > 0 || navKids[k].querySelector("a, button, select")) {
                    hasVisibleNav = true;
                    break;
                }
            }
            document.documentElement.classList.toggle("pm-header-empty", !hasVisibleNav);
        } else if (document.documentElement) {
            document.documentElement.classList.add("pm-header-empty");
        }

        // Replace bottom/any NetMirror/NF logo images cleanly (preserve .ott-img catalog badges)
        var oldLogos = document.querySelectorAll('.bottom-navigation-container img[src*="nf"], .bottom-navigation-container img[src*="netmirror"], .bottom-navigation-container img[src*="logo"], .bottom-navigation-container .center-logo img, img[src*="netmirror"], img[src*="icon_x192"], img[src*="maskable_icon"]');
        for (var i = 0; i < oldLogos.length; i++) {
            var im = oldLogos[i];
            if (im.classList.contains("ott-img") || im.closest("#setting-box .ott-act")) continue;
            if (!im.dataset.pmBranded) {
                im.dataset.pmBranded = "1";
                im.src = PLAYME_LOGO_URI;
                im.style.objectFit = "contain";
            }
        }

        // Replace visible "NetMirror" / "Net Mirror" text across DOM nodes with "Playme"
        try {
            if (document.body) {
                var walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null, false);
                var tNode;
                while ((tNode = walker.nextNode())) {
                    var par = tNode.parentElement;
                    if (!par) continue;
                    var tag = par.tagName;
                    if (tag === "SCRIPT" || tag === "STYLE" || tag === "TEXTAREA" || tag === "INPUT" || par.closest("#pm-dev-modal")) continue;
                    if (tNode.nodeValue && /net\s*mirror/i.test(tNode.nodeValue)) {
                        tNode.nodeValue = tNode.nodeValue.replace(/net\s*mirror/gi, "Playme");
                    }
                }
            }
        } catch (e) {}

        // Replace ALL Telegram boxes/buttons/headings ("Join Our TeleGram Channel Now", .telegram-btn, t.me) with Contact Developer & Instagram
        var tgBtns = document.querySelectorAll('.telegram-btn, a[href*="t.me"], a[href*="telegram.me"], .join-telegram');
        for (var tbi = 0; tbi < tgBtns.length; tbi++) {
            var tb = tgBtns[tbi];
            if (!tb || tb.dataset.pmTgReplaced || tb.closest(".pm-insta-contact-box")) continue;
            tb.dataset.pmTgReplaced = "1";

            // Climb up to the surrounding 2-column telegram banner wrapper if it only holds the telegram CTA + "Join Our TeleGram Channel Now" text
            var replaceTarget = tb;
            var p = tb.parentElement;
            for (var depth = 0; depth < 2 && p; depth++) {
                if (p === document.body || p.classList.contains("app") || p.classList.contains("body") || p.classList.contains("single-item")) break;
                var txt = (p.textContent || "").trim();
                if (p.children.length <= 4 && /tele\s*gram|join\s+our/i.test(txt) && txt.length < 220) {
                    replaceTarget = p;
                    p = p.parentElement;
                } else {
                    break;
                }
            }

            var box = document.createElement("div");
            box.className = "pm-insta-contact-box";
            box.innerHTML =
                '<div style="font-size:13px;font-weight:700;color:#e9d5ff;">Need Help or Updates? Contact Developer</div>' +
                '<div class="pm-insta-row">' +
                '  <a class="pm-insta-btn" href="' + DEV_INFO.instagram + '" target="_blank" rel="noopener noreferrer">Follow on Instagram (' + DEV_INFO.insta_handle + ')</a>' +
                '  <button type="button" class="pm-gbtn pm-tg-dev-open" style="height:36px;padding:0 14px;border-radius:999px;">Developer Info</button>' +
                '</div>';
            var devOpenBtn = box.querySelector(".pm-tg-dev-open");
            if (devOpenBtn) devOpenBtn.onclick = function () { openDevModal(); };
            var instaA = box.querySelector(".pm-insta-btn");
            if (instaA) {
                instaA.onclick = function (ev) {
                    if (isAndroidHost && window.PlaymeAndroid && typeof window.PlaymeAndroid.open_external === "function") {
                        ev.preventDefault();
                        window.PlaymeAndroid.open_external(DEV_INFO.instagram);
                    }
                };
            }
            if (replaceTarget.parentNode) {
                replaceTarget.parentNode.replaceChild(box, replaceTarget);
            }
        }
        // Clean up any leftover standalone "Join Our TeleGram Channel Now" headings/text nodes
        try {
            var allEls = document.querySelectorAll("h1,h2,h3,h4,h5,p,span,div,a,button");
            for (var ti = 0; ti < allEls.length; ti++) {
                var te = allEls[ti];
                if (te.closest("#pm-glass-bar, #pm-search-modal, #pm-dev-modal, #pm-mobile-bottom-nav, .pm-insta-contact-box")) continue;
                var own = (te.textContent || "").trim();
                if (te.children.length === 0 && /join\s*(our)?\s*tele\s*gram|tele\s*gram\s*channel/i.test(own)) {
                    te.style.display = "none";
                    te.textContent = "";
                }
            }
        } catch (e) {}

        var tgMsgs = document.querySelectorAll(".telegram-msg");
        for (var tmi = 0; tmi < tgMsgs.length; tmi++) {
            if (!tgMsgs[tmi].dataset.pmTgReplaced) {
                tgMsgs[tmi].dataset.pmTgReplaced = "1";
                tgMsgs[tmi].textContent = "Follow Developer " + DEV_INFO.name + " on Instagram " + DEV_INFO.insta_handle;
            }
        }

        // Capture native bottom nav action buttons (Home, Series, Movies, Setting) for Playme's clean single-row mobile dock
        var bnav = document.querySelector(".bottom-navigation-container");
        window.__PM_NATIVE_NAV__ = window.__PM_NATIVE_NAV__ || {};
        if (bnav) {
            var candidates = bnav.querySelectorAll("a, button, [onclick], div, span");
            for (var ni = 0; ni < candidates.length; ni++) {
                var c = candidates[ni];
                var lbl = (c.textContent || "").trim().toLowerCase();
                if (lbl === "home" && !window.__PM_NATIVE_NAV__.home) window.__PM_NATIVE_NAV__.home = c;
                else if ((lbl === "series" || lbl === "tv shows") && !window.__PM_NATIVE_NAV__.series) window.__PM_NATIVE_NAV__.series = c;
                else if (lbl === "movies" && !window.__PM_NATIVE_NAV__.movies) window.__PM_NATIVE_NAV__.movies = c;
                else if ((lbl === "setting" || lbl === "settings") && !window.__PM_NATIVE_NAV__.setting) window.__PM_NATIVE_NAV__.setting = c;
            }
            if (typeof window.__PM_REFRESH_MOB_NAV__ === "function") window.__PM_REFRESH_MOB_NAV__();
        }

        // Add subtle Developer Info + Instagram bar inside .info2 if present
        var info2 = document.querySelector(".info2");
        if (info2 && !document.getElementById("pm-info2-dev-card")) {
            var dc = document.createElement("div");
            dc.id = "pm-info2-dev-card";
            dc.className = "pm-inline-dev-foot";
            dc.innerHTML =
                '<span>Built by <b>' + DEV_INFO.name + '</b> (' + DEV_INFO.insta_handle + ')</span>' +
                '<span style="display:inline-flex;gap:6px;">' +
                '  <a class="pm-insta-btn" style="padding:5px 12px;font-size:11px;" href="' + DEV_INFO.instagram + '" target="_blank" rel="noopener noreferrer">Follow on Insta</a>' +
                '  <button type="button" class="pm-gbtn" id="pm-info2-dev-btn" style="height:28px;border-radius:999px;">Dev Info</button>' +
                '</span>';
            info2.appendChild(dc);
            dc.querySelector("#pm-info2-dev-btn").onclick = openDevModal;
            var ia2 = dc.querySelector(".pm-insta-btn");
            if (ia2) ia2.onclick = function (ev) {
                if (isAndroidHost && window.PlaymeAndroid && typeof window.PlaymeAndroid.open_external === "function") {
                    ev.preventDefault();
                    window.PlaymeAndroid.open_external(DEV_INFO.instagram);
                }
            };
        }

        // Override open_ott so cross-OTT clicks prompt/switch cleanly instead of dead-ending
        if (typeof window.open_ott === "function" && !window.open_ott.__pmPatched) {
            var patchedOpenOtt = function (id) {
                var hint = "";
                try {
                    var ev = window.event;
                    var tgt = ev && ev.target ? ev.target : null;
                    if (tgt && tgt.closest) {
                        if (tgt.closest(".pv_row, .result-pv")) hint = "pv";
                        else if (tgt.closest(".hs_row, .result-hs")) hint = "hs";
                        else if (tgt.closest(".nf_row, .result-nf")) hint = "nf";
                    }
                } catch (e) {}
                window.__PM_OPEN_TITLE__(String(id || ""), hint, "");
            };
            patchedOpenOtt.__pmPatched = true;
            window.open_ott = patchedOpenOtt;
        }
    }

    // 3. Multi-OTT Discovery, Global Switcher & Cross-OTT Availability Popup
    var DEFAULT_OTTS = [
        { key: "nf", id: "nf", label: "Netflix", img: "", badgeColor: "#e50914", badgeTxt: "N" },
        { key: "pv", id: "pv", label: "Prime Video", img: "", badgeColor: "#00a8e1", badgeTxt: "P" },
        { key: "hs", id: "hs", label: "Disney+ Hotstar", img: "", badgeColor: "#10b981", badgeTxt: "D+" }
    ];

    function discoverOtts() {
        var found = [];
        var seen = {};
        var els = document.querySelectorAll(".ott-act");
        for (var i = 0; i < els.length; i++) {
            var el = els[i];
            var oid = el.getAttribute("data-ott") || "";
            if (!oid) continue;
            var imgEl = el.querySelector("img");
            var src = imgEl ? (imgEl.getAttribute("src") || "") : "";
            var alt = imgEl ? (imgEl.getAttribute("alt") || "") : "";
            var low = (oid + " " + src + " " + alt).toLowerCase();
            var key = oid;
            var label = alt || oid.toUpperCase();
            if (low.indexOf("nf") !== -1 || low.indexOf("netflix") !== -1) { key = "nf"; label = "Netflix"; }
            else if (low.indexOf("pv") !== -1 || low.indexOf("prime") !== -1) { key = "pv"; label = "Prime Video"; }
            else if (low.indexOf("hs") !== -1 || low.indexOf("hotstar") !== -1 || low.indexOf("disney") !== -1) { key = "hs"; label = "Disney+ Hotstar"; }
            var isAct = el.classList.contains("active") || !!(el.closest && el.closest(".active"));
            if (!seen[oid]) {
                seen[oid] = true;
                found.push({ key: key, id: oid, label: label, img: src, active: isAct });
            }
        }
        try {
            if (found.length) {
                localStorage.setItem("pm_ott_catalog", JSON.stringify(found));
            } else {
                var saved = JSON.parse(localStorage.getItem("pm_ott_catalog") || "[]");
                if (Array.isArray(saved) && saved.length) found = saved;
            }
        } catch (e) {}
        DEFAULT_OTTS.forEach(function (d) {
            var hasKey = found.some(function (f) { return f.key === d.key || f.id === d.id; });
            if (!hasKey) found.push({ key: d.key, id: d.id, label: d.label, img: d.img, badgeColor: d.badgeColor, badgeTxt: d.badgeTxt, active: false });
        });
        return found;
    }

    function resolveOttIdMap() {
        var map = { nf: "nf", pv: "pv", hs: "hs" };
        discoverOtts().forEach(function (o) {
            if (o.key === "nf" || o.key === "pv" || o.key === "hs") map[o.key] = o.id;
        });
        return map;
    }

    function ottLabelFromKey(key) {
        if (!key) return "";
        var low = String(key).toLowerCase();
        if (low === "nf" || low.indexOf("netflix") !== -1) return "Netflix";
        if (low === "pv" || low.indexOf("prime") !== -1) return "Prime Video";
        if (low === "hs" || low.indexOf("hotstar") !== -1 || low.indexOf("disney") !== -1) return "Disney+ Hotstar";
        var match = discoverOtts().filter(function (o) { return o.id === key || o.key === key; })[0];
        return match ? match.label : String(key).toUpperCase();
    }

    function getCurrentOttLabel() {
        var act = discoverOtts().filter(function (o) { return o.active; })[0];
        if (act) return act.label;
        try { return localStorage.getItem("pm_active_ott") || "Current OTT"; } catch (e) { return "Current OTT"; }
    }

    function switchToOtt(targetOttId, pendingPostId, label) {
        var disp = label || ottLabelFromKey(targetOttId) || targetOttId;
        window.__PM_SHOW_TOAST__("Playme", "Switching OTT to " + disp + "...", "#a855f7", 4500);
        try {
            localStorage.setItem("pm_active_ott", disp);
            if (pendingPostId) sessionStorage.setItem("pm_pending_post", String(pendingPostId));
            else sessionStorage.removeItem("pm_pending_post");
        } catch (e) {}

        var body = new URLSearchParams();
        body.set("ott", targetOttId);
        fetch("/mobile/setting.php", {
            method: "POST",
            credentials: "include",
            headers: { "Content-Type": "application/x-www-form-urlencoded" },
            body: body.toString()
        }).then(function () {
            location.reload();
        }).catch(function () {
            window.__PM_SHOW_TOAST__("Playme", "Could not switch OTT automatically. Please try again.", "#ef4444", 3500);
        });
    }

    function openOttModal() {
        if (!isTopFrame || !document.body) return;
        var modal = document.getElementById("pm-ott-modal");
        if (!modal) {
            modal = document.createElement("div");
            modal.id = "pm-ott-modal";
            modal.innerHTML = [
                '<div class="pm-glass-panel" style="width:min(560px,100%);">',
                '  <div class="pm-modal-head">',
                '    <div class="pm-modal-title"><img src="' + PLAYME_LOGO_URI + '" style="width:22px;height:22px;object-fit:contain;"><span>Switch OTT Platform</span></div>',
                '    <button type="button" class="pm-close-x" id="pm-ott-close">✕</button>',
                '  </div>',
                '  <p style="font-size:12.5px;color:#cbd5e1;margin:0 0 10px;">Select any platform below to browse and stream its catalog:</p>',
                '  <div class="pm-ott-grid" id="pm-ott-grid"></div>',
                '</div>'
            ].join("");
            document.body.appendChild(modal);
            modal.querySelector("#pm-ott-close").onclick = function () { modal.classList.remove("open"); };
            modal.onclick = function (e) { if (e.target === modal) modal.classList.remove("open"); };
        }
        var grid = modal.querySelector("#pm-ott-grid");
        var list = discoverOtts();
        var curLabel = getCurrentOttLabel();
        grid.innerHTML = "";
        list.forEach(function (o) {
            var btn = document.createElement("button");
            btn.type = "button";
            btn.className = "pm-ott-card" + ((o.active || o.label === curLabel) ? " active" : "");
            btn.innerHTML =
                (o.img ? '<img src="' + o.img + '" alt="">' : '<span style="display:inline-flex;align-items:center;justify-content:center;width:36px;height:36px;border-radius:10px;background:' + (o.badgeColor || '#7c3aed') + ';color:#fff;font-size:17px;font-weight:900;">' + (o.badgeTxt || o.label.charAt(0)) + '</span>') +
                '<span>' + o.label + '</span>' +
                ((o.active || o.label === curLabel) ? '<span style="font-size:10px;color:#e9d5ff;">Active</span>' : '<span style="font-size:10px;color:#94a3b8;">Tap to switch</span>');
            btn.onclick = function () {
                modal.classList.remove("open");
                switchToOtt(o.id, "", o.label);
            };
            grid.appendChild(btn);
        });
        modal.classList.add("open");
    }

    function openOttSwitchPrompt(postId, suggestedOttKey, titleName) {
        if (!isTopFrame || !document.body) return;
        var map = resolveOttIdMap();
        var targetId = suggestedOttKey ? (map[suggestedOttKey] || suggestedOttKey) : "";
        var targetName = ottLabelFromKey(suggestedOttKey);
        var curName = getCurrentOttLabel();

        var modal = document.getElementById("pm-ott-switch-modal");
        if (!modal) {
            modal = document.createElement("div");
            modal.id = "pm-ott-switch-modal";
            modal.innerHTML = [
                '<div class="pm-glass-panel" style="width:min(520px,100%);text-align:center;">',
                '  <div class="pm-modal-head">',
                '    <div class="pm-modal-title"><img src="' + PLAYME_LOGO_URI + '" style="width:22px;height:22px;object-fit:contain;"><span id="pm-ots-head">Switch OTT Platform</span></div>',
                '    <button type="button" class="pm-close-x" id="pm-ots-close">✕</button>',
                '  </div>',
                '  <div id="pm-ots-msg" style="font-size:13.5px;color:#e2e8f0;line-height:1.5;margin-bottom:8px;"></div>',
                '  <div id="pm-ots-primary-wrap"></div>',
                '  <div style="font-size:11.5px;color:#94a3b8;margin:10px 0 6px;">Or choose another OTT to switch & watch:</div>',
                '  <div class="pm-ott-grid" id="pm-ots-grid"></div>',
                '</div>'
            ].join("");
            document.body.appendChild(modal);
            modal.querySelector("#pm-ots-close").onclick = function () { modal.classList.remove("open"); };
            modal.onclick = function (e) { if (e.target === modal) modal.classList.remove("open"); };
        }

        var headEl = modal.querySelector("#pm-ots-head");
        var msgEl = modal.querySelector("#pm-ots-msg");
        var priWrap = modal.querySelector("#pm-ots-primary-wrap");
        var otsGrid = modal.querySelector("#pm-ots-grid");

        var titlePrefix = titleName ? ('<b>"' + titleName + '"</b> ') : "This video ";
        if (targetId && targetName) {
            headEl.textContent = "Available on " + targetName;
            msgEl.innerHTML = titlePrefix + 'is on <b>' + targetName + '</b> (you are on <b>' + curName + '</b>). Switch OTT to play it?';
            priWrap.innerHTML = '<button type="button" class="pm-ott-cta-big" id="pm-ots-go">Switch to ' + targetName + ' &amp; Watch</button>';
            priWrap.querySelector("#pm-ots-go").onclick = function () {
                modal.classList.remove("open");
                switchToOtt(targetId, postId, targetName);
            };
        } else {
            headEl.textContent = "Different OTT Required";
            msgEl.innerHTML = titlePrefix + 'is not available on <b>' + curName + '</b>. Switch to the platform where it is available:';
            priWrap.innerHTML = "";
        }

        otsGrid.innerHTML = "";
        discoverOtts().forEach(function (o) {
            var b = document.createElement("button");
            b.type = "button";
            b.className = "pm-ott-card" + (o.label === targetName ? " active" : "");
            b.innerHTML =
                (o.img ? '<img src="' + o.img + '" alt="">' : '<span style="display:inline-flex;align-items:center;justify-content:center;width:34px;height:34px;border-radius:10px;background:' + (o.badgeColor || (o.key === 'nf' ? '#e50914' : o.key === 'pv' ? '#00a8e1' : '#10b981')) + ';color:#fff;font-size:16px;font-weight:900;">' + (o.badgeTxt || o.label.charAt(0)) + '</span>') +
                '<span>' + o.label + '</span>';
            b.onclick = function () {
                modal.classList.remove("open");
                switchToOtt(o.id, postId, o.label);
            };
            otsGrid.appendChild(b);
        });
        modal.classList.add("open");
    }

    window.__PM_OPEN_TITLE__ = function (id, ottKey, titleName) {
        if (!id) return;
        closeSearchModal();
        var t = (document.querySelector(".body") || document.body).getAttribute("data-time") || "";
        var extra = (document.querySelector(".body") || document.body).getAttribute("data-extra") || "";

        function openDirect() {
            if (typeof window.set_model_post === "function") {
                window.set_model_post(id);
            } else {
                window.__PM_SHOW_TOAST__("Playme", "Opening title...", "#a855f7", 2500);
            }
        }

        // Probe active OTT's post.php; if playable right away open directly, otherwise show OTT Switch popup!
        fetch(extra + "/mobile/post.php?id=" + encodeURIComponent(id) + "&t=" + encodeURIComponent(t), {
            credentials: "include"
        }).then(function (r) { return r.json(); }).then(function (data) {
            if (data && data.title && data.status !== "n") {
                openDirect();
                return;
            }
            openOttSwitchPrompt(id, ottKey, titleName || (data && data.title) || "");
        }).catch(function () {
            openOttSwitchPrompt(id, ottKey, titleName || "");
        });
    };

    function checkPendingOpen() {
        if (!isTopFrame) return;
        try {
            var pendingId = sessionStorage.getItem("pm_pending_post");
            if (!pendingId) return;
            var attempts = 0;
            var timer = setInterval(function () {
                attempts++;
                if (typeof window.set_model_post === "function") {
                    clearInterval(timer);
                    sessionStorage.removeItem("pm_pending_post");
                    setTimeout(function () { window.set_model_post(pendingId); }, 250);
                } else if (attempts > 36) {
                    clearInterval(timer);
                }
            }, 250);
        } catch (e) {}
    }

    var searchDataCache = [];
    var activeFilter = "all";
    var searchDebounce = null;

    function buildSearchModal() {
        if (!isTopFrame || !document.body || document.getElementById("pm-search-modal")) return;
        var modal = document.createElement("div");
        modal.id = "pm-search-modal";
        modal.innerHTML = [
            '<div class="pm-glass-panel">',
            '  <div class="pm-modal-head">',
            '    <div class="pm-modal-title"><img src="' + PLAYME_LOGO_URI + '" style="width:24px;height:24px;object-fit:contain;"><span>Playme Unified Search (All Platforms)</span></div>',
            '    <button type="button" class="pm-close-x" id="pm-search-close">✕</button>',
            '  </div>',
            '  <div class="pm-search-input-wrap">',
            '    <input id="pm-unified-input" type="text" placeholder="Search any movie or series across Netflix, Prime Video & Disney+ Hotstar..." autocomplete="off" />',
            '  </div>',
            '  <div class="pm-pop-chips">',
            '    <span class="pm-pop-lbl">Popular:</span>',
            '    <button type="button" class="pm-pop-chip" data-q="Stranger Things">Stranger Things</button>',
            '    <button type="button" class="pm-pop-chip" data-q="John Wick">John Wick</button>',
            '    <button type="button" class="pm-pop-chip" data-q="Money Heist">Money Heist</button>',
            '    <button type="button" class="pm-pop-chip" data-q="Wednesday">Wednesday</button>',
            '    <button type="button" class="pm-pop-chip" data-q="Avengers">Avengers</button>',
            '    <button type="button" class="pm-pop-chip" data-q="Dune">Dune</button>',
            '  </div>',
            '  <div class="pm-ott-tabs">',
            '    <button type="button" class="pm-ott-tab active" data-filter="all">All Platforms</button>',
            '    <button type="button" class="pm-ott-tab" data-filter="nf">Netflix</button>',
            '    <button type="button" class="pm-ott-tab" data-filter="pv">Prime Video</button>',
            '    <button type="button" class="pm-ott-tab" data-filter="hs">Disney+ Hotstar</button>',
            '  </div>',
            '  <div class="pm-search-grid" id="pm-search-grid">',
            '    <div class="pm-search-status">Type to search movies & series across all OTT platforms...</div>',
            '  </div>',
            '  <div class="pm-inline-dev-foot">',
            '    <span>Developed by <b>' + DEV_INFO.name + '</b> (' + DEV_INFO.handle + ')</span>',
            '    <span style="display:inline-flex;gap:6px;">',
            '      <a class="pm-insta-btn" style="padding:5px 12px;font-size:11px;" href="' + DEV_INFO.instagram + '" target="_blank" rel="noopener noreferrer">Instagram ' + DEV_INFO.insta_handle + '</a>',
            '      <button type="button" class="pm-gbtn" id="pm-search-dev-open" style="height:28px;border-radius:999px;">Dev Info</button>',
            '    </span>',
            '  </div>',
            '</div>'
        ].join("");
        document.body.appendChild(modal);

        modal.querySelector("#pm-search-close").onclick = closeSearchModal;
        var sDevBtn = modal.querySelector("#pm-search-dev-open");
        if (sDevBtn) sDevBtn.onclick = function () { closeSearchModal(); openDevModal(); };
        modal.onclick = function (e) { if (e.target === modal) closeSearchModal(); };

        var tabs = modal.querySelectorAll(".pm-ott-tab");
        for (var i = 0; i < tabs.length; i++) {
            tabs[i].onclick = function () {
                for (var j = 0; j < tabs.length; j++) tabs[j].classList.remove("active");
                this.classList.add("active");
                activeFilter = this.getAttribute("data-filter") || "all";
                renderSearchResults();
            };
        }

        var inp = modal.querySelector("#pm-unified-input");
        var popChips = modal.querySelectorAll(".pm-pop-chip");
        for (var p = 0; p < popChips.length; p++) {
            popChips[p].onclick = function () {
                var q = this.getAttribute("data-q") || "";
                if (inp) inp.value = q;
                document.getElementById("pm-search-grid").innerHTML = '<div class="pm-search-status">Searching all platforms...</div>';
                runUnifiedSearch(q);
            };
        }
        inp.addEventListener("input", function () {
            clearTimeout(searchDebounce);
            var q = inp.value.trim();
            document.getElementById("pm-search-grid").innerHTML = '<div class="pm-search-status">Searching all platforms...</div>';
            searchDebounce = setTimeout(function () { runUnifiedSearch(q); }, 450);
        });
    }

    function openSearchModal() {
        buildSearchModal();
        var modal = document.getElementById("pm-search-modal");
        if (!modal) return;
        modal.classList.add("open");
        var inp = document.getElementById("pm-unified-input");
        if (inp) {
            inp.focus();
            if (!searchDataCache.length) runUnifiedSearch(inp.value.trim());
        }
    }

    function closeSearchModal() {
        var modal = document.getElementById("pm-search-modal");
        if (modal) modal.classList.remove("open");
    }

    function runUnifiedSearch(query) {
        var grid = document.getElementById("pm-search-grid");
        if (!grid) return;
        var bodyEl = document.querySelector(".body") || document.body;
        var t = bodyEl.getAttribute("data-time") || "";
        var extra = bodyEl.getAttribute("data-extra") || "";
        var url = extra + "/mobile/search.php?s=" + encodeURIComponent(query) + "&t=" + encodeURIComponent(t) + "&ADSearch=true";

        fetch(url, { credentials: "include" })
            .then(function (r) { return r.json(); })
            .then(function (res) {
                var items = [];
                if (res && res.type === 2 && res.searchResult) {
                    var sr = res.searchResult;
                    if (sr.nf && Array.isArray(sr.nf.r)) {
                        sr.nf.r.forEach(function (x) {
                            if (x && x.id) items.push({ id: x.id, title: x.t || "", ott: "nf", label: "Netflix", img: "https://imgcdn.kim/nf/v/200/" + x.id + ".jpg" });
                        });
                    }
                    if (sr.pv && Array.isArray(sr.pv.r)) {
                        sr.pv.r.forEach(function (x) {
                            if (x && x.id) items.push({ id: x.id, title: x.t || "", ott: "pv", label: "Prime Video", img: "https://imgcdn.kim/pv/341/" + x.id + ".jpg" });
                        });
                    }
                    if (sr.hs && Array.isArray(sr.hs.r)) {
                        sr.hs.r.forEach(function (x) {
                            if (x && x.id) items.push({ id: x.id, title: x.t || "", ott: "hs", label: "Hotstar", img: "https://imgcdn.kim/hs/v/166/" + x.id + ".jpg" });
                        });
                    }
                } else if (res && Array.isArray(res.searchResult)) {
                    res.searchResult.forEach(function (x) {
                        if (x && x.id) {
                            var img = res.type === 1
                                ? "https://imgcdn.kim/poster/341/" + x.id + ".jpg"
                                : "https://imgcdn.kim/nf/v/200/" + x.id + ".jpg";
                            items.push({ id: x.id, title: x.t || "", ott: "nf", label: "Catalog", img: img });
                        }
                    });
                }
                searchDataCache = items;
                renderSearchResults();
            })
            .catch(function () {
                grid.innerHTML = '<div class="pm-search-status">Search unavailable until session is active.</div>';
            });
    }

    function renderSearchResults() {
        var grid = document.getElementById("pm-search-grid");
        if (!grid) return;
        var filtered = searchDataCache.filter(function (it) {
            return activeFilter === "all" || it.ott === activeFilter;
        });
        if (!filtered.length) {
            grid.innerHTML = '<div class="pm-search-status">No matching movies or series found.</div>';
            return;
        }
        grid.innerHTML = "";
        filtered.forEach(function (item) {
            var card = document.createElement("div");
            card.className = "pm-search-card";
            card.innerHTML =
                '<img loading="eager" referrerpolicy="no-referrer" src="' + item.img + '" data-id="' + item.id + '" alt="">' +
                '<span class="pm-ott-badge ' + item.ott + '">' + item.label + '</span>' +
                (item.title ? '<div class="pm-card-cap"></div>' : '');
            var imgEl = card.querySelector("img");
            if (imgEl) {
                imgEl.onerror = function () {
                    if (!this.dataset.fb) {
                        this.dataset.fb = "1";
                        this.src = "https://imgcdn.kim/poster/341/" + this.getAttribute("data-id") + ".jpg";
                    } else if (this.dataset.fb === "1") {
                        this.dataset.fb = "2";
                        this.src = "https://imgcdn.kim/nf/v/200/" + this.getAttribute("data-id") + ".jpg";
                    }
                };
            }
            var cap = card.querySelector(".pm-card-cap");
            if (cap) cap.textContent = item.title;
            card.onclick = function () { window.__PM_OPEN_TITLE__(item.id, item.ott, item.title); };
            grid.appendChild(card);
        });
    }

    // 4. Developer Info Liquid Glass Modal (Dr-MrBot / MOHAMMAD FAHAD)
    function buildDevModal() {
        if (!isTopFrame || !document.body || document.getElementById("pm-dev-modal")) return;
        var modal = document.createElement("div");
        modal.id = "pm-dev-modal";

        var skillsHtml = DEV_INFO.skills.map(function (s) {
            return '<span class="pm-dev-chip">' + s + '</span>';
        }).join("");

        var reposHtml = DEV_INFO.projects.map(function (p) {
            return '<a class="pm-repo-card" href="' + p.url + '" target="_blank" rel="noopener noreferrer"><span>' + p.name + '</span><span class="pm-repo-lang">' + p.lang + '</span></a>';
        }).join("");

        modal.innerHTML = [
            '<div class="pm-glass-panel pm-dev-panel">',
            '  <div class="pm-modal-head" style="margin-bottom:6px;">',
            '    <div class="pm-modal-title"><img src="' + PLAYME_LOGO_URI + '" style="width:22px;height:22px;object-fit:contain;"><span>About Developer</span></div>',
            '    <button type="button" class="pm-close-x" id="pm-dev-close">✕</button>',
            '  </div>',
            '  <div class="pm-dev-header">',
            '    <img class="pm-dev-avatar" src="' + DEV_AVATAR_URI + '" alt="MOHAMMAD FAHAD" />',
            '    <div class="pm-dev-name">' + DEV_INFO.name + '</div>',
            '    <span class="pm-dev-handle">' + DEV_INFO.handle + '</span>',
            '    <div class="pm-dev-role">' + DEV_INFO.role + '</div>',
            '  </div>',
            '  <p class="pm-dev-bio">' + DEV_INFO.bio + '</p>',
            '  <div class="pm-dev-chips">' + skillsHtml + '</div>',
            '  <div class="pm-dev-repos">' + reposHtml + '</div>',
            '  <div class="pm-dev-actions">',
            '    <a class="pm-dev-link insta" id="pm-dev-insta-link" href="' + DEV_INFO.instagram + '" target="_blank" rel="noopener noreferrer">Follow on Instagram (' + DEV_INFO.insta_handle + ')</a>',
            '    <a class="pm-dev-link primary" href="' + DEV_INFO.github + '" target="_blank" rel="noopener noreferrer">GitHub Profile</a>',
            '    <a class="pm-dev-link" href="' + DEV_INFO.website + '" target="_blank" rel="noopener noreferrer">fhivo.com</a>',
            '    <a class="pm-dev-link" href="mailto:' + DEV_INFO.email + '">Email Developer</a>',
            '  </div>',
            '</div>'
        ].join("");
        document.body.appendChild(modal);

        var instaEl = modal.querySelector("#pm-dev-insta-link");
        if (instaEl) {
            instaEl.onclick = function (ev) {
                if (isAndroidHost && window.PlaymeAndroid && typeof window.PlaymeAndroid.open_external === "function") {
                    ev.preventDefault();
                    window.PlaymeAndroid.open_external(DEV_INFO.instagram);
                }
            };
        }
        modal.querySelector("#pm-dev-close").onclick = function () { modal.classList.remove("open"); };
        modal.onclick = function (e) { if (e.target === modal) modal.classList.remove("open"); };
    }

    function openDevModal() {
        buildDevModal();
        var m = document.getElementById("pm-dev-modal");
        if (m) m.classList.add("open");
    }

    // 5. Apply Classes, Player Fullscreen Detection & Floating Liquid Glass Dock
    function applyClasses() {
        if (!document.documentElement) return;
        var st = window.__PM_STATE__;
        var mobileViewport = !!st.isMobile || window.innerWidth < 768;
        document.documentElement.classList.toggle("pm-widescreen", !!st.widescreen && !mobileViewport);
        document.documentElement.classList.toggle("pm-mobile", mobileViewport);
        document.documentElement.classList.toggle("pm-video-fill", !!st.videoFill);
        document.documentElement.classList.toggle("pm-fullscreen", !!st.fullscreen);
        document.documentElement.classList.toggle("pm-video-playing", !!st.videoPlaying);
        document.documentElement.classList.toggle("pm-has-bar", isTopFrame && !!st.showBar && !st.fullscreen && !st.videoPlaying);
    }

    function ensurePlayerFitBtn() {
        if (!isTopFrame || !document.body) return;
        var b = document.getElementById("pm-player-fit-btn");
        if (!b) {
            b = document.createElement("button");
            b.id = "pm-player-fit-btn";
            b.type = "button";
            document.body.appendChild(b);
            b.onclick = function () {
                window.__PM_STATE__.videoFill = !window.__PM_STATE__.videoFill;
                applyClasses();
                syncBarUI();
                syncPlayerStretch();
            };
        }
        var fillOn = !!window.__PM_STATE__.videoFill;
        b.textContent = fillOn ? "Fill Screen: ON" : "Fit Screen";
        b.classList.toggle("active", fillOn);
    }

    function syncPlayerStretch() {
        ensurePlayerFitBtn();
        try {
            if (typeof window.jwplayer === "function") {
                var jw = window.jwplayer("jw");
                if (jw && typeof jw.setConfig === "function") {
                    jw.setConfig({ stretching: window.__PM_STATE__.videoFill ? "fill" : "uniform" });
                }
            }
        } catch (e) {}
    }

    function checkPlayerFullViewport() {
        if (!document.body) return;
        var playerEl = document.querySelector("#player:not(.hide), .player:not(.hide)");
        var activeVideo = null;
        var videos = document.querySelectorAll("video");
        for (var i = 0; i < videos.length; i++) {
            var v = videos[i];
            if (v && (v.offsetWidth > 0 || v.offsetHeight > 0 || !v.paused)) {
                activeVideo = v;
                break;
            }
        }

        var oldAnc = document.querySelectorAll(".nm-player-ancestor");
        for (var j = 0; j < oldAnc.length; j++) {
            oldAnc[j].classList.remove("nm-player-ancestor");
        }

        var isPlayingNow = !!(playerEl || activeVideo);
        if (playerEl) {
            var media = playerEl.querySelector("video, iframe, .video-js, .jwplayer, .plyr");
            if (media) {
                var cur = media.parentElement;
                while (cur && cur !== playerEl && cur !== document.body) {
                    cur.classList.add("nm-player-ancestor");
                    cur = cur.parentElement;
                }
            }
            // Add quick Switch OTT button if JWPlayer hits playback error due to OTT mismatch
            var errEl = playerEl.querySelector(".jw-error-text");
            if (errEl && !playerEl.querySelector("#pm-player-ott-err-btn")) {
                var swBtn = document.createElement("button");
                swBtn.id = "pm-player-ott-err-btn";
                swBtn.type = "button";
                swBtn.className = "pm-ott-cta-big";
                swBtn.style.cssText = "width:auto;height:36px;padding:0 18px;font-size:12px;margin-top:10px;";
                swBtn.textContent = "Wrong OTT? Switch OTT Platform";
                swBtn.onclick = function () { openOttModal(); };
                errEl.appendChild(swBtn);
            }
        } else if (activeVideo && !isTopFrame) {
            var p = activeVideo.parentElement;
            while (p && p !== document.documentElement) {
                p.classList.add("nm-player-ancestor");
                p = p.parentElement;
            }
        }

        if (isTopFrame && window.__PM_STATE__.videoPlaying !== isPlayingNow) {
            window.__PM_STATE__.videoPlaying = isPlayingNow;
            applyClasses();
            syncBarUI();
            if (isPlayingNow) {
                syncPlayerStretch();
                if (isAndroidHost) callHost("rn_post_message", JSON.stringify({ type: "PLAY_FULLSCREEN" }));
            } else {
                if (isAndroidHost) callHost("rn_post_message", JSON.stringify({ type: "EXIT_FULLSCREEN" }));
            }
        } else if (isTopFrame && isPlayingNow) {
            ensurePlayerFitBtn();
        }
    }

    function buildGlassBar() {
        if (!isTopFrame || !document.body) return;
        var st = window.__PM_STATE__;
        if (!st.showBar) {
            var old = document.getElementById("pm-glass-bar");
            if (old) old.remove();
            return;
        }
        if (document.getElementById("pm-glass-bar")) {
            syncBarUI();
            return;
        }

        var svgBack = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M15 18l-6-6 6-6"/></svg>';
        var svgFwd = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18l6-6-6-6"/></svg>';
        var svgHome = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9.5L12 3l9 6.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg>';
        var svgReload = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a9 9 0 1 1-2.64-6.36"/><polyline points="21 3 21 9 15 9"/></svg>';
        var svgSearch = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>';
        var svgWide = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="14" rx="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="18" x2="12" y2="21"/></svg>';
        var svgSun = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32l1.41 1.41M2 12h2m16 0h2M4.93 19.07l1.41-1.41m11.32-11.32l1.41-1.41"/></svg>';
        var svgVol = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/><path d="M19.07 4.93a10 10 0 0 1 0 14.14"/></svg>';
        var svgMute = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><line x1="23" y1="9" x2="17" y2="15"/><line x1="17" y1="9" x2="23" y2="15"/></svg>';
        var svgLock = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>';
        var svgDl = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>';
        var svgFs = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 3 21 3 21 9"/><polyline points="9 21 3 21 3 15"/><line x1="21" y1="3" x2="14" y2="10"/><line x1="3" y1="21" x2="10" y2="14"/></svg>';

        var svgOtt = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>';
        var bar = document.createElement("div");
        bar.id = "pm-glass-bar";
        bar.innerHTML = [
            '<div class="pm-bar-group">',
            '  <div class="pm-brand"><img src="' + PLAYME_LOGO_URI + '" alt="Playme"><span class="pm-brand-text"><span class="pm-play">Play</span><span class="pm-me">me</span></span></div>',
            '  <span id="pm-status-pill" class="pm-status-pill"><span class="pm-status-dot"></span><span id="pm-status-text">Live</span></span>',
            '  <div class="pm-pill-group">',
            '    <button type="button" class="pm-gbtn" id="pm-btn-back" title="Back">' + svgBack + '<span class="pm-desktop-only">Back</span></button>',
            '    <button type="button" class="pm-gbtn pm-desktop-only" id="pm-btn-fwd" title="Forward">' + svgFwd + '</button>',
            '    <button type="button" class="pm-gbtn pm-desktop-only" id="pm-btn-home" title="Home">' + svgHome + '<span>Home</span></button>',
            '    <button type="button" class="pm-gbtn" id="pm-btn-reload" title="Reload">' + svgReload + '</button>',
            '  </div>',
            '  <button type="button" class="pm-gbtn search-cta" id="pm-btn-search" title="Search All OTTs (Ctrl+K)">' + svgSearch + '<span class="pm-search-lbl">Search<span class="pm-mobile-hide-extra"> All</span></span></button>',
            '  <button type="button" class="pm-gbtn" id="pm-btn-ott" title="Switch OTT Platform">' + svgOtt + '<span>OTT</span></button>',
            '</div>',
            '<div class="pm-bar-group">',
            '  <button type="button" class="pm-gbtn pm-desktop-only active" id="pm-btn-wide" title="Toggle Widescreen">' + svgWide + '<span id="pm-wide-lbl">Widescreen</span></button>',
            '  <button type="button" class="pm-gbtn pm-desktop-only" id="pm-btn-fill" title="Video Fit vs Cover (V)">Fit</button>',
            '  <div class="pm-pill-group pm-desktop-only">',
            '    <button type="button" class="pm-gbtn" id="pm-btn-zout" title="Zoom Out">−</button>',
            '    <span class="pm-zoom-val" id="pm-zoom-val">100%</span>',
            '    <button type="button" class="pm-gbtn" id="pm-btn-zin" title="Zoom In">+</button>',
            '  </div>',
            '  <div id="pm-bright-wrap" class="pm-desktop-only">',
            '    <button type="button" class="pm-gbtn" id="pm-btn-bright" title="Screen Brightness">' + svgSun + '<span id="pm-bright-btn-lbl">100%</span></button>',
            '    <div id="pm-bright-popover">',
            '      <div class="pm-bright-head"><span>Screen Brightness</span><span id="pm-bright-pct">100%</span></div>',
            '      <input type="range" id="pm-bright-range" min="20" max="100" step="5" value="100" />',
            '    </div>',
            '  </div>',
            '  <button type="button" class="pm-gbtn pm-desktop-only" id="pm-btn-mute" title="Mute / Unmute">' + svgVol + '<span id="pm-mute-lbl">Audio</span></button>',
            '  <button type="button" class="pm-gbtn pm-desktop-only" id="pm-btn-lock" title="Lock Screen">' + svgLock + '</button>',
            '  <button type="button" class="pm-gbtn pm-desktop-only" id="pm-btn-dl" title="Downloads">' + svgDl + '</button>',
            '  <button type="button" class="pm-gbtn" id="pm-btn-dev" title="Developer Info (Dr-MrBot)"><img class="pm-dev-avatar-mini" src="' + DEV_AVATAR_URI + '" alt="Dev"><span class="pm-dev-lbl">Dev</span></button>',
            '  <button type="button" class="pm-gbtn pm-desktop-only" id="pm-btn-fs" title="Fullscreen (F11)">' + svgFs + '<span id="pm-fs-lbl">Fullscreen</span></button>',
            '</div>'
        ].join("");
        window.__PM_SVGS__ = { vol: svgVol, mute: svgMute };
        document.body.appendChild(bar);

        bar.querySelector("#pm-btn-back").onclick = function () { window.__PM_GO_BACK__(); };
        bar.querySelector("#pm-btn-fwd").onclick = function () { window.history.forward(); };
        bar.querySelector("#pm-btn-home").onclick = function () { callHost("go_home"); };
        bar.querySelector("#pm-btn-reload").onclick = function () { window.location.reload(); };
        bar.querySelector("#pm-btn-search").onclick = openSearchModal;
        bar.querySelector("#pm-btn-ott").onclick = openOttModal;
        bar.querySelector("#pm-btn-dev").onclick = openDevModal;
        bar.querySelector("#pm-btn-wide").onclick = function () {
            window.__PM_STATE__.widescreen = !window.__PM_STATE__.widescreen;
            applyClasses();
            syncBarUI();
            callHost("set_widescreen", window.__PM_STATE__.widescreen);
        };
        bar.querySelector("#pm-btn-fill").onclick = function () {
            window.__PM_STATE__.videoFill = !window.__PM_STATE__.videoFill;
            applyClasses();
            syncBarUI();
        };
        bar.querySelector("#pm-btn-zout").onclick = function () { callHost("zoom_step", -0.1); };
        bar.querySelector("#pm-btn-zin").onclick = function () { callHost("zoom_step", 0.1); };

        var pop = bar.querySelector("#pm-bright-popover");
        var rng = bar.querySelector("#pm-bright-range");
        bar.querySelector("#pm-btn-bright").onclick = function (e) {
            e.stopPropagation();
            pop.classList.toggle("open");
        };
        document.addEventListener("click", function (e) {
            if (pop.classList.contains("open") && !bar.querySelector("#pm-bright-wrap").contains(e.target)) {
                pop.classList.remove("open");
            }
        });
        rng.oninput = function () {
            var val = parseInt(rng.value, 10) || 100;
            window.__PM_STATE__.brightness = val;
            syncBarUI();
            callHost("set_brightness", val);
        };

        bar.querySelector("#pm-btn-mute").onclick = function () {
            window.__PM_STATE__.muted = !window.__PM_STATE__.muted;
            syncBarUI();
            callHost("set_muted", window.__PM_STATE__.muted);
        };
        bar.querySelector("#pm-btn-lock").onclick = function () {
            window.__PM_SET_LOCK__(true);
            window.__PM_SHOW_TOAST__("Screen Locked", "Click anywhere to reveal the Unlock button.", "#38bdf8", 2400);
        };
        bar.querySelector("#pm-btn-dl").onclick = function () { callHost("open_downloads"); };
        bar.querySelector("#pm-btn-fs").onclick = function () { callHost("toggle_fullscreen"); };

        var fsTimer = null;
        document.addEventListener("mousemove", function (e) {
            if (!window.__PM_STATE__.fullscreen && !window.__PM_STATE__.videoPlaying) return;
            if (e.clientY <= 52) {
                bar.classList.remove("pm-bar-hidden");
                clearTimeout(fsTimer);
                fsTimer = setTimeout(function () {
                    if (window.__PM_STATE__.fullscreen || window.__PM_STATE__.videoPlaying) {
                        bar.classList.add("pm-bar-hidden");
                    }
                }, 2600);
            }
        }, { passive: true });

        syncBarUI();
    }

    function syncBarUI() {
        var bar = document.getElementById("pm-glass-bar");
        if (!bar) return;
        var st = window.__PM_STATE__;
        var pill = bar.querySelector("#pm-status-pill");
        var stxt = bar.querySelector("#pm-status-text");
        if (pill && stxt) {
            stxt.textContent = st.statusText || "Live";
            pill.classList.toggle("offline", !st.statusOk);
        }
        var wide = bar.querySelector("#pm-btn-wide");
        var wlbl = bar.querySelector("#pm-wide-lbl");
        if (wide && wlbl) {
            wlbl.textContent = st.widescreen ? "Widescreen" : "Compact";
            wide.classList.toggle("active", !!st.widescreen);
        }
        var fillBtn = bar.querySelector("#pm-btn-fill");
        if (fillBtn) {
            fillBtn.textContent = st.videoFill ? "Cover" : "Fit";
            fillBtn.classList.toggle("active", !!st.videoFill);
        }
        var zv = bar.querySelector("#pm-zoom-val");
        if (zv) zv.textContent = (st.zoomPct || 100) + "%";

        var bbl = bar.querySelector("#pm-bright-btn-lbl");
        var bp = bar.querySelector("#pm-bright-pct");
        var br = bar.querySelector("#pm-bright-range");
        if (bbl) bbl.textContent = (st.brightness || 100) + "%";
        if (bp) bp.textContent = (st.brightness || 100) + "%";
        if (br) br.value = st.brightness || 100;

        var mb = bar.querySelector("#pm-btn-mute");
        if (mb && window.__PM_SVGS__) {
            mb.innerHTML = (st.muted ? window.__PM_SVGS__.mute : window.__PM_SVGS__.vol) + '<span>' + (st.muted ? "Muted" : "Audio") + '</span>';
            mb.classList.toggle("active", !!st.muted);
        }
        var fsb = bar.querySelector("#pm-btn-fs");
        var fsl = bar.querySelector("#pm-fs-lbl");
        if (fsb && fsl) {
            fsl.textContent = st.fullscreen ? "Exit FS" : "Fullscreen";
            fsb.classList.toggle("active", !!st.fullscreen);
        }
        bar.classList.toggle("pm-bar-hidden", !!(st.fullscreen || st.videoPlaying));
    }

    function buildMobileBottomNav() {
        if (!isTopFrame || !document.body) return;
        var svgHome = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9.5L12 3l9 6.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg>';
        var svgSeries = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="7" width="20" height="15" rx="2"/><polyline points="17 2 12 7 7 2"/></svg>';
        var svgMovies = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="2.18" ry="2.18"/><line x1="7" y1="2" x2="7" y2="22"/><line x1="17" y1="2" x2="17" y2="22"/><line x1="2" y1="12" x2="22" y2="12"/></svg>';
        var svgSetting = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9c.26.6.77 1 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>';
        var svgSearch = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>';
        var svgInsta = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/></svg>';

        function renderNav() {
            var nav = document.getElementById("pm-mobile-bottom-nav");
            if (!nav) {
                nav = document.createElement("div");
                nav.id = "pm-mobile-bottom-nav";
                document.body.appendChild(nav);
            }
            var nn = window.__PM_NATIVE_NAV__ || {};
            var hasNative = !!(nn.series || nn.movies || nn.setting);
            var modeKey = hasNative ? "native" : "basic";
            if (nav.dataset.mode === modeKey && nav.children.length > 0) return;
            nav.dataset.mode = modeKey;

            if (hasNative) {
                nav.innerHTML = [
                    '<button type="button" class="pm-mob-tab active" id="pm-mb-home">' + svgHome + '<span>Home</span></button>',
                    '<button type="button" class="pm-mob-tab" id="pm-mb-series">' + svgSeries + '<span>Series</span></button>',
                    '<button type="button" class="pm-mob-center-logo" id="pm-mb-center" title="Playme"><img src="' + PLAYME_LOGO_URI + '" alt="Playme"></button>',
                    '<button type="button" class="pm-mob-tab" id="pm-mb-movies">' + svgMovies + '<span>Movies</span></button>',
                    '<button type="button" class="pm-mob-tab" id="pm-mb-setting">' + svgSetting + '<span>Setting</span></button>',
                    '<button type="button" class="pm-mob-tab" id="pm-mb-dev"><img src="' + DEV_AVATAR_URI + '" style="width:18px;height:18px;border-radius:50%;object-fit:cover;border:1px solid #c084fc;" alt="Dev"><span>Dev</span></button>'
                ].join("");
                nav.querySelector("#pm-mb-home").onclick = function () {
                    if (window.__PM_NATIVE_NAV__.home) window.__PM_NATIVE_NAV__.home.click(); else callHost("go_home");
                };
                nav.querySelector("#pm-mb-series").onclick = function () {
                    if (window.__PM_NATIVE_NAV__.series) window.__PM_NATIVE_NAV__.series.click();
                };
                nav.querySelector("#pm-mb-center").onclick = function () { openSearchModal(); };
                nav.querySelector("#pm-mb-movies").onclick = function () {
                    if (window.__PM_NATIVE_NAV__.movies) window.__PM_NATIVE_NAV__.movies.click();
                };
                nav.querySelector("#pm-mb-setting").onclick = function () {
                    if (window.__PM_NATIVE_NAV__.setting) window.__PM_NATIVE_NAV__.setting.click();
                    else { var sb = document.querySelector(".setting-btn"); if (sb) sb.click(); }
                };
                nav.querySelector("#pm-mb-dev").onclick = openDevModal;
            } else {
                nav.innerHTML = [
                    '<button type="button" class="pm-mob-tab active" id="pm-mb-home">' + svgHome + '<span>Home</span></button>',
                    '<button type="button" class="pm-mob-tab" id="pm-mb-search">' + svgSearch + '<span>Search</span></button>',
                    '<button type="button" class="pm-mob-center-logo" id="pm-mb-center" title="Playme"><img src="' + PLAYME_LOGO_URI + '" alt="Playme"></button>',
                    '<button type="button" class="pm-mob-tab" id="pm-mb-dev"><img src="' + DEV_AVATAR_URI + '" style="width:18px;height:18px;border-radius:50%;object-fit:cover;border:1px solid #c084fc;" alt="Dev"><span>Dev</span></button>',
                    '<a class="pm-mob-tab" id="pm-mb-insta" href="' + DEV_INFO.instagram + '" target="_blank" rel="noopener noreferrer">' + svgInsta + '<span>Insta</span></a>'
                ].join("");
                nav.querySelector("#pm-mb-home").onclick = function () { callHost("go_home"); };
                nav.querySelector("#pm-mb-search").onclick = openSearchModal;
                nav.querySelector("#pm-mb-center").onclick = function () { callHost("go_home"); };
                nav.querySelector("#pm-mb-dev").onclick = openDevModal;
                nav.querySelector("#pm-mb-insta").onclick = function (ev) {
                    if (isAndroidHost && window.PlaymeAndroid && typeof window.PlaymeAndroid.open_external === "function") {
                        ev.preventDefault();
                        window.PlaymeAndroid.open_external(DEV_INFO.instagram);
                    }
                };
            }
        }
        window.__PM_REFRESH_MOB_NAV__ = renderNav;
        renderNav();
    }

    function ensureStyleAndOverlays() {
        applyClasses();
        if (!document.getElementById("pm-desktop-style")) {
            var style = document.createElement("style");
            style.id = "pm-desktop-style";
            style.textContent = __PLAYME_CSS_JSON__;
            var target = document.head || document.body || document.documentElement;
            if (target) target.appendChild(style);
        }
        if (isTopFrame && document.body) {
            applyBrandingAndAdClean();
            buildGlassBar();
            buildMobileBottomNav();
            if (!document.getElementById("pm-toast-box")) {
                var toast = document.createElement("div");
                toast.id = "pm-toast-box";
                toast.innerHTML = '<div class="pm-toast-title"></div><div class="pm-toast-msg"></div>';
                document.body.appendChild(toast);
            }
            if (!document.getElementById("pm-dim-overlay")) {
                var dim = document.createElement("div");
                dim.id = "pm-dim-overlay";
                document.body.appendChild(dim);
            }
            if (!document.getElementById("pm-lock-overlay")) {
                var lock = document.createElement("div");
                lock.id = "pm-lock-overlay";
                var btn = document.createElement("button");
                btn.id = "pm-unlock-btn";
                btn.type = "button";
                btn.textContent = "Unlock Screen";
                btn.onclick = function (e) {
                    e.stopPropagation();
                    lock.style.display = "none";
                };
                var hideTimer = null;
                lock.onclick = function () {
                    btn.style.display = "block";
                    clearTimeout(hideTimer);
                    hideTimer = setTimeout(function () { btn.style.display = "none"; }, 3000);
                };
                lock.appendChild(btn);
                document.body.appendChild(lock);
            }
        }
        checkPlayerFullViewport();
    }

    var obsScheduled = false;
    function scheduleCheck() {
        if (obsScheduled) return;
        obsScheduled = true;
        requestAnimationFrame(function () {
            obsScheduled = false;
            applyBrandingAndAdClean();
            checkPlayerFullViewport();
        });
    }
    try {
        var mo = new MutationObserver(scheduleCheck);
        mo.observe(document.documentElement || document, {
            childList: true,
            subtree: true,
            attributes: true,
            attributeFilter: ["class", "style"]
        });
    } catch (e) {}
    document.addEventListener("play", scheduleCheck, true);
    document.addEventListener("ended", scheduleCheck, true);
    window.addEventListener("resize", scheduleCheck, { passive: true });

    window.__PM_GO_BACK__ = function () {
        var sModal = document.getElementById("pm-search-modal");
        var dModal = document.getElementById("pm-dev-modal");
        var oModal = document.getElementById("pm-ott-modal");
        var osModal = document.getElementById("pm-ott-switch-modal");
        if (osModal && osModal.classList.contains("open")) { osModal.classList.remove("open"); return; }
        if (oModal && oModal.classList.contains("open")) { oModal.classList.remove("open"); return; }
        if (sModal && sModal.classList.contains("open")) { sModal.classList.remove("open"); return; }
        if (dModal && dModal.classList.contains("open")) { dModal.classList.remove("open"); return; }
        if (typeof pressfromAPP === "function") {
            try { pressfromAPP(); setTimeout(checkPlayerFullViewport, 120); return; } catch (e) {}
        }
        if (window.history.length > 1) {
            window.history.back();
        }
    };

    window.__PM_APPLY_HOST_STATE__ = function (patch) {
        if (patch && typeof patch === "object") {
            for (var k in patch) {
                if (Object.prototype.hasOwnProperty.call(patch, k)) {
                    window.__PM_STATE__[k] = patch[k];
                }
            }
        }
        ensureStyleAndOverlays();
        syncBarUI();
    };

    window.__PM_ENSURE_STYLE__ = ensureStyleAndOverlays;
    window.__PM_OPEN_SEARCH__ = openSearchModal;
    window.__PM_OPEN_DEV__ = openDevModal;
    window.__PM_OPEN_OTT__ = openOttModal;

    var toastTimer = null;
    window.__PM_SHOW_TOAST__ = function (title, message, color, durationMs) {
        ensureStyleAndOverlays();
        var box = document.getElementById("pm-toast-box");
        if (!box) return;
        box.style.borderLeftColor = color || "#ef4444";
        box.querySelector(".pm-toast-title").textContent = title || "";
        box.querySelector(".pm-toast-msg").textContent = message || "";
        box.style.display = "block";
        clearTimeout(toastTimer);
        if (durationMs !== 0) {
            toastTimer = setTimeout(function () { box.style.display = "none"; }, durationMs || 4500);
        }
    };

    window.__PM_SET_LOCK__ = function (locked) {
        ensureStyleAndOverlays();
        var lock = document.getElementById("pm-lock-overlay");
        var btn = document.getElementById("pm-unlock-btn");
        if (!lock) return;
        lock.style.display = locked ? "block" : "none";
        if (btn) btn.style.display = "block";
    };

    window.__PM_SET_DIM__ = function (level01) {
        ensureStyleAndOverlays();
        var dim = document.getElementById("pm-dim-overlay");
        if (!dim) return;
        var alpha = Math.max(0, Math.min(0.75, (1.0 - level01) * 0.8));
        if (alpha <= 0.02) {
            dim.style.display = "none";
        } else {
            dim.style.background = "rgba(0, 0, 0, " + alpha.toFixed(2) + ")";
            dim.style.display = "block";
        }
    };

    if (document.head && document.body) {
        ensureStyleAndOverlays();
        checkPendingOpen();
    } else {
        document.addEventListener("DOMContentLoaded", function () {
            ensureStyleAndOverlays();
            checkPendingOpen();
        });
        window.addEventListener("load", function () {
            ensureStyleAndOverlays();
            checkPendingOpen();
        });
    }

    document.addEventListener("keydown", function (e) {
        var tag = (e.target && e.target.tagName) ? e.target.tagName.toLowerCase() : "";
        var isTyping = (tag === "input" || tag === "textarea" || (e.target && e.target.isContentEditable));

        if (e.ctrlKey && (e.key === "k" || e.key === "K")) {
            e.preventDefault();
            openSearchModal();
            return;
        }
        if (e.key === "F11") {
            e.preventDefault();
            callHost("toggle_fullscreen");
            return;
        }
        if (e.key === "F5" || (e.ctrlKey && (e.key === "r" || e.key === "R"))) {
            e.preventDefault();
            window.location.reload();
            return;
        }
        if (e.altKey && e.key === "ArrowLeft") {
            e.preventDefault();
            window.__PM_GO_BACK__();
            return;
        }
        if (e.altKey && e.key === "ArrowRight") {
            e.preventDefault();
            window.history.forward();
            return;
        }
        if (e.ctrlKey && (e.key === "l" || e.key === "L")) {
            e.preventDefault();
            window.__PM_SET_LOCK__(true);
            return;
        }
        if (e.ctrlKey && (e.key === "=" || e.key === "+")) {
            e.preventDefault();
            callHost("zoom_step", 0.1);
            return;
        }
        if (e.ctrlKey && e.key === "-") {
            e.preventDefault();
            callHost("zoom_step", -0.1);
            return;
        }
        if (e.ctrlKey && e.key === "0") {
            e.preventDefault();
            callHost("zoom_reset");
            return;
        }
        if (e.key === "Escape") {
            if (window.__PM_STATE__.fullscreen) {
                callHost("toggle_fullscreen");
            } else {
                window.__PM_GO_BACK__();
            }
            return;
        }
        if (isTyping) return;

        if (e.key === "v" || e.key === "V") {
            window.__PM_STATE__.videoFill = !window.__PM_STATE__.videoFill;
            applyClasses();
            syncBarUI();
            return;
        }

        var video = document.querySelector("video");
        if (!video) return;

        if (e.code === "Space") {
            e.preventDefault();
            if (video.paused) video.play(); else video.pause();
        } else if (e.key === "ArrowRight") {
            video.currentTime = Math.min(video.duration || 1e9, video.currentTime + 10);
        } else if (e.key === "ArrowLeft") {
            video.currentTime = Math.max(0, video.currentTime - 10);
        } else if (e.key === "m" || e.key === "M") {
            window.__PM_STATE__.muted = !window.__PM_STATE__.muted;
            syncBarUI();
            callHost("set_muted", window.__PM_STATE__.muted);
        }
    }, false);
})();
"""


def build_playme_inject_script(logo_path: str, avatar_path: str) -> str:
    """Generate the complete Playme Liquid Glass + Search + Dev Info script."""
    logo_uri = file_to_data_uri(logo_path, "image/png")
    avatar_uri = file_to_data_uri(avatar_path, "image/jpeg")
    return (
        _SCRIPT_TEMPLATE
        .replace("__PLAYME_LOGO_JSON__", json.dumps(logo_uri))
        .replace("__DEV_AVATAR_JSON__", json.dumps(avatar_uri))
        .replace("__DEV_INFO_JSON__", json.dumps(DEV_INFO))
        .replace("__PLAYME_CSS_JSON__", json.dumps(PLAYME_CSS))
    )
