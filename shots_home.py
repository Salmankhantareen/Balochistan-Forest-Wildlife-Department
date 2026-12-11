from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    pg=b.new_page(viewport={"width":1440,"height":900})
    pg.goto("http://127.0.0.1:8090/index.html", wait_until="load"); pg.wait_for_timeout(3000)
    h=pg.evaluate("()=>document.documentElement.scrollHeight")
    print("height",h)
    y=800; i=0
    while y < h and i < 12:
        pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(900)
        pg.screenshot(path=f"shots2/home-{i:02d}.png")
        y += 820; i += 1
    print("shots", i)
    b.close()
