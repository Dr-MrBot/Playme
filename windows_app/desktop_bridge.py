"""Edge WebView2 document-creation script wrapper for Playme Desktop."""

from __future__ import annotations

from playme_ui import build_playme_inject_script


def get_document_init_script(logo_path: str, avatar_path: str) -> str:
    """Return the complete DocumentCreation script for Playme Desktop."""
    return build_playme_inject_script(logo_path, avatar_path)
