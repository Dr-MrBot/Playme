"""Dynamic server discovery and download resolution for NetMirror Desktop."""

from __future__ import annotations

import base64
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from typing import List, Optional, Tuple
import requests

# Decoded at runtime just like the original APK bundle
ENCODED_CHECK_DOMAINS: List[str] = [
    "aHR0cHM6Ly9tb2JpbGVkZXRlY3QuYXBw",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0LmFydA==",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0LmNj",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0LmNsaWNr",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0Lmluaw==",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0LmxpdmU=",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0LnBybw==",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0LnNob3A=",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0LnNpdGU=",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0LnNwYWNl",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0LnN0b3Jl",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0LnZpcA==",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0Lndpa2k=",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0Lnh5eg==",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0cy5hcnQ=",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0cy5jYw==",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0cy5pbmZv",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0cy5pbms=",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0cy5saXZl",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0cy5wcm8=",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0cy5zdG9yZQ==",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0cy50b3A=",
    "aHR0cHM6Ly9tb2JpZGV0ZWN0cy54eXo=",
]

ENCODED_CHECK_PATH = "L2NoZWNrLnBocA=="  # /check.php
CONNECTIVITY_CHECK_URL = "https://clients3.google.com/generate_204"
FALLBACK_WEBSITE_URL = "https://netmirror.app"
CUSTOM_UA_SUFFIX = " /OS.Gatu v3.0"


@dataclass
class DiscoveryResult:
    """Resolved backend configuration from check.php."""

    target_url: str
    stape_url: str
    stream_sources: List[str]
    discovery_domain: str


def _b64_decode(value: str) -> str:
    padded = value + "=" * (-len(value) % 4)
    return base64.b64decode(padded).decode("utf-8", errors="replace").strip()


def check_internet(timeout: float = 3.0) -> bool:
    """Verify basic internet connectivity."""
    try:
        resp = requests.get(CONNECTIVITY_CHECK_URL, timeout=timeout)
        return resp.status_code in (200, 204)
    except Exception:
        return False


def _probe_domain(domain: str, check_path: str, timeout: float) -> Optional[DiscoveryResult]:
    url = f"{domain}{check_path}"
    try:
        resp = requests.get(url, timeout=timeout)
        if not resp.ok:
            return None
        data = resp.json()
        if not isinstance(data, dict) or not data.get("token_hash"):
            return None

        target_url = _b64_decode(data["token_hash"])
        stape_raw = data.get("stape", "")
        stape_url = _b64_decode(stape_raw) if stape_raw else ""
        raw_sources = data.get("u") or []
        stream_sources = [
            _b64_decode(item) for item in raw_sources if isinstance(item, str) and item
        ]
        if target_url.startswith("http"):
            return DiscoveryResult(
                target_url=target_url,
                stape_url=stape_url,
                stream_sources=stream_sources,
                discovery_domain=domain,
            )
    except Exception:
        return None
    return None


def discover_endpoints(
    timeout: float = 5.0, skip_domains: Optional[set[str]] = None
) -> Optional[DiscoveryResult]:
    """Probe NetMirror discovery domains in small parallel batches and return the first valid config."""
    check_path = _b64_decode(ENCODED_CHECK_PATH)
    skip = skip_domains or set()
    domains = [_b64_decode(enc) for enc in ENCODED_CHECK_DOMAINS]
    domains = [d for d in domains if d not in skip]

    batch_size = 5
    for idx in range(0, len(domains), batch_size):
        batch = domains[idx : idx + batch_size]
        with ThreadPoolExecutor(max_workers=len(batch)) as pool:
            futures = {pool.submit(_probe_domain, d, check_path, timeout): d for d in batch}
            for fut in as_completed(futures):
                res = fut.result()
                if res is not None:
                    return res

    return None


def resolve_download_url(
    dl_path: str,
    stream_sources: List[str],
    stape_url: str,
    user_agent: str,
    timeout: float = 8.0,
) -> Tuple[bool, str, str]:
    """Resolve final download URL via stream sources + stape POST API."""
    if not stape_url or not stream_sources:
        return (False, "ERROR Code: 2", "Download API configuration is unavailable.")

    headers_get = {
        "User-Agent": user_agent,
        "X-Requested-With": "",
    }
    headers_post = {
        "Content-Type": "application/x-www-form-urlencoded",
        "User-Agent": user_agent,
    }

    for source_base in stream_sources:
        full_src = f"{source_base.rstrip('/')}/{dl_path.lstrip('/')}"
        try:
            src_resp = requests.get(full_src, headers=headers_get, timeout=timeout)
            if not src_resp.ok:
                continue

            match = re.match(r"^https?://([^/?#]+)", source_base)
            stream_domain = match.group(1) if match else ""

            post_resp = requests.post(
                stape_url,
                data={"stdata": src_resp.text, "streamDomain": stream_domain},
                headers=headers_post,
                timeout=timeout,
            )
            payload = post_resp.json()
            if payload.get("status") != "ok":
                err_msg = str(payload.get("errorMsg") or "Something Wrong With Download Link")
                return (False, "ERROR Code: 1", err_msg)

            dl_url = str(payload.get("dlUrl") or "").strip()
            if dl_url:
                return (True, dl_url, "Download link resolved.")
        except Exception:
            continue

    return (False, "ERROR Code: 2", "Something Wrong With API url")
