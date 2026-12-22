"""Convert markdown articles to standalone SEO-friendly HTML pages.

Usage: python -X utf8 build_articles.py
Reads all .md files (except README.md) and writes <name>.html next to them.
"""
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).parent
BASE = "https://18182119-qq.github.io/elec-articles"
TOOL = "https://18182119-qq.github.io/elec-calc-tool/"

TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | 电气计算工具集</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="{keywords}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{title} | 电气计算工具集">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="article">
<meta property="og:url" content="{canonical}">
<script type="application/ld+json">
{jsonld}
</script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;background:#f0f2f5;color:#333;line-height:1.85}}
.topbar{{background:#1a3a5c;color:#fff;padding:12px 20px;display:flex;justify-content:space-between;align-items:center}}
.topbar a{{color:#fff;text-decoration:none;font-size:14px}}
.topbar .cta{{background:#f5a623;color:#1a3a5c;padding:6px 14px;border-radius:6px;font-weight:600}}
article{{max-width:820px;margin:0 auto;background:#fff;padding:40px 32px;margin-top:24px;margin-bottom:30px;border-radius:12px;box-shadow:0 2px 12px rgba(0,0,0,.08)}}
h1{{font-size:22px;color:#1a3a5c;margin-bottom:18px}}
h2{{font-size:18px;color:#1a3a5c;margin:26px 0 10px;border-left:4px solid #f5a623;padding-left:10px}}
h3{{font-size:16px;margin:18px 0 8px}}
p,li{{font-size:15px;margin-bottom:8px}}
ul,ol{{margin:8px 0 14px 24px}}
table{{border-collapse:collapse;width:100%;margin:14px 0;font-size:14px}}
th,td{{border:1px solid #ddd;padding:7px 10px;text-align:left}}
th{{background:#e8f0f8;color:#1a3a5c}}
tr:nth-child(even){{background:#fafbfd}}
code{{background:#f1f3f6;padding:2px 6px;border-radius:4px;font-size:14px}}
pre{{background:#1e2a36;color:#e8eef4;padding:16px;border-radius:8px;overflow-x:auto;margin:12px 0}}
pre code{{background:none;color:inherit;padding:0}}
blockquote{{border-left:4px solid #f5a623;background:#fff8e8;padding:10px 16px;margin:14px 0;border-radius:0 8px 8px 0}}
blockquote p{{margin:0}}
a{{color:#2d6a9f}}
.cta-bottom{{background:#fff3cd;border-radius:10px;padding:18px;text-align:center;margin:30px 0 0}}
.cta-bottom a{{color:#c00;font-weight:600}}
.footer{{text-align:center;padding:20px;font-size:12px;color:#999}}
</style>
</head>
<body>
<div class="topbar">
  <a href="{base}/">← 文章目录</a>
  <a class="cta" href="{tool}" target="_blank">🔧 免费在线计算工具</a>
</div>
<article>
{body}
</article>
<div class="footer">
  <p>© 2026 · <a href="https://github.com/18182119-QQ">GitHub</a></p>
</div>
</body>
</html>
"""


def extract_desc(html):
    m = re.search(r"<blockquote>\s*<p>(.*?)</p>", html, re.S)
    if m:
        text = re.sub(r"<[^>]+>", "", m.group(1))
        return text[:150].strip()
    m = re.search(r"<p>(.*?)</p>", html, re.S)
    text = re.sub(r"<[^>]+>", "", m.group(1)) if m else ""
    return text[:150].strip()


def extract_keywords(html):
    m = re.search(r"相关标签[:：](.+)$", html, re.M | re.S)
    if m:
        text = re.sub(r"<[^>]+>", " ", m.group(1))
        tags = re.findall(r"#([^#\s]+)", text)
        if tags:
            return "，".join(tags[:10])
    return "电气设计,计算工具,电气工程师"


def convert(md_path):
    raw = md_path.read_text(encoding="utf-8")
    body = markdown.markdown(raw, extensions=["tables", "fenced_code"])
    title = re.search(r"<h1>(.*?)</h1>", body, re.S).group(1)
    title = re.sub(r"<[^>]+>", "", title).strip()
    desc = extract_desc(body)
    keywords = extract_keywords(body)
    slug = md_path.stem
    canonical = BASE + "/" + slug + ".html"
    jsonld = (
        '{"@context":"https://schema.org","@type":"Article","headline":"%s",'
        '"description":"%s","keywords":"%s","inLanguage":"zh-CN",'
        '"url":"%s","author":{"@type":"Person","name":"电气工程师工具集"}}'
        % (title, desc.replace('"', "'"), keywords, canonical)
    )
    html = TEMPLATE.format(
        title=title, desc=desc, keywords=keywords, canonical=canonical,
        jsonld=jsonld, base=BASE, tool=TOOL, body=body,
    )
    out = md_path.with_suffix(".html")
    out.write_text(html, encoding="utf-8")
    print("OK %s (%d bytes)" % (out.name, len(html)))


if __name__ == "__main__":
    for md in sorted(ROOT.glob("*.md")):
        if md.name == "README.md":
            continue
        convert(md)
