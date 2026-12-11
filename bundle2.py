#!/usr/bin/env python3
"""
Bundle dist2/ into a single portable HTML file (BFWD-Website-v2.html).

  • all CSS + JS inlined
  • every image inlined as a base64 data URI, posters wired into <video poster>
  • hero video sources swapped to their poster frame: the file degrades to a
    Ken-Burns slideshow of the same five frames, so the hero still animates
    when opened from the filesystem with no network/server
  • all internal page links become hash routes (#about, #dept-wildlife …)
  • PDF downloads become blob links generated from embedded bytes
  • one tiny router swaps the .doc-page blocks
"""
import pathlib, re, base64, json, mimetypes

ROOT = pathlib.Path(__file__).parent
DIST = ROOT / "dist2"
OUT = ROOT / "BFWD-Website-v2.html"

css = (DIST / "assets/styles.css").read_text(encoding="utf-8")
js = (DIST / "assets/app.js").read_text(encoding="utf-8")


def data_uri(p: pathlib.Path) -> str:
    mime = mimetypes.guess_type(p.name)[0] or "application/octet-stream"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()


imgs = {p.name: data_uri(p) for p in (DIST / "img").iterdir() if p.is_file()}
pdfs = {p.name: data_uri(p) for p in (DIST / "downloads").iterdir() if p.is_file()}

PAGES = sorted(p.name for p in DIST.glob("*.html"))
PIDS = {name: (("home" if name == "index.html" else name[:-5])) for name in PAGES}


def inline_assets(html: str) -> str:
    html = html.replace('<link rel="stylesheet" href="assets/styles.css">',
                        "<style>\n" + css + "\n</style>")
    html = html.replace('<script src="assets/app.js" defer></script>',
                        "<script defer>\n" + js + "\n</script>")
    html = html.replace('href="img/logo.png"', f'href="{imgs["logo.png"]}"')
    # images are declared once in the IMGS map and attached at runtime (no duplication)
    html = re.sub(r'src="img/([^"]+)"', lambda m: f'data-imgsrc="{m.group(1)}"', html)
    html = re.sub(r'poster="img/([^"]+)"', lambda m: f'data-poster="{m.group(1)}"', html)
    # hero stills and journey photos also resolve from the image map at runtime
    html = re.sub(r'(class="hero2__still"[^>]*?)src="img/([^"]+)"', lambda m: f'{m.group(1)}data-imgsrc="{m.group(2)}"', html)
    html = re.sub(r'(class="journey__photo[^"]*"[^>]*?)src="img/([^"]+)"', lambda m: f'{m.group(1)}data-imgsrc="{m.group(2)}"', html)
    # head preload hints must become real URIs (they are outside the runtime attach step)
    html = re.sub(r'(<link rel="(?:preload|prefetch)" as="image" href=")img/([^"]+)(")',
                  lambda m: f'{m.group(1)}{imgs[m.group(2)]}{m.group(3)}', html)
    # hero <video>: drop the (unavailable) file source, keep the poster frame
    html = re.sub(r'<source src="media/[^"]+"[^>]*>', "", html)
    return html


def body_of(html: str) -> str:
    m = re.search(r'<main id="main">(.*?)</main>', html, re.S)
    return m.group(1) if m else html


def rewrite_links(html: str) -> str:
    def repl(m):
        href = m.group(1)
        base, _, frag = href.partition("#")
        pid = PIDS.get(base)
        if pid is None:
            return m.group(0)
        extra = f' data-frag="{frag}"' if frag else ""
        return f'href="#{pid}" data-nav="{pid}"{extra}'
    html = re.sub(r'href="([a-zA-Z0-9\-]+\.html(?:#[^"]*)?)"', repl, html)
    # page-relative anchors such as href="#main" or "#juniper" -> keep, router handles fragments
    return html


home = (DIST / "index.html").read_text(encoding="utf-8")

# ---- assemble ------------------------------------------------------------
i_pre = home.index('<div id="preloader"')
i_main = home.index('<main id="main">')
i_foot = home.index('<footer class="footer">')

head = home[:i_pre]
preloader = home[i_pre:i_main]
header_html = home[i_main - home[i_pre:i_main].rfind("<!-- ============================ FLOATING NAVBAR"):i_main]
header_html = home[i_pre:i_main]
# header = everything between the preloader and <main>, minus the preloader itself
header_html = home[i_pre:i_main].replace(preloader, "", 1)
footer_html = home[i_foot:]

sections = []
for name in PAGES:
    pid = PIDS[name]
    src = (DIST / name).read_text(encoding="utf-8")
    body = body_of(src)
    hidden = "" if name == "index.html" else " hidden"
    sections.append(
        f'<div class="doc-page" id="pg-{pid}" data-page="{pid}"{hidden}>{body}</div>')

doc = (
    head
    + preloader
    + rewrite_links(header_html)
    + '<main id="main">\n' + "\n".join(rewrite_links(s) for s in sections) + "\n</main>\n"
    + rewrite_links(footer_html)
)

# figure out where the footer starts so the router sits before </body>
doc = inline_assets(doc)

# PDF links -> blob download
pdf_map = {n: uri for n, uri in pdfs.items()}
router_css = """
/* ---------- portable single-file router ---------- */
.doc-page[hidden]{ display:none !important; }
.doc-page{ animation:fadeUp .5s var(--ease-out) both; }
@media (prefers-reduced-motion: reduce){ .doc-page{ animation:none; } }
"""

router_js = """
/* ---------- portable single-file router + PDF blobs ---------- */
(function(){
  var PDFS = __PDFS__;
  function toBlob(uri){
    var b64 = uri.split(',')[1], bin = atob(b64), len = bin.length, arr = new Uint8Array(len);
    for(var i=0;i<len;i++) arr[i] = bin.charCodeAt(i);
    return new Blob([arr], {type:'application/pdf'});
  }
  var pages = [].slice.call(document.querySelectorAll('.doc-page'));
  var built = {};
  document.addEventListener('click', function(e){
    var a = e.target.closest('a[href^="downloads/"]');
    if(!a) return;
    var name = a.getAttribute('href').replace('downloads/','');
    if(!PDFS[name]) return;
    e.preventDefault();
    if(!built[name]) built[name] = URL.createObjectURL(toBlob(PDFS[name]));
    var tmp = document.createElement('a');
    tmp.href = built[name]; tmp.download = name;
    document.body.appendChild(tmp); tmp.click(); tmp.remove();
  });
  function show(id, frag){
    var target = document.getElementById('pg-'+id);
    if(!target){ id='home'; target = document.getElementById('pg-home'); }
    pages.forEach(function(p){ p.hidden = (p !== target); });
    document.querySelectorAll('[data-nav]').forEach(function(a){
      var on = a.getAttribute('data-nav') === id;
      if(a.classList.contains('navlink')){ if(on) a.setAttribute('aria-current','page'); else a.removeAttribute('aria-current'); }
    });
    var t = document.getElementById('drawerToggle');
    if(t){ t.checked = false; document.body.style.overflow=''; }
    document.querySelectorAll('[data-studio]').forEach(function(s){ s.dataset.open='false'; });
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
    history.pushState(null,'','#'+id);
    show(id, a.getAttribute('data-frag'));
  });
  window.addEventListener('popstate', fromHash);
  fromHash();
})();
"""
router_js = router_js.replace("__PDFS__", json.dumps(pdf_map))

img_js = """
/* ---------- deferred image data URIs (one copy each) ---------- */
(function(){
  var IMGS = __IMGS__;
  function attach(root){
    (root || document).querySelectorAll('[data-imgsrc]').forEach(function(el){
      var n = el.getAttribute('data-imgsrc');
      if(IMGS[n] && el.getAttribute('src') !== IMGS[n]) el.setAttribute('src', IMGS[n]);
    });
    (root || document).querySelectorAll('[data-poster]').forEach(function(el){
      var n = el.getAttribute('data-poster');
      if(IMGS[n] && el.getAttribute('poster') !== IMGS[n]) el.setAttribute('poster', IMGS[n]);
    });
  }
  window.__attachImgs = attach;
  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function(){ attach(); });
  else attach();
})();
"""
img_js = img_js.replace("__IMGS__", json.dumps(imgs))

marker = "<script defer>\n/* =========="
if marker in doc:
    doc = doc.replace(marker, "<script>" + router_js + "</script>\n" + marker, 1)
else:
    raise SystemExit("app-script marker not found — router would not be injected")
doc = doc.replace("</style>", router_css + "</style>", 1)
# image map + attach script go right before the app script so images paint first
if marker not in doc:
    raise SystemExit("app-script marker not found — image map would not be injected")
doc = doc.replace(marker, "<script>" + img_js + "</script>\n" + marker, 1)

OUT.write_text(doc, encoding="utf-8")
print(f"wrote {OUT.name} — {OUT.stat().st_size/1024/1024:.2f} MB, {len(PAGES)} pages, {len(pdfs)} pdfs")
