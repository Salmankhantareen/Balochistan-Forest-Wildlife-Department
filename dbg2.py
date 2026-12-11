from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    pg=b.new_page(viewport={"width":1600,"height":950})
    pg.goto("http://127.0.0.1:8090/index.html", wait_until="load"); pg.wait_for_timeout(4500)
    print(pg.evaluate("""()=>{
      const n=document.querySelector('.hero2__notice');
      const cs=getComputedStyle(n); const r=n.getBoundingClientRect();
      const svg=document.querySelector('.hero2__notice .foot svg');
      const sr=svg.getBoundingClientRect(); const scs=getComputedStyle(svg);
      return {
        notice:{w:r.width,h:r.height,x:r.x,y:r.y,radius:cs.borderRadius,bg:cs.backgroundColor,display:cs.display,pad:cs.padding},
        svg:{w:sr.width,h:sr.height,x:sr.x,y:sr.y,display:scs.display,overflow:scs.overflow}
      };
    }"""))
    b.close()
