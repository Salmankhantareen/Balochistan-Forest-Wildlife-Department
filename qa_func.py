from playwright.sync_api import sync_playwright
B="http://127.0.0.1:8090/"
ok=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1440,"height":950})
    errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))

    # 1) downloads filter
    pg.goto(B+"downloads.html", wait_until="load"); pg.wait_for_timeout(1800)
    pg.click('button[data-filter="form"]'); pg.wait_for_timeout(400)
    vis=pg.evaluate("()=>[...document.querySelectorAll('.doc')].filter(d=>!d.classList.contains('is-filtered-out')).length")
    ok.append(("downloads filter=form shows", vis, "expect 3"))
    pg.screenshot(path="shots2/func-downloads-filter.png")

    # 2) forum post
    pg.goto(B+"forum.html", wait_until="load"); pg.wait_for_timeout(1800)
    pg.fill('#f-name','Test Visitor'); pg.fill('#f-msg','Is the juniper nursery open to student visits in March?')
    pg.click('form[data-forum] button[type=submit]'); pg.wait_for_timeout(700)
    ok.append(("forum new thread", pg.evaluate("()=>document.querySelectorAll('.thread').length"), "expect 6"))
    pg.screenshot(path="shots2/func-forum-post.png")

    # 3) feedback rating + submit
    pg.goto(B+"feedback.html", wait_until="load"); pg.wait_for_timeout(1800)
    pg.click('[data-rate] button:nth-child(4)')
    ok.append(("rating label", pg.inner_text('[data-rate-label]'), "expect Very good · 4/5"))
    pg.fill('#fb-msg','The downloads page is excellent.'); pg.click('form[data-form] button[type=submit]'); pg.wait_for_timeout(700)
    ok.append(("receipt shown", pg.evaluate("()=>getComputedStyle(document.querySelector('[data-receipt]')).opacity"), "expect 1"))
    pg.screenshot(path="shots2/func-feedback.png")

    # 4) jobs filter
    pg.goto(B+"jobs.html", wait_until="load"); pg.wait_for_timeout(1600)
    pg.click('button[data-filter="wildlife"]'); pg.wait_for_timeout(300)
    ok.append(("jobs wildlife rows", pg.evaluate("()=>[...document.querySelectorAll('tbody tr')].filter(r=>!r.classList.contains('is-filtered-out')).length"), "expect 3"))

    # 5) departments protected-area filter
    pg.goto(B+"departments.html", wait_until="load"); pg.wait_for_timeout(1600)
    pg.click('button[data-filter="park"]'); pg.wait_for_timeout(300)
    ok.append(("dept park rows", pg.evaluate("()=>[...document.querySelectorAll('tbody tr')].filter(r=>!r.classList.contains('is-filtered-out')).length"), "expect 3"))

    # 6) theme switching persists across pages
    pg.goto(B+"index.html", wait_until="load"); pg.wait_for_timeout(2000)
    pg.evaluate("()=>document.querySelector('[data-set-mode=\"dark\"]').click()"); pg.wait_for_timeout(500)
    pg.goto(B+"about.html", wait_until="load"); pg.wait_for_timeout(1500)
    ok.append(("dark persists", pg.evaluate("()=>document.documentElement.dataset.theme"), "expect dark"))
    pg.screenshot(path="shots2/func-dark-about.png")

    # 7) search dialog + keyboard
    pg.goto(B+"downloads.html", wait_until="load"); pg.wait_for_timeout(1800)
    pg.evaluate("()=>document.querySelector('[data-open-search]').click()"); pg.wait_for_timeout(500)
    pg.keyboard.type("rangeland"); pg.wait_for_timeout(600)
    ok.append(("search results", pg.evaluate("()=>document.querySelectorAll('#search2 a[href]').length"), "expect >0"))
    pg.screenshot(path="shots2/func-search.png")

    # 8) PDF fetch
    r=pg.request.get(B+"downloads/wildlife-act-2014.pdf")
    ok.append(("pdf status/bytes", (r.status, len(r.body())), "expect 200"))
    ok.append(("pageerrors", errs, "expect []"))
    b.close()
for t in ok: print(f"{t[0]:26s} {t[1]}   ({t[2]})")
