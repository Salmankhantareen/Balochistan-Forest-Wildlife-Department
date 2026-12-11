import pathlib, json, sys
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8090/"
PAGES = sorted(p.name for p in pathlib.Path("/home/user/dist2").glob("*.html"))
SHOTS = pathlib.Path("/home/user/shots2"); SHOTS.mkdir(exist_ok=True)

only = sys.argv[1:] or None
W = int(__import__("os").environ.get("W", "1440"))

report = {}
with sync_playwright() as p:
    b = p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    for name in PAGES:
        if only and name not in only:
            continue
        pg = b.new_page(viewport={"width": W, "height": 950}, device_scale_factor=1)
        errs, bad = [], []
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append("PAGEERROR " + str(e)))
        pg.on("response", lambda r: bad.append(f"{r.status} {r.url}") if r.status >= 400 else None)
        pg.goto(BASE + name, wait_until="load")
        pg.wait_for_timeout(2200)
        # scroll through to trigger reveals, capture overflow + broken images
        info = pg.evaluate("""() => {
          const de = document.documentElement;
          const broken = [...document.images].filter(i => i.complete && i.naturalWidth === 0).map(i => i.getAttribute('src'));
          return {overflow: de.scrollWidth - de.clientWidth, h: de.scrollHeight, broken,
                  pre: !!document.getElementById('preloader'),
                  nav: !!document.querySelector('.toprail'), foot: !!document.querySelector('.foot2, footer')};
        }""")
        for y in (900, 1900, 2900, 3900):
            pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(240)
        pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(300)
        stem = name.replace(".html", "")
        pg.screenshot(path=str(SHOTS / f"{W}-{stem}-a.png"))
        pg.evaluate("window.scrollTo(0, 1000)"); pg.wait_for_timeout(500)
        pg.screenshot(path=str(SHOTS / f"{W}-{stem}-b.png"))
        report[name] = dict(errs=errs[:4], bad=bad[:4], **info)
        pg.close()
    b.close()

for k, v in report.items():
    flags = []
    if v["errs"]: flags.append(f"ERR {v['errs']}")
    if v["bad"]: flags.append(f"404 {v['bad']}")
    if v["broken"]: flags.append(f"BROKEN {v['broken']}")
    if v["overflow"] > 1: flags.append(f"OVERFLOW {v['overflow']}px")
    print(f"{k:32s} h={v['h']:<6} {'OK' if not flags else ' | '.join(flags)}")
print(json.dumps({"pages": len(report)}))
