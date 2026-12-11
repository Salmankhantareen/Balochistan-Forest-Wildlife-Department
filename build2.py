#!/usr/bin/env python3
"""
Build v2 -> dist2/
  • injects shared header/footer into every page
  • concatenates styles.css (tokens/layout) + styles-v2.css (v2 layer)
  • sets aria-current on the active nav link
  • copies img/, media/, downloads/ and the JS bundle
"""
import pathlib, shutil, re

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "v2"
OUT = ROOT / "dist2"

if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()

header = (SRC / "parts/header.html").read_text(encoding="utf-8")
footer = (SRC / "parts/footer.html").read_text(encoding="utf-8")

css = (SRC / "styles.css").read_text(encoding="utf-8") + "\n\n" + (SRC / "styles-v2.css").read_text(encoding="utf-8")

(OUT / "assets").mkdir(parents=True, exist_ok=True)
(OUT / "assets/styles.css").write_text(css, encoding="utf-8")
shutil.copy(SRC / "js/app.js", OUT / "assets/app.js")
for d in ("img", "media", "downloads"):
    if (SRC / d).exists():
        shutil.copytree(SRC / d, OUT / d)

# which nav item lights up for each page
NAV = {
    "index.html": "index.html",
    "about.html": "about.html", "vision.html": "about.html", "organogram.html": "about.html",
    "rules.html": "about.html", "team.html": "about.html", "achievements.html": "about.html",
    "departments.html": "departments.html", "dept-forestry.html": "departments.html",
    "dept-wildlife.html": "departments.html", "dept-soil.html": "departments.html",
    "portfolio.html": "departments.html", "programme-tbttp.html": "departments.html",
    "programme-bcop.html": "departments.html", "programme-juniper.html": "departments.html",
    "programme-rangeland.html": "departments.html",
    "resources.html": "resources.html", "ecotourism.html": "resources.html", "climate.html": "resources.html",
    "downloads.html": "downloads.html",
    "news.html": "news.html", "jobs.html": "news.html",
    "news-rangeland-policy.html": "news.html", "news-cop31.html": "news.html",
    "news-quetta-green.html": "news.html",
    "forum.html": "news.html", "contact.html": "contact.html",
}

built = 0
for page in sorted(SRC.glob("*.html")):
    name = page.name
    html = page.read_text(encoding="utf-8")
    html = html.replace("<!--#HEADER-->", header).replace("<!--#FOOTER-->", footer)
    target = NAV.get(name)
    if target:
        html = re.sub(r'<a class="navlink" href="%s"(?: aria-current="page")?>' % re.escape(target),
                      '<a class="navlink" href="%s" aria-current="page">' % target, html, count=1)
    (OUT / name).write_text(html, encoding="utf-8")
    built += 1

print(f"built {built} pages -> {OUT}")
print("assets:", f"{sum(f.stat().st_size for f in (OUT/'assets').rglob('*') if f.is_file())//1024} KB css+js",
      "| media:", f"{sum(f.stat().st_size for f in (OUT/'media').rglob('*') if f.is_file())//1024} KB")
