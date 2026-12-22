"""Submit site URLs to IndexNow (Bing/Yandex/Seznam/Naver)."""
import json
import urllib.request
from pathlib import Path

KEY = "df9e6c706bd569f0bb86c041accccaf0"
BASE = "https://18182119-qq.github.io/elec-articles"

URLS = [BASE + "/"] + sorted(
    BASE + "/" + p.name
    for p in Path(__file__).parent.glob("*.html")
    if p.name != "index.html"
)

payload = {
    "host": "18182119-qq.github.io",
    "key": KEY,
    "keyLocation": BASE + "/" + KEY + ".txt",
    "urlList": URLS,
}
req = urllib.request.Request(
    "https://api.indexnow.org/IndexNow",
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json; charset=utf-8"},
)
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print("IndexNow status:", r.status)
except urllib.error.HTTPError as e:
    # IndexNow may throttle datacenter IPs (403/429); informational only.
    print("IndexNow HTTP error:", e.code, "- will retry on next push")
