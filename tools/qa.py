#!/usr/bin/env python3
"""v2 QA: 360/390/430/768/1024/1440/1920 overflow, interactions, tile-blocked fallback."""
import os, sys, json, re
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(R, "docs")
BASE = sys.argv[1] if len(sys.argv)>1 else "file://"+D
PAGES = [f[:-5] for f in sorted(os.listdir(D)) if f.endswith(".html")]
WS = [360, 390, 430, 768, 1024, 1440, 1920]
JS = """()=>{const vw=document.documentElement.clientWidth;const o=[];
document.querySelectorAll('body *').forEach(e=>{if(e.closest('.tw,.scrollx,svg,.toc,.toc-resizer,.toc-scroll,.nav,nav,pre,.mapwrap,.gm-view,.lmap,.leaflet-container,.era,.profile,.mind,.hscroll,.clouds,.cmap,.film-art,.subnav,.dock,.vpop,.kch-row,.covf-row,.typo'))return;const r=e.getBoundingClientRect();
if(r.width&&(r.right>vw+2||r.left<-2)){const cs=getComputedStyle(e);if(cs.position!=='fixed'&&cs.visibility!=='hidden'&&cs.display!=='none')o.push(e.tagName+'.'+(e.className||'').toString().slice(0,40)+' '+Math.round(r.left)+'-'+Math.round(r.right))}});
const ids=new Set([...document.querySelectorAll('[id]')].map(e=>e.id));
const miss=[...document.querySelectorAll('a[href^="#"]')].map(a=>a.getAttribute('href').slice(1)).filter(h=>h&&!ids.has(h));
return {sw:document.documentElement.scrollWidth,vw,over:o.slice(0,8),miss:[...new Set(miss)]}}"""
out={}; bad=0
def url(pg):
    return f"{BASE}/{pg}.html" if not BASE.startswith("file://") else f"{BASE}/{pg}.html"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox","--disable-dev-shm-usage"])
    for pg_ in PAGES:
        for w in WS:
            page=b.new_page(viewport={"width":w,"height":800}); errs=[]
            page.on("pageerror", lambda e: errs.append(str(e)))
            page.goto(url(pg_), wait_until="domcontentloaded", timeout=30000)
            page.wait_for_timeout(200)
            page.evaluate("window.hydrateAll&&window.hydrateAll()")
            page.wait_for_timeout(50)
            page.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('in'))")
            # interactions (repeat twice)
            for _ in range(2):
                page.evaluate("""() => {
                  const tb=document.getElementById('tocBtn'); if(tb){tb.click(); tb.click();}
                  const ta=document.getElementById('tocAll'); if(ta){ta.click(); ta.click();}
                  const lg=document.getElementById('legBtn'); if(lg){lg.click(); lg.click();}
                  const th=document.getElementById('thBtn'); if(th){th.click(); th.click();}
                  document.querySelectorAll('details.more').forEach(d=>{d.open=true;d.open=false;d.open=true});
                  document.querySelectorAll('.toc .l1 > .grp .tg, .toc .l2 > .grp .tg').forEach((b,i)=>{if(i<8)b.click()});
                  const rz=document.getElementById('tocResize');
                  if(rz){
                    const w=getComputedStyle(document.documentElement).getPropertyValue('--tocw');
                    document.documentElement.style.setProperty('--tocw','220px');
                    document.documentElement.style.setProperty('--tocw','640px');
                    document.documentElement.style.setProperty('--tocw', w.trim()||'320px');
                  }
                  const fl=document.querySelector('.film [data-a=n], .story [data-a=n]'); if(fl){fl.click();fl.click();}
                  const q=document.querySelector('.quiz .qq button.o'); if(q)q.click();
                  const f=document.querySelector('.flip'); if(f){f.click();f.click();}
                  const rec=document.querySelector('[data-recite]'); if(rec){rec.click();rec.click();}
                }""")
            page.wait_for_timeout(150)
            chip_err=[]
            page.evaluate("document.querySelectorAll('.blk,.reveal').forEach(e=>{e.style.contentVisibility='visible';e.classList.add('in')})")
            vis=page.evaluate("""() => {
              return [...document.querySelectorAll('main .vr[data-r]')].map((e,i) => {
                const r=e.getBoundingClientRect();
                if (r.width<2 || r.height<2) return -1;
                if (e.closest('.flip .fb, .flip:not(.on) .fb, .story .st:not(.on), .mview:not(.on)')) return -1;
                const cs=getComputedStyle(e);
                if (cs.visibility==='hidden' || cs.display==='none' || Number(cs.opacity)===0) return -1;
                const x=r.left+r.width/2, y=r.top+r.height/2;
                if (y<60 || y>innerHeight-8 || x<0 || x>innerWidth) return -1;
                const top=document.elementFromPoint(x,y);
                if (!top || !(top===e || e.contains(top) || (top.closest && top.closest('.vr[data-r]')===e))) return -1;
                return i;
              }).filter(i=>i>=0);
            }""")
            ch=page.locator("main .vr[data-r]")
            cn_all=ch.count()
            picks=[]
            if vis:
                picks=[vis[0]]
                if len(vis)>2: picks.append(vis[len(vis)//2])
                if vis[-1] not in picks: picks.append(vis[-1])
            try:
                for n,i in enumerate(picks):
                    page.evaluate("(i)=>{const e=document.querySelectorAll('main .vr[data-r]')[i]; e.scrollIntoView({block:'center',inline:'nearest'});}", i)
                    page.wait_for_timeout(50)
                    ch.nth(i).click(timeout=2500, force=True)
                    try:
                        page.wait_for_selector(".vpop.in", timeout=2000)
                    except Exception:
                        page.wait_for_timeout(80)
                        ch.nth(i).click(timeout=2500, force=True)
                        page.wait_for_selector(".vpop.in", timeout=2500)
                    if n==0:
                        body=page.locator(".vpop .vpbd").inner_text()
                        if not body.strip() or "无法载入" in body: chip_err.append("empty/missing popover: "+body[:80])
                    page.keyboard.press("Escape")
                    page.wait_for_timeout(100)
                if page.locator(".vpop.in").count():
                    chip_err.append("Esc did not close")
            except Exception as e:
                chip_err.append(str(e)[:200])
            cn=cn_all
            # dock themes
            try:
                for th in page.locator(".dock-th").all()[:4]:
                    th.click(); page.wait_for_timeout(40)
            except Exception as e:
                chip_err.append("dock "+str(e)[:120])
            page.evaluate("()=>{document.documentElement.scrollLeft=0;document.body.scrollLeft=0;window.scrollTo(Math.max(0,window.scrollX), window.scrollY)}")
            page.wait_for_timeout(40)
            r=page.evaluate(JS); r["errs"]=errs; r["chips"]=cn; r["chip_err"]=chip_err
            fail = r["sw"]>r["vw"]+2 or r["over"] or errs or r["miss"] or chip_err
            bad += bool(fail); out[f"{pg_}@{w}"]=r
            print(("❌" if fail else "✅"), pg_, w, "" if not fail else r)
            page.close()
    # interaction + tile block on history-geo (has multiple maps)
    page=b.new_page(viewport={"width":1440,"height":900})
    page.route(re.compile(r"tile\.openstreetmap|basemaps\.cartocdn|arcgisonline|opentopomap|tile-cyclosm|openstreetmap\.fr|openstreetmap\.de"), lambda route: route.abort())
    page.goto(url("history-geo"), wait_until="domcontentloaded")
    page.evaluate("window.hydrateAll&&window.hydrateAll()")
    page.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('in'))")
    # open first live map tab
    page.wait_for_timeout(400)
    tabs=page.locator('.mapbox .mtabs [data-v="l"]')
    info={"maps": tabs.count(), "tiles": None, "offline_ok": False, "switcher": False, "err": []}
    page.on("pageerror", lambda e: info["err"].append(str(e)))
    if tabs.count():
        page.locator('.mapbox').first.scroll_into_view_if_needed()
        page.wait_for_timeout(400)
        tabs.first.click()
        page.wait_for_timeout(200)
        arm=page.locator('.mapbox [data-arm]').first
        if arm.count(): arm.click()
        try:
            page.wait_for_selector('.mapbox .mctl select', timeout=10000)
        except Exception as e:
            info['wait_err']=str(e)
        page.wait_for_timeout(2500)
        box=page.locator('.mapbox').first
        info["tiles"]=box.get_attribute("data-tiles")
        # layer switcher select should exist
        sel=page.locator('.mapbox .mctl select').first
        info["switcher"]=sel.count()>0
        if sel.count():
            # switch to none then auto
            sel.select_option("none"); page.wait_for_timeout(400)
            info["tiles_none"]=box.get_attribute("data-tiles")
            sel.select_option("auto"); page.wait_for_timeout(2000)
            info["tiles_auto"]=box.get_attribute("data-tiles")
        st=page.locator('.mapbox .mst').first
        info["status"]=st.inner_text() if st.count() else ""
        # concept tab still works
        page.locator('.mapbox .mtabs [data-v="c"]').first.click()
        info["concept"]=page.locator('.mapbox .mv-c.on').count()>0
        info["offline_ok"]= (info.get("tiles") or "").startswith("off") or (info.get("tiles_auto") or "").startswith("off") or "离线" in (info.get("status") or "")
    print("TILE-BLOCK", info)
    out["_tile_block"]=info
    if not info["offline_ok"] or info["err"]:
        bad += 1
    page.screenshot(path=os.path.join(R,"_shots","map_tiles_blocked_1440.png"), full_page=False)
    page.close()
    b.close()
json.dump(out, open(os.path.join(R,"build","data","qa_report.json"),"w"), ensure_ascii=False, indent=1)
print("FAILS", bad)
sys.exit(1 if bad else 0)
