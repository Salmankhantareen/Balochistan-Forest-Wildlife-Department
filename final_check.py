from playwright.sync_api import sync_playwright
pages=["index.html","about.html","departments.html","resources.html","news.html","downloads.html","contact.html","team.html"]
issues=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for w in (1440,1024,768,390):
        ctx=b.new_context(viewport={"width":w,"height":900}); pg=ctx.new_page()
        errs=[]
        pg.on("pageerror", lambda e: errs.append(str(e)))
        for name in pages:
            pg.goto(f"http://127.0.0.1:8080/{name}", wait_until="load"); pg.wait_for_timeout(300)
            o=pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth")
            if o>0 or errs: issues.append((w,name,o,errs[:2]))
        ctx.close()
    # portable file
    ctx=b.new_context(viewport={"width":1280,"height":900}); pg=ctx.new_page()
    errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto("file:///home/user/BFWD-Website.html", wait_until="load"); pg.wait_for_timeout(900)
    for pid in ["about","departments","news","downloads","contact","team","home"]:
        pg.evaluate(f"()=>document.querySelector('[data-nav=\"{pid}\"]').click()"); pg.wait_for_timeout(300)
    ok=pg.evaluate("()=>[...document.querySelectorAll('.doc-page')].filter(p=>!p.hidden).map(p=>p.id).join(',')")
    print("portable final page:", ok, "errors:", errs[:3])
    b.close()
print("ISSUES:", issues if issues else "none — all 32 page/viewport combos clean")
