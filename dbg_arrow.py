from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    pg=b.new_page(viewport={"width":1600,"height":950})
    pg.goto("http://127.0.0.1:8090/index.html", wait_until="load"); pg.wait_for_timeout(4500)
    print(pg.evaluate("""()=>{
      const el = document.elementFromPoint(1300, 550);
      const path=[]; let n=el;
      while(n && n!==document.body){ path.push(n.tagName+(n.className?'.'+String(n.className).slice(0,40):'')); n=n.parentElement; }
      return path.join(' > ');
    }"""))
    b.close()
