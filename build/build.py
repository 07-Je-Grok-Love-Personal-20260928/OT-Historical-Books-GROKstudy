# -*- coding: utf-8 -*-
import os, json, importlib, sys, re
sys.path.insert(0, os.path.dirname(__file__))
import lib, layout, maps, geo, vref, rcuv
OUT = os.path.join(os.path.dirname(__file__), "..", "docs")
geo.build(os.path.join(OUT, "assets", "geo"))
MAPS = maps.build(os.path.join(OUT, "assets", "maps"), lib.VER)
lib.MAPS = MAPS
lib.MAP = lambda k: maps.html(k, MAPS, lib.VER)
DESC = {"index": "旧约历史书（约书亚记—以斯帖记）欧陆改革宗深读：时间线、故事线、地图、圣约神学、三项联合信条与三大信经",}
TITLES = {"index": "圣经", "offices": "三重职分与圣约主线", "guide": "导览与指南", "history": "史地总览 · 年代学", "history-geo": "地理：陆桥、五带与心脏", "history-world": "帝国、被掳与列国", "history-culture": "文化区域与考古", "joshua": "约书亚记", "judges": "士师记 · 路得记", "samuel": "撒母耳记上下",
          "kings": "列王纪上下", "chronicles": "历代志上下", "return": "以斯拉记 · 尼希米记 · 以斯帖记", "confessions": "三项联合信条对照", "creeds": "三大普世信经 · 阅读背诵版",
          "compare": "三大信经深度对比", "memory": "速记与自测", "sources": "来源与核对"}

# leftover refs: book name + chapter:verse still bare after wrap
BN = vref.BN
BARE = re.compile(rf'(?:{BN})\s?\d{{1,3}}\s?[:：]\s?\d{{1,3}}|(?:{BN})\s?第?\s?\d{{1,3}}\s?章')

def leftover(html):
    s = html.find('<main'); e = html.rfind('</main>')
    body = html[s:e] if s>=0 else html
    body = re.sub(r'<span class="vr"[^>]*>.*?</span>', ' ', body, flags=re.S)
    body = re.sub(r'<script\b[^>]*>.*?</script>', ' ', body, flags=re.S)
    body = re.sub(r'<style\b[^>]*>.*?</style>', ' ', body, flags=re.S)
    body = re.sub(r'<svg\b[^>]*>.*?</svg>', ' ', body, flags=re.S)
    body = re.sub(r'<[^>]+>', ' ', body)
    body = re.sub(r'&[a-z]+;', ' ', body)
    found = []
    for m in BARE.finditer(body):
        t = m.group(0).strip()
        if t not in found: found.append(t)
    return found

only = sys.argv[1:]
stats = []
all_miss, all_omit, all_left = [], [], []
total_refs = 0
for slug, _ in layout.PAGES:
    if only and slug not in only: continue
    try: m = importlib.import_module("c_" + slug.replace("-", "_"))
    except ModuleNotFoundError: print("skip", slug); continue
    lib.PAGE_NOTES.clear()
    if hasattr(maps, "reset_notes"): maps.reset_notes()
    raw = m.body()
    extra = lib.take_notes()
    html = layout.page(slug, TITLES[slug], raw, DESC.get(slug, TITLES[slug] + " · 旧约历史书 欧陆改革宗深读"), extra_notes=extra)
    vref.REFS.clear()
    before = vref.STATS['refs']
    html = vref.wrap(html)
    nrefs = vref.STATS['refs'] - before
    vref.STATS['pages'][slug] = nrefs
    total_refs += nrefs
    page_refs = set(vref.REFS)
    st = rcuv.write_page(OUT, slug, page_refs)
    left = leftover(html)
    st['wrapped'] = nrefs
    st['unparsed'] = left
    stats.append(st)
    all_miss.extend((slug, x) for x in st['missing'])
    all_omit.extend((slug, x) for x in st['omitted_in_rcuv'])
    all_left.extend((slug, x) for x in left)
    open(os.path.join(OUT, slug + ".html"), "w").write(html)
    print("wrote", slug, "html", len(html), "refs", nrefs, "json", st['bytes'], "miss", len(st['missing']), "unparsed", len(left))

rep = dict(version=lib.VER, source="bible.fhl.net API version=rcuv (和合本修订版 2010), cached in /workspace/rcuv_raw; T2S applied",
           total_wrapped=total_refs, pages=stats,
           missing=[{"page":a,"ref":b} for a,b in all_miss],
           omitted_in_rcuv=[{"page":a,"ref":b} for a,b in all_omit],
           unparsed=[{"page":a,"text":b} for a,b in all_left])
os.makedirs(os.path.join(os.path.dirname(__file__), "data"), exist_ok=True)
json.dump(rep, open(os.path.join(os.path.dirname(__file__), "data", "rcuv_stats.json"), "w"), ensure_ascii=False, indent=1)

# Write clean redirect stub for legacy bible.html links
open(os.path.join(OUT, "bible.html"), "w").write(
    '<!doctype html><html lang="zh-Hans"><head><meta charset="utf-8">'
    '<meta http-equiv="refresh" content="0;url=index.html">'
    '<link rel="canonical" href="index.html">'
    '<title>圣经 · 旧约历史书 · 欧陆改革宗深读</title>'
    '<script>location.replace("index.html"+location.hash);</script>'
    '</head><body><p>已迁至首页：<a href="index.html">圣经</a></p></body></html>'
)

if not only:
    json.dump(dict(confessions=lib.USED, bible=sorted(set(lib.VUSED))), open(os.path.join(os.path.dirname(__file__), "data", "quotes_used.json"), "w"), ensure_ascii=False, indent=1)
print("TOTAL wrapped", total_refs, "MISSING", len(all_miss), "OMITTED", len(all_omit), "UNPARSED", len(all_left))
if all_miss:
    print("MISSING VERSES:")
    for x in all_miss: print(" ", x)
if all_left:
    print("UNPARSED (sample):")
    for x in all_left[:40]: print(" ", x)

if not only:
    import search_index
    n_idx, sz_idx = search_index.build(OUT, layout.PAGES, TITLES)
    print("search index", n_idx, "entries", sz_idx, "bytes")
