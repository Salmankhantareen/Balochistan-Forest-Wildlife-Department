from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1600,"height":950})
    pg.goto("http://127.0.0.1:8090/index.html", wait_until="load"); pg.wait_for_timeout(4200)
    print(pg.evaluate("""()=>{
      const out=[];
      document.querySelectorAll('.hero2__aside .foot svg, .hero2__aside a svg').forEach((s,i)=>{
        const r=s.getBoundingClientRect(); const cs=getComputedStyle(s);
        out.push(i+' '+s.closest('a').className+' ['+Math.round(r.x)+','+Math.round(r.y)+' '+Math.round(r.width)+'x'+Math.round(r.height)+'] w:'+cs.width);
      });
      const foot=document.querySelector('.hero2__notice .foot');
      out.push('foot display='+getComputedStyle(foot).display+' w='+foot.getBoundingClientRect().width);
      return out.join('\\n');
    }"""))
    b.close()
