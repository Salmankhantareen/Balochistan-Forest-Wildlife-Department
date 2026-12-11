#!/usr/bin/env python3
"""
Bundle dist/ into one self-contained HTML file:
  • CSS inlined in <style>
  • JS inlined in <script>
  • every image inlined as a base64 data URI
  • internal page links rewritten to #hash targets inside the same document
Output: BFWD-Website.html (open anywhere, no server needed)
"""
import pathlib, re, base64, mimetypes

ROOT = pathlib.Path(__file__).parent
DIST = ROOT / "dist"
OUT = ROOT / "BFWD-Website.html"

css = (DIST / "assets/css/styles.css").read_text(encoding="utf-8")
js = (DIST / "assets/js/main.js").read_text(encoding="utf-8")


def data_uri(path: pathlib.Path) -> str:
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


img_cache = {}
for p in (DIST / "assets/img").iterdir():
    img_cache[p.name] = data_uri(p)


def inline_assets(html: str) -> str:
    html = re.sub(r'<link rel="stylesheet" href="assets/css/styles\.css">',
                  "<style>\n" + css + "\n</style>", html)
    html = re.sub(r'<script src="assets/js/main\.js" defer></script>',
                  "<script defer>\n" + js + "\n</script>", html)
    html = html.replace('href="assets/img/logo.png"', f'href="{img_cache["logo.png"]}"')
    html = re.sub(r'src="assets/img/([^"]+)"',
                  lambda m: f'src="{img_cache[m.group(1)]}"', html)
    return html


# ---------- page ids ------------------------------------------------------
PAGE_IDS = {
    "index.html": "home", "about.html": "about", "departments.html": "departments",
    "resources.html": "resources", "news.html": "news", "downloads.html": "downloads",
    "contact.html": "contact", "team.html": "team",
}


def page_body(html: str) -> str:
    main = re.search(r"<main id=\"main\">(.*?)</main>", html, re.S)
    return main.group(1) if main else ""


home = (DIST / "index.html").read_text(encoding="utf-8")

sections = []
for fname, pid in PAGE_IDS.items():
    src = (DIST / fname).read_text(encoding="utf-8")
    body = page_body(src)
    if fname == "index.html":
        sections.append(f'<div class="doc-page" id="{pid}" data-page="{pid}">{body}</div>')
    else:
        # inner pages get the page hero + content
        sections.append(
            f'<div class="doc-page" id="{pid}" data-page="{pid}" hidden>{body}</div>')

# ---------- link rewriting ------------------------------------------------
def rewrite(html: str) -> str:
    def repl(m):
        href = m.group(1)
        base, _, frag = href.partition("#")
        pid = PAGE_IDS.get(base)
        if pid:
            return f'href="#{pid}" data-nav="{pid}"' + (f' data-frag="{frag}"' if frag else "")
        return m.group(0)
    return re.sub(r'href="([a-z\-]+\.html(?:#[^"]*)?)"', repl, html)


combined = home
for s in sections:
    combined = combined.replace("</main>", s + "</main>", 1) if False else combined

# build the final document by hand: head from home, then header + all pages + footer
head = combined.split("<!-- ============================ HEADER")[0]
header_start = combined.index("<!-- ============================ HEADER")
main_start = combined.index("<main id=\"main\">")
footer_start = combined.index("<!-- ============================ FOOTER")

doc = (
    head
    + rewrite(combined[header_start:main_start])
    + '<main id="main">'
    + "\n".join(rewrite(s) for s in sections)
    + "</main>\n"
    + rewrite(combined[footer_start:])
)

# router styles for the single-file version
router_css = """
/* ---------- single-file router (portable build only) ---------- */
.doc-page[hidden]{ display:none !important; }
.doc-page{ animation:fadeUp .5s var(--ease-out) both; }
@media (prefers-reduced-motion: reduce){ .doc-page{ animation:none; } }
"""
# only rewrite page links to hashes, leave the router JS separate & tiny
router_js = """
/* ---------- portable single-file router ---------- */
(function(){
  var pages = [].slice.call(document.querySelectorAll('.doc-page'));
  function show(id, frag){
    var target = pages.filter(function(p){ return p.id === id; })[0];
    if(!target){ id = 'home'; target = pages[0]; }
    pages.forEach(function(p){ p.hidden = (p !== target); });
    document.querySelectorAll('[data-nav]').forEach(function(a){
      var on = a.getAttribute('data-nav') === id;
      if(a.classList.contains('navlink')) {
        if(on) a.setAttribute('aria-current','page'); else a.removeAttribute('aria-current');
      }
    });
    if(frag){
      var el = target.querySelector('#'+frag);
      if(el){ el.scrollIntoView({block:'start'}); return; }
    }
    window.scrollTo({top:0});
  }
  function fromHash(){
    var h = location.hash.replace('#','') || 'home';
    var parts = h.split(':');
    show(parts[0] || 'home', parts[1]);
  }
  document.addEventListener('click', function(e){
    var a = e.target.closest('[data-nav]');
    if(!a) return;
    e.preventDefault();
    var id = a.getAttribute('data-nav');
    var frag = a.getAttribute('data-frag');
    history.pushState(null,'','#'+id);
    show(id, frag);
    // close drawer / studio
    var t = document.getElementById('drawerToggle'); if(t){ t.checked=false; document.body.style.overflow=''; }
    document.querySelectorAll('[data-studio]').forEach(function(s){ s.dataset.open='false'; });
  });
  window.addEventListener('popstate', fromHash);
  fromHash();
})();
"""

doc = doc.replace("</style>", router_css + "</style>") if "</style>" in doc else doc
# inject router before main.js so page state is ready
marker = "<script defer>\n/* ==== BFWD"
if marker in doc:
    doc = doc.replace(marker, "<script>\n" + router_js + "\n</script>\n" + marker, 1)
else:
    # fallback: append before </body>
    doc = doc.replace("</body>", "<script>\n" + router_js + "\n</script>\n</body>", 1)
# rewrite fragment-style links (#section) inside the portable build to work per page
# keep same-page anchors working: the router scrolls within the active page
doc = re.sub(r'href="#(?!home|about|departments|resources|news|downloads|contact|team)([a-zA-Z][\w-]*)"',
             lambda m: f'href="#home:{m.group(1)}" data-nav="home" data-frag="{m.group(1)}"',
             doc.replace('href="#home" data-nav="home"', 'href="#home" data-nav="home"'))

doc = inline_assets(doc)
OUT.write_text(doc, encoding="utf-8")
print(f"wrote {OUT.name} — {OUT.stat().st_size/1024/1024:.2f} MB")
