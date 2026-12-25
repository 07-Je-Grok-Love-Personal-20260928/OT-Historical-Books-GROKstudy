# -*- coding: utf-8 -*-
"""v7: build a lightweight static full-site search index (docs/assets/data/search-index.json)."""
import os, re, json, html as H

TERMS = ["ḥesed", "hesed", "berit", "shalom", "torah", "goel", "kabod", "ruach", "YHWH", "LXX", "弥赛亚", "圣约", "余民", "护理"]

def _txt(s):
    s = re.sub(r"<script\b[^>]*>.*?</script>", " ", s, flags=re.S)
    s = re.sub(r"<style\b[^>]*>.*?</style>", " ", s, flags=re.S)
    s = re.sub(r"<svg\b[^>]*>.*?</svg>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    s = H.unescape(s)
    return re.sub(r"\s+", " ", s).strip()

def build(out_dir, pages, titles):
    items = []
    for slug, nav in pages:
        path = os.path.join(out_dir, slug + ".html")
        if not os.path.exists(path):
            continue
        raw = open(path, encoding="utf-8").read()
        raw = raw.replace('<template class="lazy-body">', "").replace("</template>", "")
        m = re.search(r"<main\b[^>]*>(.*)</main>", raw, flags=re.S)
        body = m.group(1) if m else raw
        ptitle = titles.get(slug, nav)
        # split by h2/h3/h4
        parts = re.split(r'(<h([2-4]) id="([^"]+)"[^>]*>.*?</h\2>)', body, flags=re.S)
        # parts: [pre, heading, lv, id, pre, heading...]
        pre = parts[0]
        def add(hid, head, chunk):
            refs = []
            for r in re.findall(r'<span class="vr"[^>]*>(.*?)</span>', chunk + head, flags=re.S):
                t = _txt(r)
                if t and t not in refs:
                    refs.append(t)
            text = _txt(chunk)
            kws = [t for t in TERMS if t.lower() in (text + _txt(head)).lower()]
            items.append({
                "p": slug, "pt": ptitle, "id": hid, "h": _txt(head) if head else ptitle,
                "t": text[:1400], "r": " ".join(refs[:24]), "k": " ".join(kws),
            })
        add("", "", pre[:1200])
        i = 1
        while i < len(parts):
            head, lv, hid = parts[i], parts[i + 1], parts[i + 2]
            chunk = parts[i + 3] if i + 3 < len(parts) else ""
            # don't index the bottom source notes as a section? keep them, harmless
            add(hid, head, chunk)
            i += 4
    data = {"v": "20261224-v7", "n": len(items), "items": items}
    d = os.path.join(out_dir, "assets", "data")
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, "search-index.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
    return len(items), os.path.getsize(p)
