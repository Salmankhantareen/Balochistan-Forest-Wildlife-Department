import pathlib
from playwright.sync_api import sync_playwright
FILE = "file:///home/user/BFWD-Website-v2.html"
IDS = [p.stem if p.stem!="index" else "home" for p in pathlib.Path("dist2").glob("*.html")]
errs_all=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1440,"height":950})
    errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
    pg.goto(FILE+"#home",wait_until="load"); pg.wait_for_timeout(2500)
    print("preloader gone:", pg.evaluate("()=>!document.getElementById('preloader')"))
    print("imgs attached:", pg.evaluate("()=>[...document.images].filter(i=>i.src.startsWith('data:')).length"), "/", pg.evaluate("()=>document.images.length"))
    print("hero poster:", pg.evaluate("()=>{const v=document.querySelector('.hero2__slide video'); return v&&v.getAttribute('poster')?'yes':'no'}"))
    # navigate every page via router
    bad=[]
    for pid in IDS:
        pg.evaluate(f"()=>{{location.hash='#{pid}';}}"); pg.wait_for_timeout(1100)
        info=pg.evaluate("""(pid)=>{
          const t=document.getElementById('pg-'+pid);
          const vis=[...document.querySelectorAll('.doc-page')].filter(p=>!p.hidden).map(p=>p.dataset.page);
          const broken=[...t.querySelectorAll('img')].filter(i=>i.complete&&i.naturalWidth===0).map(i=>i.getAttribute('data-imgsrc'));
          return {visible:vis, h:t.scrollHeight, broken, overflow: document.documentElement.scrollWidth-document.documentElement.clientWidth};
        }""", pid)
        if info["visible"]!=[pid] or info["broken"] or info["overflow"]>1:
            bad.append((pid,info))
    print("pages checked:", len(IDS), "| problems:", bad if bad else "none")
    # a deep page screenshot
    pg.evaluate("()=>{location.hash='#downloads'}"); pg.wait_for_timeout(1200)
    pg.screenshot(path="shots2/bundle-downloads.png")
    # pdf blob download test
    pg.evaluate("()=>{location.hash='#downloads'}"); pg.wait_for_timeout(900)
    with pg.expect_download() as dl:
        pg.click('a[href="downloads/wildlife-act-2014.pdf"]')
    d=dl.value; print("pdf download:", d.suggested_filename, pathlib.Path(d.path()).stat().st_size, "bytes")
    print("js errors:", errs[:5] if errs else "none")
    b.close()
