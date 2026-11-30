package app.playme.streaming;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.app.DownloadManager;
import android.content.Context;
import android.content.Intent;
import android.content.pm.ActivityInfo;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.os.Handler;
import android.os.Looper;
import android.os.Message;
import android.view.View;
import android.view.ViewGroup;
import android.view.Window;
import android.view.WindowManager;
import android.webkit.CookieManager;
import android.webkit.JavascriptInterface;
import android.webkit.URLUtil;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.FrameLayout;
import android.widget.Toast;

import org.json.JSONObject;

import java.io.BufferedReader;
import java.io.ByteArrayInputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.Map;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

public class MainActivity extends Activity {

    private FrameLayout rootLayout;
    private WebView webView;
    private WebChromeClient chromeClient;
    private FrameLayout customViewContainer;
    private View customView;
    private WebChromeClient.CustomViewCallback customViewCallback;

    private final Handler mainHandler = new Handler(Looper.getMainLooper());
    private final ExecutorService executor = Executors.newCachedThreadPool();

    private String customUserAgent;
    private String injectScript = "";
    private volatile DiscoveryHelper.DiscoveryResult discoveryResult;
    private volatile boolean isFullscreen = false;
    private int currentTextZoom = 100;

    @SuppressLint({"SetJavaScriptEnabled", "AddJavascriptInterface"})
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        Window win = getWindow();
        win.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        win.setStatusBarColor(Color.parseColor("#070412"));
        win.setNavigationBarColor(Color.parseColor("#070412"));

        rootLayout = new FrameLayout(this);
        rootLayout.setBackgroundColor(Color.parseColor("#070412"));

        webView = new WebView(this);
        webView.setBackgroundColor(Color.parseColor("#070412"));

        customViewContainer = new FrameLayout(this);
        customViewContainer.setBackgroundColor(Color.BLACK);
        customViewContainer.setVisibility(View.GONE);

        rootLayout.addView(webView, new FrameLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        rootLayout.addView(customViewContainer, new FrameLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        setContentView(rootLayout);

        injectScript = loadAssetText("playme_inject.js");

        WebSettings settings = webView.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setDatabaseEnabled(true);
        settings.setMediaPlaybackRequiresUserGesture(false);
        settings.setAllowFileAccess(true);
        settings.setAllowContentAccess(true);
        settings.setLoadWithOverviewMode(true);
        settings.setUseWideViewPort(true);
        settings.setSupportMultipleWindows(true);
        settings.setJavaScriptCanOpenWindowsAutomatically(true);
        settings.setMixedContentMode(WebSettings.MIXED_CONTENT_ALWAYS_ALLOW);

        String baseUa = settings.getUserAgentString();
        if (baseUa == null) baseUa = "Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 Chrome/124.0.0.0 Mobile Safari/537.36";
        customUserAgent = baseUa + DiscoveryHelper.CUSTOM_UA_SUFFIX;
        settings.setUserAgentString(customUserAgent);

        CookieManager cm = CookieManager.getInstance();
        cm.setAcceptCookie(true);
        cm.setAcceptThirdPartyCookies(webView, true);

        webView.addJavascriptInterface(new PlaymeBridge(), "PlaymeAndroid");

        webView.setWebViewClient(new WebViewClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                Uri uri = request.getUrl();
                if (uri != null && isBlockedAdUrl(uri.toString())) {
                    return new WebResourceResponse("text/plain", "utf-8", new ByteArrayInputStream(new byte[0]));
                }
                return super.shouldInterceptRequest(view, request);
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                Uri uri = request.getUrl();
                if (uri == null) return false;
                String raw = uri.toString();
                if (isBlockedAdUrl(raw)) {
                    return true;
                }
                String scheme = uri.getScheme() != null ? uri.getScheme().toLowerCase() : "";
                String host = uri.getHost() != null ? uri.getHost().toLowerCase() : "";
                if ("mailto".equals(scheme) || "tel".equals(scheme)) {
                    openExternalUri(uri);
                    return true;
                }
                if (host.contains("github.com") || host.contains("fhivo.com") || host.contains("instagram.com")) {
                    openExternalUri(uri);
                    return true;
                }
                if ("http".equals(scheme) || "https".equals(scheme)) {
                    Map<String, String> headers = new HashMap<>();
                    headers.put("X-Requested-With", "");
                    view.loadUrl(raw, headers);
                    return true;
                }
                return false;
            }

            @Override
            public void onPageStarted(WebView view, String url, android.graphics.Bitmap favicon) {
                super.onPageStarted(view, url, favicon);
                if (url != null && (url.startsWith("http://") || url.startsWith("https://"))) {
                    injectPlaymeScript();
                }
            }

            @Override
            public void onPageFinished(WebView view, String url) {
                super.onPageFinished(view, url);
                CookieManager.getInstance().flush();
                if (url != null && (url.startsWith("http://") || url.startsWith("https://"))) {
                    injectPlaymeScript();
                    pushHostStatus("Live", true);
                }
            }
        });

        chromeClient = new WebChromeClient() {
            @Override
            public void onShowCustomView(View view, CustomViewCallback callback) {
                if (customView != null) {
                    callback.onCustomViewHidden();
                    return;
                }
                customView = view;
                customViewCallback = callback;
                customViewContainer.addView(view, new FrameLayout.LayoutParams(
                        ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
                customViewContainer.setVisibility(View.VISIBLE);
                webView.setVisibility(View.GONE);
                setImmersiveFullscreen(true, true);
            }

            @Override
            public void onHideCustomView() {
                if (customView == null) return;
                customViewContainer.setVisibility(View.GONE);
                customViewContainer.removeView(customView);
                customView = null;
                if (customViewCallback != null) {
                    customViewCallback.onCustomViewHidden();
                    customViewCallback = null;
                }
                webView.setVisibility(View.VISIBLE);
                setImmersiveFullscreen(false, false);
            }

            @Override
            public boolean onCreateWindow(WebView view, boolean isDialog, boolean isUserGesture, Message resultMsg) {
                if (!isUserGesture || resultMsg == null) return false;
                WebView.HitTestResult hit = view.getHitTestResult();
                if (hit != null && hit.getExtra() != null && !hit.getExtra().trim().isEmpty()) {
                    String extra = hit.getExtra().trim();
                    if (!isBlockedAdUrl(extra) && (extra.startsWith("http://") || extra.startsWith("https://"))) {
                        openExternalUri(Uri.parse(extra));
                        return false;
                    }
                }
                final WebView transportWebView = new WebView(MainActivity.this);
                transportWebView.setWebViewClient(new WebViewClient() {
                    private boolean handled = false;
                    private void handlePopupUrl(String rawUrl) {
                        if (handled || rawUrl == null || rawUrl.isEmpty() || "about:blank".equalsIgnoreCase(rawUrl)) return;
                        handled = true;
                        if (!isBlockedAdUrl(rawUrl) && (rawUrl.startsWith("http://") || rawUrl.startsWith("https://"))) {
                            openExternalUri(Uri.parse(rawUrl));
                        }
                        mainHandler.post(transportWebView::destroy);
                    }
                    @Override
                    public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest req) {
                        if (req != null && req.getUrl() != null) {
                            handlePopupUrl(req.getUrl().toString());
                        }
                        return true;
                    }
                    @Override
                    public void onPageStarted(WebView v, String url, android.graphics.Bitmap fav) {
                        handlePopupUrl(url);
                    }
                });
                WebView.WebViewTransport transport = (WebView.WebViewTransport) resultMsg.obj;
                transport.setWebView(transportWebView);
                resultMsg.sendToTarget();
                return true;
            }
        };
        webView.setWebChromeClient(chromeClient);

        webView.setDownloadListener((url, userAgent, contentDisposition, mimetype, contentLength) ->
                enqueueDownload(url, URLUtil.guessFileName(url, contentDisposition, mimetype), userAgent));

        webView.loadUrl("file:///android_asset/splash.html");
        startDiscovery();
    }

    private static boolean isBlockedAdUrl(String rawUrl) {
        if (rawUrl == null || rawUrl.isEmpty()) return false;
        String low = rawUrl.toLowerCase();
        String[] blocked = new String[] {
            "googlesyndication", "doubleclick", "whos.amung.us", "adservice.google",
            "popads", "propellerads", "adsterra", "hilltopads", "onclickads",
            "monetag", "exoclick", "adcash", "trafficjunky", "juicyads", "popcash",
            "t.me/", "telegram.me/"
        };
        for (String tok : blocked) {
            if (low.contains(tok)) return true;
        }
        return false;
    }

    private String loadAssetText(String name) {
        StringBuilder sb = new StringBuilder();
        try (BufferedReader br = new BufferedReader(new InputStreamReader(getAssets().open(name), StandardCharsets.UTF_8))) {
            String line;
            while ((line = br.readLine()) != null) {
                sb.append(line).append('\n');
            }
        } catch (Exception ignored) {
        }
        return sb.toString();
    }

    private void injectPlaymeScript() {
        if (injectScript == null || injectScript.isEmpty()) return;
        mainHandler.post(() -> {
            if (webView != null) {
                webView.evaluateJavascript(injectScript, null);
            }
        });
    }

    private void pushHostStatus(String text, boolean ok) {
        mainHandler.post(() -> {
            if (webView != null) {
                String safeText = JSONObject.quote(text);
                String js = "if(window.__PM_APPLY_HOST_STATE__){window.__PM_APPLY_HOST_STATE__({statusText:" + safeText + ",statusOk:" + (ok ? "true" : "false") + ",fullscreen:" + (isFullscreen ? "true" : "false") + ",isMobile:true});}";
                webView.evaluateJavascript(js, null);
            }
        });
    }

    private void startDiscovery() {
        executor.execute(() -> {
            boolean online = DiscoveryHelper.checkInternet();
            if (!online) {
                mainHandler.post(() -> webView.loadUrl("file:///android_asset/error_offline.html"));
                return;
            }
            DiscoveryHelper.DiscoveryResult res = DiscoveryHelper.discover(customUserAgent);
            discoveryResult = res;
            if (res == null || res.targetUrl == null || res.targetUrl.isEmpty()) {
                mainHandler.post(() -> webView.loadUrl("file:///android_asset/error_server.html"));
                return;
            }
            mainHandler.post(() -> {
                Map<String, String> headers = new HashMap<>();
                headers.put("X-Requested-With", "");
                webView.loadUrl(res.targetUrl, headers);
            });
        });
    }

    private void setImmersiveFullscreen(boolean enable, boolean landscape) {
        isFullscreen = enable;
        if (landscape) {
            setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE);
        } else {
            setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_UNSPECIFIED);
        }
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
            WindowManager.LayoutParams lp = getWindow().getAttributes();
            lp.layoutInDisplayCutoutMode = enable
                    ? WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES
                    : WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_DEFAULT;
            getWindow().setAttributes(lp);
        }
        View decor = getWindow().getDecorView();
        if (enable) {
            getWindow().addFlags(WindowManager.LayoutParams.FLAG_FULLSCREEN);
            decor.setSystemUiVisibility(
                    View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
                    | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
                    | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION
                    | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN
                    | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
                    | View.SYSTEM_UI_FLAG_FULLSCREEN);
        } else {
            getWindow().clearFlags(WindowManager.LayoutParams.FLAG_FULLSCREEN);
            decor.setSystemUiVisibility(View.SYSTEM_UI_FLAG_LAYOUT_STABLE);
        }
        pushHostStatus(discoveryResult != null ? "Live" : "Connecting...", true);
    }

    private void openExternalUri(Uri uri) {
        try {
            Intent intent = new Intent(Intent.ACTION_VIEW, uri);
            startActivity(intent);
        } catch (Exception ignored) {
        }
    }

    private void enqueueDownload(String url, String filename, String ua) {
        try {
            DownloadManager.Request req = new DownloadManager.Request(Uri.parse(url));
            req.setTitle(filename != null && !filename.isEmpty() ? filename : "Playme_Download.mp4");
            req.setDescription("Downloading with Playme");
            if (ua != null) req.addRequestHeader("User-Agent", ua);
            req.setNotificationVisibility(DownloadManager.Request.VISIBILITY_VISIBLE_NOTIFY_COMPLETED);
            req.setDestinationInExternalPublicDir(Environment.DIRECTORY_DOWNLOADS, filename != null && !filename.isEmpty() ? filename : "Playme_Video.mp4");
            DownloadManager dm = (DownloadManager) getSystemService(Context.DOWNLOAD_SERVICE);
            if (dm != null) {
                dm.enqueue(req);
                mainHandler.post(() -> Toast.makeText(this, "Download started", Toast.LENGTH_SHORT).show());
            }
        } catch (Exception e) {
            openExternalUri(Uri.parse(url));
        }
    }

    private final class PlaymeBridge {
        @JavascriptInterface
        public void rn_post_message(String msg) {
            if (msg == null) return;
            try {
                JSONObject obj = new JSONObject(msg);
                String t = obj.optString("type", "");
                if ("ROTATE_LANDSCAPE".equals(t) || "PLAY_FULLSCREEN".equals(t)) {
                    mainHandler.post(() -> setImmersiveFullscreen(true, true));
                } else if ("ROTATE_PORTRAIT".equals(t) || "EXIT_FULLSCREEN".equals(t)) {
                    mainHandler.post(() -> setImmersiveFullscreen(false, false));
                } else if ("DOWNLOAD".equals(t)) {
                    String payload = obj.optString("data", obj.optString("url", ""));
                    executor.execute(() -> {
                        DiscoveryHelper.DiscoveryResult res = discoveryResult;
                        String dlUrl = (res != null) ? DiscoveryHelper.resolveDownloadUrl(res.stapeUrl, payload, customUserAgent) : null;
                        if (dlUrl != null) {
                            enqueueDownload(dlUrl, "Playme_" + System.currentTimeMillis() + ".mp4", customUserAgent);
                        } else {
                            mainHandler.post(() -> Toast.makeText(MainActivity.this, "Could not resolve download link", Toast.LENGTH_SHORT).show());
                        }
                    });
                }
            } catch (Exception ignored) {
            }
        }

        @JavascriptInterface
        public void retry_discovery() {
            mainHandler.post(() -> {
                webView.loadUrl("file:///android_asset/splash.html");
                startDiscovery();
            });
        }

        @JavascriptInterface
        public void go_home() {
            mainHandler.post(() -> {
                DiscoveryHelper.DiscoveryResult res = discoveryResult;
                if (res != null && res.targetUrl != null) {
                    Map<String, String> headers = new HashMap<>();
                    headers.put("X-Requested-With", "");
                    webView.loadUrl(res.targetUrl, headers);
                } else {
                    startDiscovery();
                }
            });
        }

        @JavascriptInterface
        public void open_external(String rawUrl) {
            if (rawUrl == null || rawUrl.isEmpty() || isBlockedAdUrl(rawUrl)) return;
            mainHandler.post(() -> openExternalUri(Uri.parse(rawUrl)));
        }

        @JavascriptInterface
        public void open_downloads() {
            mainHandler.post(() -> {
                try {
                    startActivity(new Intent(DownloadManager.ACTION_VIEW_DOWNLOADS));
                } catch (Exception ignored) {
                }
            });
        }

        @JavascriptInterface
        public void toggle_fullscreen() {
            mainHandler.post(() -> setImmersiveFullscreen(!isFullscreen, !isFullscreen));
        }

        @JavascriptInterface
        public void set_brightness(int pct) {
            mainHandler.post(() -> {
                float val = Math.max(0.08f, Math.min(1.0f, pct / 100.0f));
                WindowManager.LayoutParams lp = getWindow().getAttributes();
                lp.screenBrightness = val;
                getWindow().setAttributes(lp);
            });
        }

        @JavascriptInterface
        public void set_muted(boolean muted) {
            mainHandler.post(() -> {
                if (webView != null) {
                    webView.evaluateJavascript("document.querySelectorAll('video,audio').forEach(function(m){m.muted=" + (muted ? "true" : "false") + ";});", null);
                }
            });
        }

        @JavascriptInterface
        public void set_widescreen(boolean enabled) {
        }

        @JavascriptInterface
        public void zoom_step(double delta) {
            mainHandler.post(() -> {
                currentTextZoom = Math.max(70, Math.min(150, currentTextZoom + (int) Math.round(delta * 100)));
                if (webView != null) webView.getSettings().setTextZoom(currentTextZoom);
            });
        }

        @JavascriptInterface
        public void zoom_reset() {
            mainHandler.post(() -> {
                currentTextZoom = 100;
                if (webView != null) webView.getSettings().setTextZoom(100);
            });
        }
    }

    @Override
    public void onBackPressed() {
        if (customView != null && chromeClient != null) {
            chromeClient.onHideCustomView();
            return;
        }
        webView.evaluateJavascript(
                "(function(){var ids=['pm-search-modal','pm-dev-modal','pm-ott-modal','pm-ott-switch-modal'];for(var i=0;i<ids.length;i++){var el=document.getElementById(ids[i]);if(el&&el.classList.contains('open')){window.__PM_GO_BACK__();return 'modal';}}if(document.querySelector('#player:not(.hide)')){window.__PM_GO_BACK__();return 'modal';}return 'pass';})()",
                value -> {
                    if (value != null && value.contains("modal")) {
                        return;
                    }
                    if (webView.canGoBack()) {
                        webView.goBack();
                    } else {
                        MainActivity.super.onBackPressed();
                    }
                });
    }

    @Override
    protected void onResume() {
        super.onResume();
        if (webView != null) webView.onResume();
    }

    @Override
    protected void onPause() {
        if (webView != null) webView.onPause();
        CookieManager.getInstance().flush();
        super.onPause();
    }

    @Override
    protected void onDestroy() {
        executor.shutdownNow();
        if (webView != null) {
            webView.destroy();
        }
        super.onDestroy();
    }
}
