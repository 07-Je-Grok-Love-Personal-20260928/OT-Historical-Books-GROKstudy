# -*- coding: utf-8 -*-
import re, html as H
from lib import VER

NAV_GROUPS = [
    ("①", "📖", "圣经", [
        ("1.1", "index", "📖", "圣经", "救赎史主线 · 圣约架构 · 基督中心"),
    ]),
    ("②", "🗺️", "史地背景", [
        ("2.1", "history", "🗺️", "史地总览", "年代学 · 12卷总弧 · 历史坐标"),
        ("2.2", "history-geo", "⛰️", "迦南地理", "陆桥 · 五带 · 心脏地形"),
        ("2.3", "history-world", "🌍", "帝国列国", "亚述 · 巴比伦 · 波斯 · 列王对应"),
        ("2.4", "history-culture", "🎭", "文化考古", "近东习俗 · 节期 · 考古佐证"),
    ]),
    ("③", "📜", "逐卷深读", [
        ("3.1", "joshua", "⚔️", "约书亚记", "应许成就 · 征服分地 · 示剑立约"),
        ("3.2", "judges", "🌾", "士师·路得", "循环堕落 · 至近亲属 · 救赎者"),
        ("3.3", "samuel", "👑", "撒母耳记", "膏立君王 · 大卫之约 · 扫罗与大卫"),
        ("3.4", "kings", "🏛️", "列王纪", "所罗门建殿 · 王国分裂 · 先知被掳"),
        ("3.5", "chronicles", "📜", "历代志", "家谱 · 圣殿敬拜 · 归回盼望"),
        ("3.6", "return", "🧱", "拉·尼·斯", "归回重建 · 隐藏护理 · 两约之间"),
    ]),
    ("④", "✝️", "专题深研", [
        ("4.1", "offices", "✝️", "三重职分与圣约", "先知·祭司·君王 · 约福约咒 · 圣殿"),
    ]),
    ("⑤", "🕊️", "信经信条", [
        ("5.1", "confessions", "📚", "信条对照", "三项联合信条 · 逐字引文"),
        ("5.2", "creeds", "✨", "三大信经", "使徒 · 尼西亚 · 亚他那修背诵版"),
        ("5.3", "compare", "⚖️", "信经对比", "为何是三大信经 · 十二维度对比"),
        ("5.4", "memory", "🧠", "速记自测", "口诀 · 闪卡 · 互动自测"),
    ]),
    ("⑥", "🧭", "导览与资料", [
        ("6.1", "guide", "🧭", "导览与指南", "学习路线 · 12卷速览 · 使用说明"),
        ("6.2", "sources", "🔖", "来源与核对", "逐字来源 · 神学院书目 · 版本史"),
    ]),
]

PAGES = [(slug, f"{ic} {name}") for _, _, _, items in NAV_GROUPS for _, slug, ic, name, _ in items]
PAGE_META = {}
for gnum, gic, gname, items in NAV_GROUPS:
    for pnum, slug, ic, name, sub in items:
        PAGE_META[slug] = (gnum, gic, gname, pnum, ic, name, sub, items[0][1])

TITLE = "旧约历史书 · 欧陆改革宗深读"

_ZH = ["", "一", "二", "三", "四", "五", "六", "七", "八", "九", "十",
       "十一", "十二", "十三", "十四", "十五", "十六", "十七", "十八", "十九", "二十",
       "二十一", "二十二", "二十三", "二十四", "二十五", "二十六", "二十七", "二十八", "二十九", "三十"]

def _zh_num(n):
    return _ZH[n] if 0 < n < len(_ZH) else str(n)

def _plain(t):
    return re.sub(r"<[^>]+>", "", t).strip()

def _strip_zh_prefix(inner):
    # Strip any manual leading "一、" / "二、" (even after leading emoji) so we never double-number
    return re.sub(r'^((?:<[^>]+>|s|[^一-鿿A-Za-z0-9]){0,8})[一二三四五六七八九十百]+、s*', r'\1', inner, count=1)

def number_and_toc(body):
    """Synchronize hierarchical numbers across both page headings (h2/h3/h4) and sidebar TOC:
       h2 -> 一、 二、 三、 ...
       h3 -> 1. 2. 3. ... (per h2)
       h4 -> 1.1 1.2 ... (per h3)
    """
    tree = []
    c1 = c2 = c3 = 0
    pat = re.compile(r'<h([2-4]) id="([^"]+)"([^>]*)>(.*?)</h\1>', re.S)

    def repl(m):
        nonlocal c1, c2, c3
        lv = int(m.group(1))
        hid = m.group(2)
        attrs = m.group(3)
        inner = m.group(4)
        if lv == 2:
            c1 += 1; c2 = 0; c3 = 0
            inner = _strip_zh_prefix(inner)
            num = _zh_num(c1) + "、"
            node = {"id": hid, "t": _plain(inner), "num": num, "ch": []}
            tree.append(node)
        elif lv == 3:
            if not tree:
                c1 += 1
                tree.append({"id": hid + "-g", "t": "正文", "num": _zh_num(c1) + "、", "ch": []})
            c2 += 1; c3 = 0
            num = f"{c2}."
            node = {"id": hid, "t": _plain(inner), "num": num, "ch": []}
            tree[-1]["ch"].append(node)
        else:
            if not tree:
                c1 += 1
                tree.append({"id": hid + "-g", "t": "正文", "num": _zh_num(c1) + "、", "ch": []})
            if not tree[-1]["ch"]:
                c2 += 1
                tree[-1]["ch"].append({"id": tree[-1]["id"] + "-sec", "t": "本节", "num": f"{c2}.", "ch": []})
            c3 += 1
            num = f"{c2}.{c3}"
            node = {"id": hid, "t": _plain(inner), "num": num, "ch": []}
            tree[-1]["ch"][-1]["ch"].append(node)
        return f'<h{lv} id="{hid}"{attrs}><span class="hn">{num}</span>{inner}</h{lv}>'

    numbered_body = pat.sub(repl, body)

    def li(node, level):
        num = H.escape(node["num"])
        title = H.escape(node["t"])
        ch = node["ch"]
        has = " has" if ch else ""
        btn = ('<button class="tg" type="button" aria-label="展开或收起下级目录" aria-expanded="true">▾</button>' if ch else '<span class="tg leaf" aria-hidden="true"></span>')
        sub = ""
        if ch:
            inner = "".join(li(c, level + 1) for c in ch)
            sub = f'<ol class="toc-l{level+1}">{inner}</ol>'
        return (f'<li class="l{level}{has}" data-id="{H.escape(node["id"])}">'
                f'<div class="grp">{btn}<a href="#{H.escape(node["id"])}" title="{title}"><span class="num">{num}</span>{title}</a></div>{sub}</li>')

    toc_html = "".join(li(n, 1) for n in tree)
    return numbered_body, toc_html

def wrap_blk(body, eager=2):
    parts = re.split(r'(?=<h[23]\b)', body, flags=re.I)
    kept = [ch for ch in parts if ch.strip()]
    out = []
    bk = None
    for i, ch in enumerate(kept):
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

COMMON_NOTES = '<p>本站为学习辅助，不是教会宪章或官方译本。三大普世信经与三项联合信条的正文引文，逐字取自 <a href="https://ccifellowship.org" target="_blank" rel="noopener">ccifellowship.org</a>（脚注编号在引文中省略，以便对照正文）。经文出处与正文引段均使用<strong>中文和合本修订版（RCUV，2010）</strong>，预打包于本页本地 JSON，可离线弹出；若某节无法取得修订版正文，本站会在构建报告中列出，不会默默改用旧和合本。地图为示意图，地点为学界常用定位，边界属示意。年代在有争议处标明早期出埃及说（出埃及约主前 1446，进入迦南约 1406）或其他看法。图标与短标题为本站学习辅助，不是圣经或信条原文。讲解、图示与预表对照为本站欧陆改革宗学习概述，不是原文译本。</p><p>延伸与对照：<a href="https://ccifellowship.org" target="_blank" rel="noopener">洛杉矶国际教会 ccifellowship.org</a> · <a href="https://www.ccreformed.org/" target="_blank" rel="noopener">洛杉矶改革宗·恩约教会</a> · <a href="https://www.reformedbeginner.net/" target="_blank" rel="noopener">改革宗初学者</a> · <a href="https://canrc.org" target="_blank" rel="noopener">CanRC</a> · <a href="https://www.urcna.org" target="_blank" rel="noopener">URCNA</a>。完整书目与版本史见 <a href="sources.html">来源页</a>。</p>'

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

def _build_nav(slug):
    parts = []
    for gnum, gic, gname, items in NAV_GROUPS:
        is_on = any(s == slug for _, s, _, _, _ in items)
        links = "".join(
            f'<a href="{s}.html" class="{"on" if s == slug else ""}"><span class="pnum">{pnum}</span><span class="pi">{ic}</span><span class="pt"><b>{H.escape(name)}</b><small>{H.escape(sub)}</small></span></a>'
            for pnum, s, ic, name, sub in items
        )
        parts.append(
            f'<div class="ng{" on" if is_on else ""}">'
            f'<button class="ngb" type="button" aria-haspopup="true" aria-expanded="false">'
            f'<span class="gn">{gnum}</span><span class="gi">{gic}</span><span class="gt">{H.escape(gname)}</span><i aria-hidden="true">▾</i></button>'
            f'<div class="ndd" role="menu"><b class="ndh">{gnum} {gic} {H.escape(gname)}</b>{links}</div></div>'
        )
    return "".join(parts)

def _build_crumb(slug):
    gnum, gic, gname, pnum, ic, name, _, first_slug = PAGE_META[slug]
    return (f'<nav class="crumb" aria-label="当前位置">'
            f'<a href="index.html">📜 旧约历史书</a>'
            f'<span class="sep" aria-hidden="true">›</span>'
            f'<a href="{first_slug}.html">{gnum} {gic} {H.escape(gname)}</a>'
            f'<span class="sep" aria-hidden="true">›</span>'
            f'<span class="cur"><span class="pnum">{pnum}</span> {ic} {H.escape(name)}</span>'
            f'</nav>')

def page(slug, title, body, desc="", extra_notes=None):
    nav = _build_nav(slug)
    crumb = _build_crumb(slug)
    i = [s for s, _ in PAGES].index(slug)
    pv = PAGES[i - 1] if i > 0 else None; nx = PAGES[i + 1] if i + 1 < len(PAGES) else None
    pager = '<nav class="pager">' + (f'<a href="{pv[0]}.html"><small>← 上一页</small>{pv[1]}</a>' if pv else "<span></span>") + (f'<a href="{nx[0]}.html"><small>下一页 →</small>{nx[1]}</a>' if nx else "") + "</nav>"
    notes = notes_block(extra_notes)
    import iconmap
    mm = iconmap.for_page(slug)
    if mm:
        close = body.find("</section>")
        if close >= 0 and "hero" in body[:close]:
            # Insert memory map right after hero (and quick-orientation strip if present)
            after_hero = body[close+len("</section>"):]
            qend = after_hero.find("<!--QSTRIP_END-->")
            if qend >= 0:
                pos = close + len("</section>") + qend + len("<!--QSTRIP_END-->")
                body = body[:pos] + mm + body[pos:]
            else:
                body = body[:close+len("</section>")] + mm + after_hero
        else:
            body = mm + body
    body, tc = number_and_toc(body)
    body = wrap_blk(crumb + body + notes)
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
<header class="top"><button class="ib" id="tocBtn" aria-label="显示/隐藏目录" type="button">☰ <small>目录</small></button><a class="brand" href="index.html">📜 <span>旧约历史书</span><small class="bver">GROKstudy v8</small></a><div class="navwrap"><nav class="nav" aria-label="分组导航">{nav}</nav></div>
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
<span><span class="pnum">人物</span></span>
<span><span class="vr">经文出处（点按弹出修订版）</span></span>
<span><span class="qa-q">Q</span> / <span class="qa-a">A</span>＝海德堡要理问答标记</span>
</div></div></div>
</header>
<div class="wrap"><aside class="toc" id="tocPanel" aria-label="本页目录">
<div class="toc-scroll">
<div class="toc-head">
  <div class="toch"><h5>📑 本页目录</h5><button class="toc-x" id="tocClose" type="button" aria-label="隐藏目录" title="隐藏目录">✕</button></div>
  <div class="toclv" role="group" aria-label="目录展开层级"><span>展开到</span><button type="button" data-lv="1" aria-pressed="false">1级</button><button type="button" data-lv="2" aria-pressed="true">2级</button><button type="button" data-lv="3" aria-pressed="false">3级</button><button type="button" data-lv="9" id="tocAll" aria-pressed="false">全部</button></div>
  <input id="tocQ" type="search" placeholder="🔍 筛选目录…" aria-label="筛选目录">
  <div class="tools"><button class="ib" type="button" data-print title="打印本页或存为 PDF">🖨 打印 / PDF</button></div>
</div>
<ol class="toc-l1" id="tocRoot">{tc}</ol>
</div>
<div class="toc-resizer" id="tocResize" role="separator" aria-orientation="vertical" aria-label="拖动调整目录宽度" tabindex="0"></div>
</aside><div class="scrim" id="tocScrim"></div>
<main id="main">{body}{pager}</main></div>
<footer><div>旧约历史书 · 欧陆改革宗深读 · GROKstudy {VER}</div>
<div>三项联合信条与三大普世信经逐字源自 <a href="https://ccifellowship.org" target="_blank" rel="noopener">ccifellowship.org</a> · 经文为中文和合本修订版（2010）· <a href="guide.html">导览与指南</a> · <a href="sources.html">来源与核对</a></div></footer>
<nav class="dock" aria-label="快捷工具"><a class="dock-i" href="index.html" title="圣经（首页）" aria-label="圣经（首页）">📖</a><button class="dock-i" type="button" data-search title="全站搜索" aria-label="全站搜索">🔎</button><button class="dock-i" type="button" data-toc title="目录" aria-label="目录">☰</button><span class="dock-sep" aria-hidden="true"></span>{ths}<span class="dock-sep" aria-hidden="true"></span><a class="dock-i" href="{prev_h}" title="上一页" aria-label="上一页">◀</a><a class="dock-i" href="{next_h}" title="下一页" aria-label="下一页">▶</a><button class="dock-i" type="button" data-top title="回顶部" aria-label="回顶部">▲</button></nav>
<script src="assets/verse.js?v={VER}" defer></script><script src="assets/site.js?v={VER}" defer></script></body></html>"""
