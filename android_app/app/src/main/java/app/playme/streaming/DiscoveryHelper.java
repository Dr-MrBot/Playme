package app.playme.streaming;

import android.util.Base64;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.net.HttpURLConnection;
import java.net.InetSocketAddress;
import java.net.Socket;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

public final class DiscoveryHelper {

    public static final String CUSTOM_UA_SUFFIX = " /OS.Gatu v3.0";

    private static final String[] ENCODED_DOMAINS = new String[] {
        "aHR0cHM6Ly9tb2JpbGVkZXRlY3QuYXBw",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0LmFwcA==",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0MQ==",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0Mi5jb20=",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0My5jb20=",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0NC5jb20=",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0NS5jb20=",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0Ni5jb20=",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0Ny5jb20=",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0OC5jb20=",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0OS5jb20=",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0MTAuY29t",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0MTEuY29t",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0MTIuY29t",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0MTMuY29t",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0MTQuY29t",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0MTUuY29t",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0MTYuY29t",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0MTcuY29t",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0MTguY29t",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0MTkuY29t",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0MjAuY29t",
        "aHR0cHM6Ly9tb2JpZGV0ZWN0MjEuY29t"
    };

    private static final String ENCODED_CHECK_PATH = "L2NoZWNrLnBocA==";

    public static final class DiscoveryResult {
        public final String targetUrl;
        public final String stapeUrl;
        public final List<String> streamSources;
        public final String discoveryDomain;

        public DiscoveryResult(String targetUrl, String stapeUrl, List<String> streamSources, String discoveryDomain) {
            this.targetUrl = targetUrl;
            this.stapeUrl = stapeUrl;
            this.streamSources = streamSources;
            this.discoveryDomain = discoveryDomain;
        }
    }

    private DiscoveryHelper() {}

    public static String decodeB64(String value) {
        if (value == null || value.isEmpty()) return "";
        try {
            byte[] decoded = Base64.decode(value.trim(), Base64.DEFAULT);
            return new String(decoded, StandardCharsets.UTF_8).trim();
        } catch (Exception e) {
            return "";
        }
    }

    public static boolean checkInternet() {
        String[][] probes = new String[][] {
            {"clients3.google.com", "443"},
            {"1.1.1.1", "443"},
            {"8.8.8.8", "53"}
        };
        for (String[] probe : probes) {
            try (Socket s = new Socket()) {
                s.connect(new InetSocketAddress(probe[0], Integer.parseInt(probe[1])), 3000);
                return true;
            } catch (Exception ignored) {
            }
        }
        return false;
    }

    private static String httpGet(String rawUrl, String userAgent, int timeoutMs) throws Exception {
        HttpURLConnection conn = null;
        try {
            URL url = new URL(rawUrl);
            conn = (HttpURLConnection) url.openConnection();
            conn.setRequestMethod("GET");
            conn.setConnectTimeout(timeoutMs);
            conn.setReadTimeout(timeoutMs);
            conn.setInstanceFollowRedirects(true);
            conn.setRequestProperty("User-Agent", userAgent);
            conn.setRequestProperty("Accept", "application/json,text/html,*/*");
            int code = conn.getResponseCode();
            if (code < 200 || code >= 300) {
                throw new Exception("HTTP " + code);
            }
            StringBuilder sb = new StringBuilder();
            try (BufferedReader br = new BufferedReader(new InputStreamReader(conn.getInputStream(), StandardCharsets.UTF_8))) {
                String line;
                while ((line = br.readLine()) != null) {
                    sb.append(line).append('\n');
                }
            }
            return sb.toString();
        } finally {
            if (conn != null) conn.disconnect();
        }
    }

    public static DiscoveryResult discover(String userAgent) {
        String checkPath = decodeB64(ENCODED_CHECK_PATH);
        for (String b64Domain : ENCODED_DOMAINS) {
            String domain = decodeB64(b64Domain);
            if (domain.isEmpty() || !domain.contains(".")) continue;
            try {
                String raw = httpGet(domain + checkPath, userAgent, 6500);
                JSONObject data = new JSONObject(raw);
                String targetUrl = decodeB64(data.optString("token_hash", ""));
                if (targetUrl.startsWith("http://") || targetUrl.startsWith("https://")) {
                    String stapeUrl = data.optString("stape", "");
                    List<String> sources = new ArrayList<>();
                    JSONArray arr = data.optJSONArray("u");
                    if (arr != null) {
                        for (int i = 0; i < arr.length(); i++) {
                            String item = arr.optString(i, "");
                            if (!item.isEmpty()) sources.add(item);
                        }
                    }
                    return new DiscoveryResult(targetUrl, stapeUrl, sources, domain);
                }
            } catch (Exception ignored) {
            }
        }
        return null;
    }

    public static String resolveDownloadUrl(String stapeUrl, String payload, String userAgent) {
        if (stapeUrl == null || stapeUrl.isEmpty() || payload == null || payload.isEmpty()) return null;
        try {
            String raw = httpGet(stapeUrl + "?v=" + payload, userAgent, 8000);
            try {
                JSONObject obj = new JSONObject(raw);
                String u = obj.optString("url", "");
                if (!u.isEmpty()) return u;
            } catch (Exception ignored) {
            }
            Matcher m = Pattern.compile("window\\.location\\.href\\s*=\\s*['\"](https?://[^'\"]+)['\"]").matcher(raw);
            if (m.find()) return m.group(1);
            Matcher m2 = Pattern.compile("https?://[^\"'\\s<>]+").matcher(raw);
            if (m2.find()) return m2.group(0);
        } catch (Exception ignored) {
        }
        return null;
    }
}
