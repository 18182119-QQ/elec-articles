import re
from pathlib import Path

for f in sorted(Path(__file__).parent.glob("*.html")):
    if f.name == "index.html":
        continue
    h = f.read_text(encoding="utf-8")
    title = re.search(r"<title>(.*?)</title>", h).group(1)
    desc = re.search(r'name="description" content="(.*?)"', h).group(1)
    kw = re.search(r'name="keywords" content="(.*?)"', h).group(1)
    has_jsonld = "application/ld+json" in h
    print(f.name[:22], "|", title[:34], "|", desc[:44], "|", kw[:44], "|", has_jsonld)
