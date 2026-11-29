# -*- coding: utf-8 -*-
"""v4 visual modules: key-chapter strips, typology, covenant thread, king–prophet sync, daily life, confession theme links."""

CHAPS = {
    "jos": [("1–5", "过河立石", "约的纪念"), ("6–12", "征服战役", "耶利哥→艾城→南征北征"), ("13–21", "分地城邑", "产业与逃城"), ("22–24", "立约叮嘱", "选择事奉耶和华")],
    "jdg": [("1–2", "未尽之工", "循环的根"), ("3–16", "十二士师", "拯救却不持久"), ("17–21", "无王混乱", "各人任意而行")],
    "rut": [("1", "摩押路上", "你的神就是我的神"), ("2–3", "麦田与禾场", "至近亲属"), ("4", "城门赎回", "大卫家谱")],
    "sam": [("撒上1–7", "撒母耳兴起", "从示罗到米斯巴"), ("撒上8–15", "求王与扫罗", "人看外貌"), ("撒上16–31", "大卫受膏逃亡", "神看内心"), ("撒下1–10", "大卫国度", "约柜与约"), ("撒下11–24", "跌倒与挽回", "拔示巴、押沙龙")],
    "kgs": [("王上1–11", "所罗门荣裂", "建殿与背约"), ("王上12–16", "南北分裂", "金牛犊"), ("王上17–下8", "火的先知", "以利亚·以利沙"), ("王下9–17", "北国灭亡", "722 亚述"), ("王下18–25", "南国至被掳", "586 与一盏灯")],
    "chr": [("代上1–9", "家谱", "余民的根"), ("代上10–29", "大卫预备", "圣殿在心中"), ("代下1–9", "所罗门圣殿", "荣光充满"), ("代下10–36", "犹大诸王", "改革与被掳；古列诏回")],
    "ezr": [("1–6", "归回建殿", "古列→所罗巴伯"), ("7–10", "以斯拉改革", "律法与通婚")],
    "neh": [("1–7", "重建城墙", "52 日"), ("8–13", "宣读律法", "更新之约")],
    "est": [("1–4", "危机", "为了此时此刻"), ("5–10", "翻转", "普珥：人筹算，神掌权")],
}

def chap_strip(bid, title=""):
    items = CHAPS.get(bid)
    if not items: return ""
    cells = []
    pal = ["var(--gold)","var(--orange)","var(--red)","var(--purple)","var(--blue)","var(--teal)","var(--green)","var(--pink)"]
    for i,(ch,t,s) in enumerate(items):
        c = pal[i % len(pal)]
        cells.append(f'<div class="kch" style="--c:{c}"><b>{ch}</b><strong>{t}</strong><small>{s}</small></div>')
        if i < len(items)-1: cells.append('<span class="kch-a" aria-hidden="true">→</span>')
    return (f'<div class="kch-wrap reveal" aria-label="关键章节图"><div class="kch-h">📍 关键章节图'
            f'{" · "+title if title else ""}</div><div class="kch-row">{"".join(cells)}</div></div>')

def typo_chart():
    rows = [
        ("⚔️", "约书亚", "领百姓过河进安息之地", "耶稣（耶书亚）", "真约书亚领许多人进入真安息（来4）", "书1; 来4"),
        ("🌾", "士师", "临时拯救，循环复发", "永远的拯救者", "一次献上，永远有效（来10）", "士2; 来7"),
        ("👑", "大卫", "神所拣选的王，却仍犯罪", "大卫的子孙基督", "宝座直到永远（撒下7；路1:32-33）", "撒下7; 路1"),
        ("🏛️", "圣殿", "神的名与荣耀居住之处", "基督的身体与教会", "拆毁三日再建立（约2:19-21）", "王上8; 约2"),
        ("🧱", "归回重建", "余民从巴比伦回来", "复活与新造之民", "从死里归回（结37 的指向）", "拉1; 弗2"),
        ("🌅", "以斯帖", "隐藏的护理保全余种", "十字架上的翻转", "人的恶计不能废掉神的应许", "斯4; 罗8"),
    ]
    body = "".join(
        f'<div class="typo-r" style="--i:{i}">'
        f'<div class="typo-ot"><span class="ic">{ic}</span><b>{ot}</b><small>{otd}</small></div>'
        f'<div class="typo-arr" aria-hidden="true">⟶</div>'
        f'<div class="typo-nt"><b>✝️ {nt}</b><small>{ntd}</small><em>{ref}</em></div></div>'
        for i,(ic,ot,otd,nt,ntd,ref) in enumerate(rows)
    )
    return (f'<div class="typo reveal"><div class="typo-h">✝️ 预表指向基督</div>'
            f'<p class="mut" style="margin:0 0 8px">历史书里的人、地、职分是影儿；实体是基督。不是寓意解经的随意比附，而是圣经自己的指向（路24:27；来8:5）。</p>'
            f'<div class="typo-g">{body}</div></div>')

def cov_flow():
    steps = [
        ("🌳", "工作之约", "亚当为代表", "违命则死", "var(--gold)"),
        ("🕊️", "恩典之约", "同一实质", "在基督里施恩", "var(--teal)"),
        ("⭐", "亚伯拉罕", "地 · 后裔 · 祝福", "历史书的应许骨架", "var(--orange)"),
        ("⛰️", "西奈", "救赎在先，律法在后", "申28 是剧本", "var(--blue)"),
        ("👑", "大卫", "永远的宝座与殿", "一盏灯不灭", "var(--purple)"),
        ("✝️", "新约", "律法写在心上", "在基督里成全", "var(--pink)"),
    ]
    nd = []
    for i,(ic,t,s,d,c) in enumerate(steps):
        if i: nd.append('<span class="covf-a" aria-hidden="true">➤</span>')
        nd.append(f'<div class="covf-n" style="--c:{c}"><span>{ic}</span><b>{t}</b><small>{s}</small><em>{d}</em></div>')
    return ('<div class="covf reveal"><div class="covf-h">🔗 圣约主线（一约多施行）</div>'
            f'<div class="covf-row">{"".join(nd)}</div>'
            '<p class="mut">亚伯拉罕给出应许，摩西规定地上的生活方式，大卫指定承载者，新约宣告在基督里实现。历史书是这出戏的中段。</p></div>')

def sync_chart():
    """King / prophet synchrony — essential core of Kings."""
    rows = [
        ("约 870–850", "北：亚哈 / 南：约沙法", "以利亚", "迦密山对决；何烈山微小的声音", "王上17–19"),
        ("约 850–797", "北：约兰—耶户 / 南：约兰—约阿施", "以利沙", "双倍的灵；亚兰与北国的争战", "王下2–13"),
        ("约 793–753", "北：耶罗波安二世（表面繁荣）", "约拿 · 阿摩司 · 何西阿", "外邦也在神手中；社会不义与背约", "王下14; 摩、何"),
        ("约 740–686", "南：乌西雅—希西家", "以赛亚 · 弥迦", "以马内利；耶路撒冷蒙拯救", "王下18–20; 赛7"),
        ("约 640–586", "南：约西亚—西底家", "耶利米 · 西番雅 · 哈巴谷", "改革短暂；圣殿被焚的解释", "王下22–25"),
        ("约 605–538", "被掳巴比伦", "以西结 · 但以理", "荣耀离开又应许归回；外邦中的国度", "王下24–25; 结、但"),
    ]
    tr = "".join(
        f'<tr><td class="d">{y}</td><td>{k}</td><td><b class="pn">{p}</b></td><td>{w}</td><td class="vr-like">{r}</td></tr>'
        for y,k,p,w,r in rows
    )
    return ('<div class="sync reveal"><div class="sync-h">👑 王与先知同步表</div>'
            '<p class="mut" style="margin:0 0 8px">列王纪的核心不是“谁作王”，而是“神的话如何临到王”。先知的讲论与君王的年代必须对读，历史才读得懂。</p>'
            '<div class="tw"><table class="sync-t"><thead><tr><th>年代（约）</th><th>在位的王</th><th>主要先知</th><th>关键事件</th><th>经文</th></tr></thead>'
            f'<tbody>{tr}</tbody></table></div></div>')

def daily_life():
    items = [
        ("🍞", "饮食与节期", "饼、酒、油是日常祝福的记号；逾越、五旬、住棚把农时绑在救赎历史上。历史书中的饥荒与丰年，不是气候偶然，而是约的管教与恩惠。"),
        ("🏠", "家室与城门", "城门是法律与交易之处（得4；得的至近亲属在此赎回）。家谱、产业、逃城，显明地业属于神、借家族持守。"),
        ("⚔️", "战争与武器", "铁车、坚城、攻城锤出现在士师与列王。得胜不在兵器，而在是否求问耶和华（书9 未求问；王下19 希西家祷告）。"),
        ("🕍", "邱坛与圣殿", "邱坛是迦南宗教的日常空间；申命记要求独一敬拜中心。列王纪用“邱坛是否废去”作属灵温度计。"),
        ("📜", "条约与盟约", "古近东宗主条约（前言、条款、见证、祝福咒诅）帮助理解申命记与约书亚记 24 章的结构：历史书是约的执行记录。"),
        ("🪙", "贡赋与帝国", "暗利之家向亚述纳贡，巴比伦三次掳民。经济压力背后是政治偶像：向谁进贡，就是承认谁为宗主。"),
    ]
    cards = "".join(
        f'<div class="life-c reveal" style="--i:{i}"><span class="ic">{ic}</span><h4>{t}</h4><p>{b}</p></div>'
        for i,(ic,t,b) in enumerate(items)
    )
    return f'<div class="life"><div class="life-h">🏺 当时日常生活与文化</div><div class="life-g">{cards}</div></div>'

def theme_links():
    """Heidelberg / Belgic / Dort hooks by historical-book theme — short, no filler."""
    rows = [
        ("救赎历史的统一", "HC 19", "旧约如何指向基督"),
        ("正典范围", "BC 4", "十二卷列在摩西五经之后"),
        ("神的护理", "HC 27–28 / BC 13", "以斯帖式的隐藏护理、被掳中的保存"),
        ("偶像与独一敬拜", "HC 94–95 / BC 1", "金牛犊、巴力、邱坛"),
        ("君王与教会权柄", "BC 36", "王在神以下，不能自立为神"),
        ("拣选与余民", "DT I / HC 54", "北国虽亡，大卫的灯不灭；归回的是余种"),
    ]
    lis = "".join(f'<li><b>{t}</b> · <span class="chip">{c}</span> <small>{d}</small></li>' for t,c,d in rows)
    return ('<div class="themes reveal"><div class="themes-h">📜 主题 × 三项联合信条</div>'
            f'<ul class="themes-l">{lis}</ul>'
            '<p class="mut">完整逐字引文见各卷“信条对照”与「信条对照」专页。此处只作索引，便于记忆。</p></div>')
