from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    pg=b.new_page(viewport={"width":1600,"height":950})
    errs=[]
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: errs.append("console:"+m.text) if m.type=="error" else None)
    pg.goto("http://127.0.0.1:8090/index.html", wait_until="load")
    pg.wait_for_timeout(500)
    pg.screenshot(path="shots2/a_preloader.png")
    pg.wait_for_timeout(3200)
    pg.screenshot(path="shots2/b_hero.png")
    print("preloader gone:", pg.evaluate("!document.getElementById('preloader')"))
    print("video playing:", pg.evaluate("""()=>{const v=document.querySelector('.hero2__slide.is-active video'); return v? {paused:v.paused, t:v.currentTime.toFixed(2), w:v.videoWidth, h:v.videoHeight}:null}"""))
    print("errors:", errs[:5])
    b.close()
