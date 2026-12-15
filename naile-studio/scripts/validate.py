from pathlib import Path
from bs4 import BeautifulSoup
from urllib.parse import urlparse, unquote
import subprocess

ROOT = Path(__file__).resolve().parents[1]
problems = []
allfiles = []
for lang in ["ky", "ru", "en"]:
    for part in ["", "services", "gallery", "about", "contact"]:
        src = ROOT / lang / part / "index.html" if part else ROOT / lang / "index.html"
        allfiles.append(src)
        h = BeautifulSoup(src.read_text("utf-8"), "html.parser")
        if h.html.get("lang") != lang:
            problems.append((src, "wrong locale"))
        if len(h.select("h1")) != 1:
            problems.append((src, "not one H1"))
        if len(h.select("header nav a")) != 5:
            problems.append((src, "wrong link count"))
        if len(h.select(".languages a")) != 3:
            problems.append((src, "missing language link"))
        if part == "about":
            if h.select("#reviews .review-card"):
                problems.append((src, "outdated sample reviews still present"))
            if not h.select_one('.review-invitation a[href$="contact/#leave-review"]'):
                problems.append((src, "review invitation link missing"))
        if part == "contact":
            form = h.select_one("#review-form")
            if form is None:
                problems.append((src, "review form missing"))
            else:
                if not h.select_one("#leave-review"):
                    problems.append((src, "review anchor missing"))
                ratings = [
                    int(node["value"]) for node in form.select('input[name="rating"]')
                ]
                if ratings != [1, 2, 3, 4, 5]:
                    problems.append((src, "review rating options invalid"))
                for field in ('input[name="name"]', 'textarea[name="review"]'):
                    node = form.select_one(field)
                    if node is None or not node.has_attr("required"):
                        problems.append(
                            (src, f"missing required review input: {field}")
                        )
        for node in h.find_all(["a", "script", "link", "img"]):
            attr = "href" if node.name in ("a", "link") else "src"
            url = node.get(attr)
            if not url or url.startswith(
                ("https:", "http:", "#", "mailto:", "data:", "tel:")
            ):
                continue
            if node.name == "script" and node.get("type") == "application/json":
                continue
            target = (src.parent / unquote(urlparse(url).path)).resolve()
            if target.is_dir():
                target /= "index.html"
            if not target.exists():
                problems.append((src, f"broken {attr}: {url}"))
        for langlink in h.select(".languages a"):
            if not langlink.get("hreflang"):
                problems.append((src, "missing hreflang"))

js = ROOT / "assets/js/main.js"
result = subprocess.run(["node", "--check", str(js)], capture_output=True, text=True)
if result.returncode:
    problems.append(("JS syntax", result.stderr))
print("HTML files:", len(allfiles), "Broken/link/semantic problems:", len(problems))
for p in problems:
    print("ERROR", p)
raise SystemExit(1 if problems else 0)
