#!/usr/bin/env python3
"""Tiny static build: inject shared header/footer, prefix <?=BASE?>, copy assets to dist/."""
import pathlib, shutil, re, sys

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "src"
DIST = ROOT / "dist"
PAGES = ["index.html", "about.html", "departments.html", "resources.html",
         "news.html", "downloads.html", "contact.html", "team.html"]

if DIST.exists():
    shutil.rmtree(DIST)
DIST.mkdir()

header = (SRC / "parts/header.html").read_text(encoding="utf-8")
footer = (SRC / "parts/footer.html").read_text(encoding="utf-8")


def page_title(html):
    m = re.search(r'<a class="navlink" href="index.html" aria-current="page">', html)
    return m


for name in PAGES:
    path = SRC / name
    if not path.exists():
        print(f"  skip {name} (missing)")
        continue
    html = path.read_text(encoding="utf-8")
    html = html.replace("<!--#HEADER-->", header).replace("<!--#FOOTER-->", footer)

    # active nav state: mark the navlink that matches this page
    nav_map = {
        "index.html": "index.html",
        "about.html": "about.html",
        "team.html": "team.html",
        "departments.html": "departments.html",
        "resources.html": "resources.html",
        "downloads.html": "downloads.html",
        "news.html": "news.html",
        "contact.html": "contact.html",
    }
    target = nav_map.get(name, name)
    html = html.replace(
        f'<a class="navlink" href="{target}" aria-current="page">',
        f'<a class="navlink" href="{target}">')  # reset any stray
    if name != "index.html":
        # remove the hard-coded home active state, then set the right one
        html = html.replace('<a class="navlink" href="index.html" aria-current="page">Home</a>',
                            '<a class="navlink" href="index.html">Home</a>')
        for slug in ["about.html", "departments.html", "resources.html",
                     "downloads.html", "news.html", "contact.html"]:
            if slug == target:
                html = html.replace(f'<a class="navlink" href="{slug}">',
                                    f'<a class="navlink" href="{slug}" aria-current="page">')
    else:
        html = html.replace('<a class="navlink" href="index.html" aria-current="page">Home</a>',
                            '<a class="navlink" href="index.html" aria-current="page">Home</a>')

    (DIST / name).write_text(html, encoding="utf-8")
    print(f"  built {name} ({len(html)//1024} KB)")

for folder in ["assets/css", "assets/js", "assets/img"]:
    (DIST / folder).mkdir(parents=True, exist_ok=True)

shutil.copy(SRC / "styles.css", DIST / "assets/css/styles.css")
shutil.copy(SRC / "js/main.js", DIST / "assets/js/main.js")
for img in (SRC / "img").iterdir():
    shutil.copy(img, DIST / "assets/img" / img.name)

print("done →", DIST)
