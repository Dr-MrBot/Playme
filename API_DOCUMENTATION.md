# NetMirror API Documentation

Complete reference of all observed API endpoints, URLs, parameters, headers, and response structures used by NetMirror (`v3.0`, `net52.cc`).

---

## 1. Architecture & Authentication Flow

NetMirror does not hardcode its streaming host in the client binary. Instead, it follows a 3-step flow:

1. **Bootstrap Discovery (`check.php`)**: Probe the discovery domains to get the active web base URL (`token_hash`), download resolver (`stape`), and stream mirror list (`u`).
2. **Session & Verification**: Load the resolved `token_hash` URL (`https://net52.cc/mobile/home?app=1`), obtain session cookies, and complete `/mobile/verify2.php` if prompted.
3. **Catalog & Playback**: Once verified, the page embeds runtime tokens in HTML attributes (`data-time`, `data-extra`, `data-hash`, `data-addhash`) which are passed alongside session cookies (`withCredentials: true`) to fetch movies, series, episodes, search results, and JWPlayer video playlists.

### Required Headers
- **User-Agent**: Standard browser User-Agent with the app suffix appended:
  ```text
  Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 /OS.Gatu v3.0
  ```
- **Session Cookies**: All `/mobile/*.php` endpoints require active cookies (`withCredentials: true` / cookie jar).
- **Download Source Requests**: Requests to `token_hash` (on Android WebView) and `u` streamtape mirrors strip `X-Requested-With` (`X-Requested-With: ""`). Do **not** inject `X-Requested-With: ""` onto cross-origin video CDN requests.

---

## 2. Bootstrap & Server Discovery API

### `GET /check.php`
Probed sequentially or in batches with a ~5s timeout until a JSON payload with `token_hash` is returned.

**Discovery URLs (23 endpoints):**
1. `https://mobiledetect.app/check.php`
2. `https://mobidetect.art/check.php`
3. `https://mobidetect.cc/check.php`
4. `https://mobidetect.click/check.php`
5. `https://mobidetect.ink/check.php`
6. `https://mobidetect.live/check.php`
7. `https://mobidetect.pro/check.php`
8. `https://mobidetect.shop/check.php`
9. `https://mobidetect.site/check.php`
10. `https://mobidetect.space/check.php`
11. `https://mobidetect.store/check.php`
12. `https://mobidetect.vip/check.php`
13. `https://mobidetect.wiki/check.php`
14. `https://mobidetect.xyz/check.php`
15. `https://mobidetects.art/check.php`
16. `https://mobidetects.cc/check.php`
17. `https://mobidetects.info/check.php`
18. `https://mobidetects.ink/check.php`
19. `https://mobidetects.live/check.php`
20. `https://mobidetects.pro/check.php`
21. `https://mobidetects.store/check.php`
22. `https://mobidetects.top/check.php`
23. `https://mobidetects.xyz/check.php`

**Observed JSON Response:**
```json
{
  "token_hash": "aHR0cHM6Ly9uZXQ1Mi5jYy9tb2JpbGUvaG9tZT9hcHA9MQ==",
  "doms": false,
  "mwin": true,
  "popwin": true,
  "var": 1.0,
  "stape": "aHR0cHM6Ly9uZXQ1Mi5jYy9zdHJlYW10YXBlLnBocA==",
  "u": [
    "aHR0cHM6Ly9zdHJlYW10YXBlLmNvbQ==",
    "aHR0cHM6Ly9zdHJlYW10YXBlLm5ldA==",
    "aHR0cHM6Ly9zdHJlYW10YXBlLnRv",
    "aHR0cHM6Ly9zdGFwZS5mdW4="
  ]
}
```

**Base64-Decoded Values Observed:**
- `token_hash` → `https://net52.cc/mobile/home?app=1` (main web app base)
- `stape` → `https://net52.cc/streamtape.php` (download resolver endpoint)
- `u[]` → `https://streamtape.com`, `https://streamtape.net`, `https://streamtape.to`, `https://stape.fun`

---

## 3. Page Routes & Verification Endpoints

Base host (from `token_hash`): `https://net52.cc`

| Purpose | Method & URL | Notes |
| :--- | :--- | :--- |
| Home Page | `GET https://net52.cc/mobile/home?app=1` | Main catalog view (`Home - Android Mobile`). |
| Series Page | `GET https://net52.cc/mobile/series?app=1` | Series catalog view (`Series - Android Mobile`). |
| Verification Gate | `GET https://userver.net52.cc/?ffr455={addhash}&a=y&t={rand}` | Opened in external browser; `{addhash}` comes from `body[data-addhash]`. |
| Check Verification Status | `POST https://net52.cc/mobile/verify2.php` | Form body: `verify={addhash}`. Returns `{ "c": "y"|"n", "statusup": "All Done" | ... }`. |
| Refresh Session Data | `POST https://net52.cc/mobile/p.php` | Form body: `hash={data-hash}` (from `body[data-hash]`). Returns `{ "r": "y" }` to trigger reload. |
| App Info Modal | `GET https://net52.cc/mobile/app-info.php?os={os}` | Loaded in iframe for app download info. |
| Connectivity Probe | `GET https://clients3.google.com/generate_204` | Returns `204` when online. |
| Fallback Website | `https://netmirror.app` | Shown in APK error fallback UI. |

---

## 4. Movies & Series Catalog APIs

In `nf-custom.js`, `{extraurl}` comes from `$(".body").attr("data-extra")` (empty string means same origin `https://net52.cc`) and `{t}` comes from `$(".body").attr("data-time")`. All requests require session cookies (`withCredentials: true`).

### 4.1 Get Movie or Series Details (`post.php`)
```text
GET https://net52.cc/mobile/post.php?id={post_id}&t={t}
```
*(Or `{extraurl}/mobile/post.php?id={post_id}&t={t}`)*

**Query Parameters:**
- `id` — Movie or Series ID (`data-post`)
- `t` — Runtime timestamp token (`data-time`)

**Observed JSON Response Fields:**
- `status` — `"n"` indicates invalid/expired session (triggers page reload)
- `type` — `"t"` for TV series; otherwise movie
- `title`, `year`, `ua` (maturity rating), `match`, `runtime`, `hdsd`, `desc`
- `creator`, `director`, `writer`, `cast`, `short_cast`, `genre`
- `m_reason`, `m_desc` (maturity info), `thismovieis`, `oin`
- `resume`, `resume_time`, `resume_percent`, `resume_title`
- `lang` (array of `{ s, l }` audio language codes/labels), `d_lang` (default audio code)
- `suggest` (array of `{ id }` related titles)
- **Series-only fields (`type === "t"`):**
  - `last_ep` — Default/last episode ID (`VideoID`)
  - `season` — Array of `{ id, s, ep, sele }`
  - `episodes` — Array of `{ id, t, s, ep, time, complate }`
  - `nextPageShow` (`"1"` if more episodes), `nextPage`, `nextPageSeason`

---

### 4.2 Get Season Episodes & Pagination (`episodes.php`)
```text
GET https://net52.cc/mobile/episodes.php?s={season_id}&series={series_id}&t={t}&page={nextPage}
```

**Query Parameters:**
- `s` — Season ID (from `season[].id` or `nextPageSeason`)
- `series` — Series `post_id`
- `t` — Runtime timestamp token (`data-time`)
- `page` — *(Optional)* Next page index (`nextPage`)

**Observed JSON Response Fields:**
- `episodes` — Array of `{ id, t, s, ep, time, complate }`
- `lang`, `d_lang`
- `nextPageShow` (`"1"` if more pages), `nextPage`, `nextPageSeason`

---

### 4.3 Search & Multi-OTT Search (`search.php`)
```text
GET https://net52.cc/mobile/search.php?s={encoded_query}&t={t}&ADSearch={true|false}
```

**Query Parameters:**
- `s` — URL-encoded search query
- `t` — Runtime timestamp token (`data-time`)
- `ADSearch` — `false` (current OTT) or `true` (cross-OTT search)

**Observed JSON Response Fields:**
- `head` — Section heading text
- `type`:
  - `0` — Standard search: `searchResult` is array of `{ id, t }`, optional `error`
  - `1` — Top search: `searchResult` is array of `{ id, t }`
  - `2` — Advanced search: `searchResult` contains `{ nf: { error?, r: [...] }, pv: { error?, r: [...] }, hs: { error?, r: [...] } }`

---

## 5. Video Stream & Playback API

### 5.1 Fetch Video Playlist for Playback (`playlist.php`)
Used directly as the JWPlayer `playlist` source (`jwplayer('jw').setup({ playlist: ... })`).

```text
GET https://net52.cc/mobile/playlist.php?id={VideoID}&t={encoded_title}&tm={t}
```

**Query Parameters:**
- `id` — Movie `post_id` or Episode `id` (`ep_id`)
- `t` — URL-encoded title (`encodeURIComponent(title)`)
- `tm` — Runtime timestamp token (`data-time`)

**JWPlayer Setup Configuration Observed:**
- `hlshtml: true`, `safarihlsjs: true`, `androidhls: true`, `primary: "html5"`, `type: "mp4"` (plays HLS/MP4 playlists returned by `playlist.php`).

---

## 6. Posters & Thumbnails Image CDN

| Asset Type | URL Pattern |
| :--- | :--- |
| Main / Horizontal Poster | `https://imgcdn.kim/poster/h/{post_id}.jpg` |
| Top Search Poster | `https://imgcdn.kim/poster/341/{id}.jpg` |
| Episode Thumbnail | `https://imgcdn.kim/epimg/150/{ep_id}.jpg` |
| Netflix Vertical Card | `https://imgcdn.kim/nf/v/200/{id}.jpg` |
| PrimeVideo Horizontal Card | `https://imgcdn.kim/pv/341/{id}.jpg` |
| Disney+ Hotstar Card | `https://imgcdn.kim/hs/v/166/{id}.jpg` |

---

## 7. User Preferences, Watchlist & History APIs

All `POST` requests send `application/x-www-form-urlencoded` data with `withCredentials: true`:

| Endpoint | Body Parameters | Description |
| :--- | :--- | :--- |
| `POST https://net52.cc/mobile/language.php` | `lang={lang_code}` | Set preferred audio language (`s` from `lang[]`). |
| `POST https://net52.cc/mobile/setting.php` | `hd=hd` | Toggle HD setting. |
| `POST https://net52.cc/mobile/setting.php` | `ott={ott_id}` | Switch active OTT platform; returns `{ "error": "no" }` on success. |
| `POST https://net52.cc/mobile/MyWatchList.php` | `id={VideoID}` | Toggle item in watchlist; returns `{ "col": "success"\|"warning"\|"danger", "msg": "..." }`. |
| `POST https://net52.cc/mobile/recentplay.php` | `recentplay={VideoID \| "SE"+SeriesID}` | Record playback in Continue Watching / Recent Play. |
| `POST https://net52.cc/mobile/recentplay.php` | `deleteid={post_id}` | Remove item from Recent Play. |

---

## 8. Download Link Resolution Flow (`streamtape.php`)

When the page emits `downloadStart={dl_path}` (via `ReactNativeWebView.postMessage`):

1. **Fetch Stream Page HTML** across `u[]` mirrors from `check.php`:
   ```text
   GET {u[i]}/{dl_path}
   Headers:
     User-Agent: <Browser UA> /OS.Gatu v3.0
     X-Requested-With: ""
   ```
2. **Resolve Final `dlUrl`**:
   ```text
   POST https://net52.cc/streamtape.php
   Headers:
     Content-Type: application/x-www-form-urlencoded
   Body:
     stdata=<raw HTML response from step 1>
     streamDomain=<hostname of u[i], e.g. streamtape.com>
   ```
3. **Observed JSON Response:**
   - Success: `{ "status": "ok", "dlUrl": "https://..." }`
   - Error: `{ "status": "...", "errorMsg": "..." }`

---

## 9. Example Integration Snippet (JavaScript)

```javascript
// 1. Discover active host from check.php
async function discoverHost() {
  const domains = [
    "https://mobiledetect.app",
    "https://mobidetect.art",
    "https://mobidetect.cc",
    "https://mobidetect.click"
  ];
  for (const d of domains) {
    try {
      const res = await fetch(`${d}/check.php`);
      if (!res.ok) continue;
      const data = await res.json();
      if (data.token_hash) {
        return {
          homeUrl: atob(data.token_hash),
          stapeUrl: atob(data.stape),
          mirrors: (data.u || []).map(atob)
        };
      }
    } catch (_) {}
  }
  throw new Error("No discovery mirror responded");
}

// 2. Fetch movie/series metadata (requires authenticated session cookie + active `t` token)
async function getPostDetails(baseOrigin, postId, t) {
  const url = `${baseOrigin}/mobile/post.php?id=${encodeURIComponent(postId)}&t=${encodeURIComponent(t)}`;
  const res = await fetch(url, { credentials: "include" });
  return res.json();
}

// 3. Build JWPlayer / HLS playlist fetch URL
function getPlaylistUrl(baseOrigin, videoId, title, t) {
  return `${baseOrigin}/mobile/playlist.php?id=${encodeURIComponent(videoId)}&t=${encodeURIComponent(title)}&tm=${encodeURIComponent(t)}`;
}
```
