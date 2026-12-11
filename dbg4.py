from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    pg=b.new_page(viewport={"width":1440,"height":900})
    pg.goto("http://127.0.0.1:8090/index.html", wait_until="load"); pg.wait_for_timeout(2600)
    pg.evaluate("window.scrollTo(0,1600)"); pg.wait_for_timeout(800)
    print(pg.evaluate("""()=>{
      const s=document.querySelector('#departments .slider');
      const t=s.querySelector('.slider__track');
      const sl=[...s.querySelectorAll('.slider__slide')];
      const r=s.getBoundingClientRect();
      return {slider:[r.x,r.width], track:getComputedStyle(t).gridTemplateColumns||getComputedStyle(t).display,
              transform:getComputedStyle(t).transform, slides:sl.map(x=>Math.round(x.getBoundingClientRect().width))};
    }"""))
    b.close()
