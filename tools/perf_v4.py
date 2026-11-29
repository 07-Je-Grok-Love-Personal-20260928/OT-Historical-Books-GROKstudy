#!/usr/bin/env python3
"""Fair scroll FPS: 4s auto scroll, scroll-behavior:auto. Optional CPU 4x throttle. Compare two bases."""
import json, sys, os, time
from playwright.sync_api import sync_playwright

PAGES = ["index", "bible", "history", "history-geo", "history-world", "history-culture", "joshua", "kings"]
VIEWPORTS = [(1440, 900), (390, 844)]

SCROLL_JS = """() => new Promise(resolve => {
  document.documentElement.style.scrollBehavior = 'auto';
  const h = document.documentElement;
  const max = Math.max(0, h.scrollHeight - h.clientHeight);
  const dur = 4000;
  const t0 = performance.now();
  let frames = 0, last = t0, long = 0, worst = 0;
  function tick(now){
    frames++;
    const dt = now - last; last = now;
    if (dt > 32) long++;
    if (dt > worst) worst = dt;
    const p = Math.min(1, (now - t0) / dur);
    h.scrollTop = max * p;
    if (p < 1) requestAnimationFrame(tick);
    else resolve({frames, fps: frames / ((now-t0)/1000), long, worst: Math.round(worst), h: h.scrollHeight, max});
  }
  requestAnimationFrame(tick);
})"""

def run(base, throttle, label):
    out = {}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome",
                              args=["--no-sandbox", "--disable-dev-shm-usage"])
        for w, h in VIEWPORTS:
            for slug in PAGES:
                ctx = b.new_context(viewport={"width": w, "height": h})
                page = ctx.new_page()
                if throttle and throttle > 1:
                    cdp = ctx.new_cdp_session(page)
                    cdp.send("Emulation.setCPUThrottlingRate", {"rate": throttle})
                url = f"{base}/{slug}.html"
                try:
                    page.goto(url, wait_until="domcontentloaded", timeout=30000)
                    page.wait_for_timeout(300)
                    page.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('in'))")
                    r = page.evaluate(SCROLL_JS)
                    r["ok"] = True
                except Exception as e:
                    r = {"ok": False, "err": str(e)[:200]}
                key = f"{label}@{w}@{slug}@x{throttle}"
                out[key] = r
                fps = r.get("fps")
                print(f"{key}  fps={fps:.1f} long={r.get('long')} h={r.get('h')}" if r.get("ok") else f"{key} FAIL {r}")
                ctx.close()
        b.close()
    return out

if __name__ == "__main__":
    v4 = sys.argv[1] if len(sys.argv)>1 else "http://127.0.0.1:8770"
    v3 = sys.argv[2] if len(sys.argv)>2 else "http://127.0.0.1:8771"
    allr = {}
    print("=== v3 no throttle ===")
    allr.update(run(v3, 1, "v3"))
    print("=== v4 no throttle ===")
    allr.update(run(v4, 1, "v4"))
    print("=== v3 4x ===")
    allr.update(run(v3, 4, "v3"))
    print("=== v4 4x ===")
    allr.update(run(v4, 4, "v4"))
    path = "/tmp/perf-v3v4.json"
    json.dump(allr, open(path,"w"), ensure_ascii=False, indent=1)
    print("wrote", path)
