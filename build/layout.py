# -*- coding: utf-8 -*-
import re, html as H
from lib import VER
PAGES = [("index", "🏠 首页"), ("bible", "📖 整本圣经"),
         ("history", "🗺️ 史地总览"), ("history-geo", "⛰️ 地理"), ("history-world", "🌍 帝国列国"), ("history-culture", "🎭 文化考古"),
         ("joshua", "⚔️ 约书亚记"), ("judges", "🌾 士师·路得"),
         ("samuel", "👑 撒母耳记"), ("kings", "🏛️ 列王纪"), ("chronicles", "📜 历代志"), ("return", "🧱 拉·尼·斯"),
         ("confessions", "📚 信条对照"), ("creeds", "✨ 三大信经"), ("compare", "⚖️ 信经对比"), ("memory", "🧠 速记自测"), ("sources", "🔖 来源")]
TITLE = "旧约历史书 · 欧陆改革宗深读"

def _plain(t):
    return re.sub(r"<[^>]+>", "", t)

def toc(body):
    hs = re.findall(r'<h([2-4]) id="([^"]+)"[^>]*>(.*?)</h\1>', body)
    tree = []
    for lv, id, t in hs:
        t = _plain(t); lv = int(lv)
        node = {"id": id, "t": t, "ch": []}
        if lv == 2 or not tree:
            tree.append(node)
        elif lv == 3:
            tree[-1]["ch"].append(node)
        else:
            if not tree[-1]["ch"]:
                tree[-1]["ch"].append({"id": tree[-1]["id"] + "-sec", "t": "本节", "ch": []})
            tree[-1]["ch"][-1]["ch"].append(node)
    def li(node, nums, level):
        num = ".".join(str(n) for n in nums)
        title = H.escape(node["t"])
        ch = node["ch"]
        has = " has" if ch else ""
        btn = ('<button class="tg" type="button" aria-label="展开或收起下级目录" aria-expanded="true">▼</button>' if ch else "")
        sub = ""
        if ch:
            inner = "".join(li(c, nums + [i + 1], level + 1) for i, c in enumerate(ch))
            sub = f'<ol class="toc-l{level+1}">{inner}</ol>'
        return (f'<li class="l{level}{has}" data-id="{H.escape(node["id"])}">'
                f'<div class="grp"><span class="num">{num}</span>'
                f'<a href="#{H.escape(node["id"])}" title="{title}">{title}</a>{btn}</div>{sub}</li>')
    return "".join(li(n, [i + 1], 1) for i, n in enumerate(tree))

def wrap_blk(body, eager=2):
    parts = re.split(r'(?=<h[23]\b)', body, flags=re.I)
    kept = [ch for ch in parts if ch.strip()]
    out = []
    bk = None
    for i, ch in enumerate(kept):
        raw = ch
        lead = []
        while True:
            m = re.match(r'\s*<!--BK(OPEN|CLOSE):(\w+)-->', ch)
            if not m: break
            lead.append((m.group(1), m.group(2)))
            ch = ch[m.end():]
        trail = []
        while True:
            m = re.search(r'<!--BK(OPEN|CLOSE):(\w+)-->\s*$', ch)
            if not m: break
            trail.insert(0, (m.group(1), m.group(2)))
            ch = ch[:m.start()]
        ch = re.sub(r'<!--BK(?:OPEN|CLOSE):\w+-->', '', ch)
        cur = bk
        for kind, val in lead:
            cur = val if kind == 'OPEN' else None
        this_bk = cur
        after = cur
        for kind, val in trail:
            after = val if kind == 'OPEN' else None
        bk = after
        attr = f' data-bk="{this_bk}"' if this_bk else ''
        if not ch.strip():
            continue
        if i < eager:
            out.append(f'<section class="blk" data-i="{i}"{attr}>{ch}</section>')
            continue
        ids = re.findall(r'\sid="([^"]+)"', ch)
        stubs = "".join(f'<i class="lazy-id" id="{H.escape(x)}"></i>' for x in ids)
        out.append(
            f'<section class="blk is-lazy" data-i="{i}"{attr}>'
            f'<div class="lazy-ids" hidden>{stubs}</div>'
            f'<template class="lazy-body">{ch}</template>'
            f'<div class="lazy-ph" aria-hidden="true"></div></section>'
        )
    return "".join(out)


COMMON_NOTES = '<p>本站为学习辅助，不是教会宪章或官方译本。三大普世信经与三项联合信条的正文引文，逐字取自 <a href="https://ccifellowship.org" target="_blank" rel="noopener">ccifellowship.org</a>（脚注编号在引文中省略，以便对照正文）。经文出处与正文引段均使用<strong>中文和合本修订版（RCUV，2010）</strong>，预打包于本页本地 JSON，可离线弹出；若某节无法取得修订版正文，本站会在构建报告中列出，不会默默改用旧和合本。地图为示意图，地点为学界常用定位，边界属示意。年代在有争议处标明早期出埃及说（出埃及约主前 1446，进入迦南约 1406）或其他看法。威斯敏斯特准则若出现，皆为本站摘要，非逐字官方译文，除非已从权威出处核对。讲解、图示与预表对照为本站欧陆改革宗学习概述，不是原文译本。</p><p>延伸与对照：<a href="https://ccifellowship.org" target="_blank" rel="noopener">洛杉矶国际教会 ccifellowship.org</a> · <a href="https://www.ccreformed.org/" target="_blank" rel="noopener">洛杉矶改革宗·恩约教会</a> · <a href="https://www.reformedbeginner.net/" target="_blank" rel="noopener">改革宗初学者</a> · <a href="https://canrc.org" target="_blank" rel="noopener">CanRC</a> · <a href="https://www.urcna.org" target="_blank" rel="noopener">URCNA</a>。完整书目与版本史见 <a href="sources.html">来源页</a>。</p>'

def notes_block(extra=None):
    bits = []
    if extra:
        if isinstance(extra, (list, tuple)):
            bits.extend(x for x in extra if x)
        else:
            bits.append(extra)
    bits.append(COMMON_NOTES)
    inner = "".join(bits)
    return (f'<details class="notes more" id="src-notes"><summary>来源与说明</summary>'
            f'<div class="notes-body">{inner}</div></details>')

THEMES = (("night","🌃 夜色"),("dim","🌑 暗幕"),("light","☀️ 日光"),("dawn","🌅 羊皮"),("ocean","🌊 深海"))

def page(slug, title, body, desc="", extra_notes=None):
    nav = "".join(f'<a href="{s}.html"{" class=on" if s == slug else ""}>{t}</a>' for s, t in PAGES)
    i = [s for s, _ in PAGES].index(slug)
    pv = PAGES[i - 1] if i > 0 else None; nx = PAGES[i + 1] if i + 1 < len(PAGES) else None
    pager = '<nav class="pager">' + (f'<a href="{pv[0]}.html"><small>← 上一页</small>{pv[1]}</a>' if pv else "<span></span>") + (f'<a href="{nx[0]}.html"><small>下一页 →</small>{nx[1]}</a>' if nx else "") + "</nav>"
    notes = notes_block(extra_notes)
    import iconmap
    mm = iconmap.for_page(slug)
    if mm:
        close = body.find("</section>")
        if close >= 0 and "hero" in body[:close]:
            body = body[:close+len("</section>")] + mm + body[close+len("</section>"):]
        else:
            body = mm + body
    body = wrap_blk(body + notes)
    tc = toc(body)
    ths = "".join(f'<button class="dock-th" type="button" data-theme="{k}" aria-label="{H.escape(lab)}" title="{H.escape(lab)}">{lab.split()[0]}</button>' for k,lab in THEMES)
    prev_h = (pv[0] + ".html") if pv else "index.html"
    next_h = (nx[0] + ".html") if nx else "index.html"
    return f"""<!doctype html><html lang="zh-Hans" data-theme="night" data-page="{slug}" data-ver="{VER}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{H.escape(title)} · {TITLE}</title><meta name="description" content="{H.escape(desc or title)}"><meta name="theme-color" content="#0b1020">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E📜%3C/text%3E%3C/svg%3E">
<script>(function(h){{h.classList.add('js');try{{var t=localStorage.getItem('otb.theme');if(t==='paper')t='dawn';if(t)h.setAttribute('data-theme',t);if(localStorage.getItem('otb.toc')==='off')h.classList.add('toc-off');var w=+localStorage.getItem('otb.tocw');if(w>=200&&w<=720)h.style.setProperty('--tocw',w+'px')}}catch(e){{}}}})(document.documentElement)</script>
<link rel="stylesheet" href="assets/site.css?v={VER}"><link rel="manifest" href="./manifest.json"><link rel="apple-touch-icon" href="./icon.svg"></head><body>
<div class="clouds" aria-hidden="true"><i style="--c:rgba(90,169,255,.55);--s:420px;--x:-8%;--y:-6%;--t:32s"></i><i style="--c:rgba(242,193,78,.4);--s:360px;--x:72%;--y:8%;--t:26s"></i><i style="--c:rgba(169,139,255,.45);--s:480px;--x:40%;--y:70%;--t:38s"></i></div>
<div class="prog" aria-hidden="true"></div>
<header class="top"><button class="ib" id="tocBtn" aria-label="显示/隐藏目录" type="button">☰ <small>目录</small></button><a class="brand" href="index.html">📜 <span>{TITLE}</span></a><div class="navwrap"><nav class="nav" aria-label="页面">{nav}</nav></div>
<button class="ib top-search" id="searchBtn" type="button" aria-label="全站搜索" title="全站搜索（/ 或 Ctrl+K）" aria-haspopup="dialog">🔎<small class="ts-k">搜索</small></button>
<div class="legpop"><button class="ib" id="legBtn" aria-expanded="false" aria-label="笔记标记图例" type="button">🖍 <span class="lab">标记</span></button>
<div class="panel" role="note"><strong>笔记标记图例</strong>
<div class="legend" style="margin:8px 0 0;padding:0;border:0;background:none">
<span><b class="k">重点</b>＝金色底纹</span>
<span><b class="h">难点</b>＝红色波浪线</span>
<span><b class="xr">指向基督</b>＝粉色实线</span>
<span><b class="cv">圣约</b>＝青色虚线</span>
<span><b class="mm">记忆钩</b>＝紫色点线</span>
<span><b class="th">总纲</b>＝金条左边线</span>
<span><span class="d">年代</span></span>
<span><span class="pl">地名</span></span>
<span><span class="pn">人物</span></span>
<span><span class="vr">经文出处（点按弹出修订版）</span></span>
<span><span class="qa-q">Q</span> / <span class="qa-a">A</span>＝海德堡要理问答标记</span>
</div></div></div>
</header>
<div class="wrap"><aside class="toc" id="tocPanel" aria-label="本页目录">
<div class="toc-scroll">
<div class="toc-head"><h5>本页目录 · {H.escape(title)}</h5>
<input id="tocQ" type="search" placeholder="🔍 筛选目录…" aria-label="筛选目录">
<div class="tools"><button class="ib" type="button" id="tocAll">⇅ 全部展开/收起</button><button class="ib" type="button" data-print title="打印本页或存为 PDF">🖨 打印 / PDF</button></div></div>
<ol class="toc-l1" id="tocRoot">{tc}</ol>
</div>
<div class="toc-resizer" id="tocResize" role="separator" aria-orientation="vertical" aria-label="拖动调整目录宽度" tabindex="0"></div>
</aside><div class="scrim" id="tocScrim"></div>
<main id="main">{body}{pager}</main></div>
<footer>📜 {TITLE} · 版本 {VER} · GROKstudy｜信条引文取自 <a href="https://ccifellowship.org" target="_blank" rel="noopener">ccifellowship.org</a>｜经文为和合本修订版（2010）。<a href="#src-notes">本页来源与说明</a> · <a href="sources.html">来源总页</a> · <button type="button" class="flink" data-print>🖨 打印 / PDF</button><span class="offline-note" id="offlineNote" hidden> · 📴 当前离线，已缓存的页面仍可阅读</span></footer>
<nav class="dock" aria-label="快捷导航与主题">
<a class="dock-i" href="index.html" title="首页" aria-label="首页">🏠</a>
<a class="dock-i" href="{prev_h}" title="上一页" aria-label="上一页">◀</a>
<a class="dock-i" href="{next_h}" title="下一页" aria-label="下一页">▶</a>
<button class="dock-i" id="toTop" type="button" title="回到顶部" aria-label="回到顶部">⬆</button>
<span class="dock-sep" aria-hidden="true"></span>
{ths}
</nav>
<script src="assets/verse.js?v={VER}" defer></script>
<script src="assets/site.js?v={VER}" defer></script></body></html>"""
