"""Submit site URLs to IndexNow (Bing/Yandex/Seznam/Naver)."""
import json
import urllib.request

KEY = "df9e6c706bd569f0bb86c041accccaf0"
BASE = "https://18182119-qq.github.io/elec-articles"

URLS = [
    BASE + "/",
    BASE + "/光伏投资收益计算完整指南.html",
    BASE + "/电缆载流量选择与截面计算详解.html",
    BASE + "/建筑电气负荷计算方法与实例.html",
    BASE + "/建筑节能改造方案与效益测算指南.html",
    BASE + "/无功补偿容量计算与电容器选型.html",
    BASE + "/变压器容量选择与负荷率计算详解.html",
    BASE + "/短路电流计算方法与工程应用.html",
]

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
with urllib.request.urlopen(req, timeout=30) as r:
    print("IndexNow status:", r.status)
