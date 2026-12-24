# -*- coding: utf-8 -*-
"""v6.0 新增可视化与内容模块：大卫家谱、四卷文学结构、总时间轴、两座圣殿图、尼希米城墙城门图、希伯来语核心术语表。"""
import html as H

def david_genealogy():
    nodes = [
        ("圣约起点 · 创12; 17", "亚伯拉罕", "列国要因他的后裔得福；应许的源头。", "var(--gold)", ""),
        ("君王支派 · 创49:10", "犹大 → 法勒斯", "圭必不离犹大；他玛所生法勒斯（得4:12）。", "var(--orange)", ""),
        ("恩典嫁接 · 得4:13–22", "波阿斯 & 路得", "外邦摩押女子因信归入以色列，蒙至近亲属（go'el）赎买。", "var(--green)", ""),
        ("大卫先祖 · 得4:17", "俄备得 → 耶西", "伯利恒的牧羊家族；士师黑暗尽头的恩典苗裔。", "var(--teal)", ""),
        ("大卫之约 · 撒下7; 代上17", "大卫王", "神起誓坚立他的家、国与宝座，直到永远。", "var(--blue)", ""),
        ("建殿与分国 · 王上1–11", "所罗门 → 犹大诸王", "大卫的灯虽经亚哈斯、玛拿西暗夜，因圣约却永不熄灭（王下8:19）。", "var(--purple)", ""),
        ("被掳存余 · 王下25:27; 代上3:17", "约雅斤 → 所罗巴伯", "巴比伦抬头（主前561）→ 归回作犹大省长，重建第二圣殿（该2:23）。", "var(--gold)", ""),
        ("圣约成全 · 太1:1–17; 路3:23–38", "✝️ 耶稣基督", "亚伯拉罕的后裔、大卫的子孙、永远的君王与真圣殿。", "var(--pink)", " christ"),
    ]
    cards = "".join(
        f'<div class="gen-node{ex}" style="--c:{c}"><span class="gen-tag">{tag}</span><b>{name}</b><small>{desc}</small></div>'
        for tag, name, desc, c, ex in nodes
    )
    return (
        '<div class="genealogy reveal">'
        '<div class="gen-h">🌿 大卫家谱与弥赛亚世系：从亚伯拉罕到基督（得4:18–22；代上1–3；太1:1–17；路3:23–38）</div>'
        f'<div class="gen-flow">{cards}</div>'
        '<p class="mut" style="margin:8px 0 0;font-size:13px">注：马太福音 1 章循王位继承线（经所罗门），路加福音 3 章循血统支线（经大卫之子拿单），共同见证耶稣基督是合法的大卫子孙与全人类的救主。</p>'
        '</div>'
    )

def struct_joshua():
    parts = [
        ("第一部分 · 书1–5", "进地：跨越与立约预备", "约书亚受命、喇合得救、过约旦河、吉甲行割礼与守逾越节、见耶和华军队的元帅。", "var(--gold)"),
        ("第二部分 · 书6–12", "征服：中部→南方→北方", "耶利哥倒塌、亚干之罪与艾城、以巴路山筑坛宣读律法、南方与北方联盟击溃（共31王）。", "var(--red)"),
        ("第三部分 · 书13–21", "分地：十二支派承受产业", "河东两支派半与河西九支派半拈阄分地、迦勒得希伯仑、设六座逃城与四十八座利未城。", "var(--green)"),
        ("第四部分 · 书22–24", "事奉：安息与示剑续约", "河东筑证坛化解分裂、约书亚临终劝勉、示剑重申圣约——「至于我和我家，我们必定事奉耶和华」。", "var(--purple)"),
    ]
    boxes = "".join(f'<div class="four-box" style="--c:{c}"><b>{t}</b><div style="font-weight:700;margin-bottom:4px">{h}</div><small>{b}</small></div>' for t,h,b,c in parts)
    return (
        '<div class="lit-struct reveal">'
        '<div class="lit-h">📐 约书亚记四段式文学结构（首尾呼应：吉甲立约预备 ↔ 示剑续约事奉）</div>'
        f'<div class="four-grid">{boxes}</div>'
        '</div>'
    )

def struct_judges():
    steps = [
        ("1", "💔", "行恶离弃", "以色列人行耶和华眼中看为恶的事，去事奉巴力与亚斯他录。", "var(--red)"),
        ("2", "⛓️", "交于压迫", "耶和华的怒气发作，将他们交在外邦仇敌手中（8–40年）。", "var(--orange)"),
        ("3", "😢", "痛苦呼求", "百姓在重压之下向耶和华哀求（多半是求脱苦而非真悔改）。", "var(--purple)"),
        ("4", "⚔️", "兴起士师", "耶和华的灵降在士师身上，施行拯救，击败仇敌。", "var(--green)"),
        ("5", "🕊️", "国中太平", "国中太平若干年；士师一死，百姓再次偏离，且比先前更甚。", "var(--teal)"),
    ]
    cards = "".join(f'<div class="cyc-step" style="--c:{c}"><span class="ic">{ic}</span><b>{n}. {t}</b><small>{b}</small></div>' for n,ic,t,b,c in steps)
    return (
        '<div class="lit-struct reveal">'
        '<div class="lit-h">🌀 士师记「向下螺旋」文学结构（七轮循环 + 越转越深的道德崩溃）</div>'
        f'<div class="cyc-grid">{cards}</div>'
        '<p class="mut" style="margin:8px 0 0;font-size:13.5px"><b>螺旋下坠轨迹：</b>俄陀聂（典范）→ 以笏 → 底波拉 → 基甸（晚年造以弗得）→ 耶弗他（轻率许愿）→ 参孙（孤身失守）→ 士17–21（米迦造像、利未人的妾、便雅悯险些灭族：「那时以色列中没有王，各人照自己眼中看为对的去做」）。</p>'
        '</div>'
    )

def struct_ruth():
    rows = [
        (0, "A · 第1章", "由满变空：伯利恒饥荒 → 摩押丧夫丧子 → 拿俄米自称「玛拉（苦）」，空空回来。", "var(--red)", ""),
        (1, "B · 第2章", "田间相遇：路得拾穗「恰巧」进波阿斯田，波阿斯以恩慈遮护（愿你蒙报偿在神翅膀下）。", "var(--green)", ""),
        (2, "★ C · 第3章（核心转折）", "禾场求赎：路得顺服拿俄米，请波阿斯用衣襟遮盖——以至近亲属（go'el）身份负起赎买之责。", "var(--gold)", " center"),
        (1, "B' · 第4:1–12", "城门公议：波阿斯在十位长老前合法赎买土地并迎娶路得，全城百姓祝福。", "var(--teal)", ""),
        (0, "A' · 第4:13–22", "由空得满：拿俄米怀抱孙儿俄备得（妇女说「拿俄米得孩子了」）→ 家谱直指大卫王。", "var(--purple)", ""),
    ]
    inner = "".join(f'<div class="chi-row{ex}" style="--lv:{lv};--c:{c}"><b>{tag}</b>{txt}</div>' for lv,tag,txt,c,ex in rows)
    return (
        '<div class="lit-struct reveal">'
        "<div class=\"lit-h\">🔁 路得记交错对称结构（Chiasm：A – B – C – B' – A'）</div>"
        f'<div class="chiasm">{inner}</div>'
        '</div>'
    )

def struct_esther():
    rows = [
        (0, "A · 斯1–2", "波斯王筵席，瓦实提被废；犹大孤女以斯帖被立为王后，末底改救王有功却未得赏。", "var(--blue)", ""),
        (1, "B · 斯3", "哈曼受高升，因末底改不跪拜而掣普珥（签），颁布灭绝全帝国犹太人的谕旨。", "var(--red)", ""),
        (2, "C · 斯4–5", "全城禁食三日；以斯帖「死就死吧」冒险见王，设第一次筵席；哈曼立五十肘高木架。", "var(--orange)", ""),
        (3, "★ 枢轴转折 · 斯6:1", "「那一夜，王睡不着觉」——王读历史册发现末底改救驾之功；哈曼被迫牵马尊荣末底改！", "var(--gold)", " center"),
        (2, "C' · 斯7", "以斯帖设第二次筵席揭露恶谋；哈曼反被挂在自己为末底改所立的木架上。", "var(--teal)", ""),
        (1, "B' · 斯8", "末底改受高升接掌王戒，颁布准许犹太人聚集自卫的新谕旨，遍传一百二十七省。", "var(--green)", ""),
        (0, "A' · 斯9–10", "仇敌本想辖制之日反倒「转忧为喜」；设立普珥节筵席，末底改为本族求好处。", "var(--purple)", ""),
    ]
    inner = "".join(f'<div class="chi-row{ex}" style="--lv:{lv};--c:{c}"><b>{tag}</b>{txt}</div>' for lv,tag,txt,c,ex in rows)
    return (
        '<div class="lit-struct reveal">'
        '<div class="lit-h">🔄 以斯帖记「大逆转」交错对称结构（全书以斯6:1 王失眠为隐藏护理的枢轴）</div>'
        f'<div class="chiasm">{inner}</div>'
        '</div>'
    )

def master_timeline():
    rows = [
        ("主前 1406–1375", "⚔️ 约书亚记", "摩西（临终，申命记）", "埃及新王国第十八王朝（势力收缩，迦南城邦林立）", "var(--red)"),
        ("主前 1375–1050", "🌀 士师记 · 🌾 路得记", "底波拉（女先知）、撒母耳（末期）", "埃及麦尼普塔石碑（约1208）；非利士「海上民族」定居沿海", "var(--orange)"),
        ("主前 1050–931", "👑 撒母耳记上下 · 王上1–11 · 代上1–代下9", "撒母耳、拿单、迦得、亚希雅", "埃及与亚述皆处低谷期，以色列建立大卫—所罗门区域强国", "var(--purple)"),
        ("主前 931–722", "🏛️ 王上12–王下17 · 代下10–28", "北国：以利亚、以利沙、阿摩司、何西阿；南国：俄巴底亚、约珥、以赛亚、弥迦", "埃及示撒（925）→ 亚兰大马士革 → 新亚述帝国崛起（提革拉毗列色三世、撒缦以色五世、撒珥根二世灭北国）", "var(--pink)"),
        ("主前 722–586", "🏛️ 王下18–25 · 代下29–36", "以赛亚、弥迦、那鸿、西番雅、哈巴谷、耶利米", "亚述西拿基立围城（701）→ 新巴比伦尼布甲尼撒崛起（605/597/586 三次掳掠并焚毁圣殿）", "var(--green)"),
        ("主前 605–538", "⛓️ 被掳七十年（王下25尾声 · 代下36:20–23）", "以西结（巴比伦河边）、但以理（巴比伦/波斯宫廷）", "新巴比伦帝国（尼布甲尼撒、伯沙撒）→ 539 波斯古列（居鲁士）入巴比伦", "var(--gray)"),
        ("主前 538–432", "🧱 以斯拉记 · 尼希米记 · 以斯帖记", "哈该、撒迦利亚（建殿期，520）；玛拉基（尼希米后期）", "波斯帝国：古列（538归回）→ 大流士一世（516建殿完工）→ 亚哈随鲁/薛西（483–473以斯帖）→ 亚达薛西一世（458以斯拉、445尼希米）", "var(--teal)"),
    ]
    items = []
    for yr, bks, props, emp, c in rows:
        items.append(
            f'<div class="mtl-row" style="--c:{c}">'
            f'<div class="mtl-yr">{yr}</div>'
            f'<div class="mtl-col"><b>📜 历史书卷</b>{bks}</div>'
            f'<div class="mtl-col"><b>🔥 同期先知</b>{props}</div>'
            f'<div class="mtl-col"><b>🌍 列国与帝国宗主</b>{emp}</div>'
            f'</div>'
        )
    return (
        '<div class="master-tl reveal">'
        '<div class="mtl-h">🗓️ 十二卷历史书 × 同期先知 × 列国帝国总对照时间轴（主前 1406–432）</div>'
        f'<div class="mtl-grid">{"".join(items)}</div>'
        '</div>'
    )

def temples_diagram():
    svg1 = '''<svg viewBox="0 0 420 205" role="img" aria-label="所罗门圣殿平面示意图">
  <rect x="8" y="10" width="404" height="185" rx="12" fill="none" stroke="#e9b949" stroke-width="2" stroke-dasharray="6 4"/>
  <text x="20" y="28" font-size="11" fill="currentColor" opacity=".8">外院与内院（铜祭坛 · 铜海 · 十座铜盆座）</text>
  <!-- Courtyard items -->
  <rect x="295" y="72" width="54" height="44" rx="6" fill="rgba(224,87,62,.25)" stroke="#e0573e" stroke-width="1.6"/>
  <text x="322" y="98" text-anchor="middle" font-size="11" font-weight="700" fill="currentColor">铜祭坛</text>
  <circle cx="322" cy="148" r="21" fill="rgba(59,143,217,.28)" stroke="#3b8fd9" stroke-width="1.6"/>
  <text x="322" y="152" text-anchor="middle" font-size="11" font-weight="700" fill="currentColor">铜海</text>
  <text x="386" y="106" text-anchor="middle" font-size="11" font-weight="700" fill="#e9b949">东门</text>
  <!-- Main temple building -->
  <rect x="26" y="54" width="246" height="96" rx="6" fill="rgba(233,185,73,.12)" stroke="#e9b949" stroke-width="2.2"/>
  <!-- Most Holy Place 20x20 -->
  <rect x="26" y="54" width="76" height="96" fill="rgba(214,69,122,.22)" stroke="#d6457a" stroke-width="1.8"/>
  <text x="64" y="88" text-anchor="middle" font-size="12" font-weight="800" fill="currentColor">至圣所</text>
  <text x="64" y="105" text-anchor="middle" font-size="10" fill="currentColor" opacity=".85">20×20×20肘</text>
  <text x="64" y="122" text-anchor="middle" font-size="10" fill="#e9b949" font-weight="700">约柜·二基路伯</text>
  <!-- Holy Place 40x20 -->
  <rect x="102" y="54" width="124" height="96" fill="rgba(59,143,217,.14)" stroke="#3b8fd9" stroke-width="1.5"/>
  <text x="164" y="84" text-anchor="middle" font-size="12" font-weight="800" fill="currentColor">圣所（外殿）</text>
  <text x="164" y="102" text-anchor="middle" font-size="10" fill="currentColor" opacity=".85">40×20×30肘</text>
  <text x="164" y="120" text-anchor="middle" font-size="10" fill="currentColor" opacity=".9">金香坛 · 十金灯台 · 十陈设饼桌</text>
  <!-- Porch 10x20 -->
  <rect x="226" y="54" width="46" height="96" fill="rgba(47,163,107,.16)" stroke="#2fa36b" stroke-width="1.5"/>
  <text x="249" y="96" text-anchor="middle" font-size="11" font-weight="800" fill="currentColor">廊子</text>
  <text x="249" y="114" text-anchor="middle" font-size="9.5" fill="currentColor">10肘</text>
  <!-- Jachin & Boaz -->
  <circle cx="278" cy="76" r="7" fill="#e9b949"/><text x="278" y="64" text-anchor="middle" font-size="9.5" fill="currentColor">雅斤</text>
  <circle cx="278" cy="128" r="7" fill="#e9b949"/><text x="278" y="146" text-anchor="middle" font-size="9.5" fill="currentColor">波阿斯</text>
  <text x="20" y="180" font-size="10.5" fill="currentColor" opacity=".8">西 ← 至圣所（神同在宝座）——————————— 东（入口与献祭）</text>
</svg>'''
    svg2 = '''<svg viewBox="0 0 420 205" role="img" aria-label="第二圣殿结构与神学对照示意图">
  <rect x="8" y="10" width="404" height="185" rx="12" fill="none" stroke="#14a3a3" stroke-width="2" stroke-dasharray="6 4"/>
  <text x="20" y="28" font-size="11" fill="currentColor" opacity=".8">归回重建：先筑祭坛（拉3:2）→ 奠基（拉3:10）→ 516 完工（拉6:15）</text>
  <rect x="295" y="72" width="54" height="44" rx="6" fill="rgba(224,87,62,.25)" stroke="#e0573e" stroke-width="1.6"/>
  <text x="322" y="98" text-anchor="middle" font-size="11" font-weight="700" fill="currentColor">新祭坛</text>
  <text x="322" y="138" text-anchor="middle" font-size="10" fill="currentColor" opacity=".85">恢复早晚燔祭</text>
  <text x="322" y="153" text-anchor="middle" font-size="10" fill="currentColor" opacity=".85">与住棚节</text>
  <!-- Second Temple building -->
  <rect x="26" y="54" width="246" height="96" rx="6" fill="rgba(20,163,163,.12)" stroke="#14a3a3" stroke-width="2.2"/>
  <rect x="26" y="54" width="76" height="96" fill="rgba(139,92,246,.18)" stroke="#8b5cf6" stroke-width="1.8" stroke-dasharray="4 3"/>
  <text x="64" y="86" text-anchor="middle" font-size="12" font-weight="800" fill="currentColor">至圣所</text>
  <text x="64" y="104" text-anchor="middle" font-size="10" fill="#e0573e" font-weight="700">无约柜（已失）</text>
  <text x="64" y="122" text-anchor="middle" font-size="9.5" fill="currentColor" opacity=".85">等候真同在</text>
  <rect x="102" y="54" width="124" height="96" fill="rgba(20,163,163,.14)" stroke="#14a3a3" stroke-width="1.5"/>
  <text x="164" y="84" text-anchor="middle" font-size="12" font-weight="800" fill="currentColor">圣所</text>
  <text x="164" y="102" text-anchor="middle" font-size="10" fill="currentColor" opacity=".85">一金灯台 · 一香坛</text>
  <text x="164" y="120" text-anchor="middle" font-size="10" fill="currentColor" opacity=".85">一陈设饼桌（简朴）</text>
  <rect x="226" y="54" width="46" height="96" fill="rgba(47,163,107,.14)" stroke="#2fa36b" stroke-width="1.5"/>
  <text x="249" y="102" text-anchor="middle" font-size="11" font-weight="800" fill="currentColor">廊子</text>
  <text x="20" y="180" font-size="10.5" fill="#d6457a" font-weight="700">该2:9「这殿后来的荣耀必大过先前的荣耀」→ 基督亲临此殿（约2:19–21）</text>
</svg>'''
    return (
        '<div class="temple-viz reveal">'
        '<div class="tmp-h">🏛️ 所罗门圣殿（第一圣殿）与所罗巴伯圣殿（第二圣殿）结构对照</div>'
        '<div class="tmp-grid">'
        f'<div class="tmp-card"><h4>第一圣殿 · 所罗门建（主前 966–586，王上6–8；代下3–5）</h4>{svg1}<p>按会幕两倍比例建造（长60肘、宽20肘、高30肘），外绕三层旁屋，内包精金，云彩充满至圣所（王上8:10–11）。</p></div>'
        f'<div class="tmp-card"><h4>第二圣殿 · 所罗巴伯建（主前 516–主后 70，拉3–6）</h4>{svg2}<p>老人见根基哭号因规模不及前殿（拉3:12），且至圣所无约柜；但神借哈该应许万国所羡慕的必来——耶稣基督亲自进入此殿，并以自己的身体成为真圣殿。</p></div>'
        '</div></div>'
    )

def nehemiah_walls_svg():
    svg = '''<svg viewBox="0 0 640 360" role="img" aria-label="尼希米记主前445年耶路撒冷城墙与十大城门示意图">
  <rect x="0" y="0" width="640" height="360" rx="14" fill="rgba(20,163,163,.06)"/>
  <!-- Cardinal enemies -->
  <text x="320" y="24" text-anchor="middle" font-size="12" font-weight="800" fill="#e0573e">▲ 北：撒玛利亚（参巴拉）</text>
  <text x="626" y="185" text-anchor="end" font-size="12" font-weight="800" fill="#e0573e">东：亚扪（多比雅） ▶</text>
  <text x="320" y="346" text-anchor="middle" font-size="12" font-weight="800" fill="#e0573e">▼ 南：阿拉伯（基善）</text>
  <text x="14" y="185" text-anchor="start" font-size="12" font-weight="800" fill="#e0573e">◀ 西：亚实突人</text>
  <!-- Kidron Valley -->
  <path d="M 465,42 Q 492,180 448,320" fill="none" stroke="#3b8fd9" stroke-width="2.5" stroke-dasharray="5 4" opacity=".65"/>
  <text x="488" y="255" font-size="11" fill="#3b8fd9" font-weight="700">汲沦溪谷</text>
  <!-- City wall polygon (post-exilic Nehemiah wall) -->
  <path d="M 245,58 L 395,58 L 430,115 L 432,195 L 395,288 L 348,312 L 290,275 L 235,205 L 210,128 Z"
        fill="rgba(233,185,73,.14)" stroke="#e9b949" stroke-width="3.5"/>
  <!-- Temple Mount -->
  <rect x="330" y="76" width="84" height="66" rx="6" fill="rgba(214,69,122,.22)" stroke="#d6457a" stroke-width="2"/>
  <text x="372" y="106" text-anchor="middle" font-size="12" font-weight="800" fill="currentColor">第二圣殿</text>
  <text x="372" y="124" text-anchor="middle" font-size="10" fill="currentColor" opacity=".8">摩利亚山</text>
  <!-- City of David -->
  <text x="342" y="218" text-anchor="middle" font-size="12" font-weight="800" fill="currentColor">大卫城（俄斐勒）</text>
  <text x="342" y="235" text-anchor="middle" font-size="10" fill="currentColor" opacity=".8">西罗亚池 · 尼3:15</text>
  <!-- 10 Gates around the wall (counter-clockwise from Sheep Gate, Neh 3) -->
  <g font-size="11" font-weight="700" fill="currentColor">
    <circle cx="385" cy="58" r="5" fill="#2fa36b"/><text x="392" y="50">1.羊门（祭司起点）</text>
    <circle cx="305" cy="58" r="5" fill="#3b8fd9"/><text x="300" y="48" text-anchor="middle">2.鱼门</text>
    <circle cx="235" cy="78" r="5" fill="#8b5cf6"/><text x="225" y="74" text-anchor="end">3.古门</text>
    <circle cx="218" cy="158" r="5" fill="#f08a24"/><text x="208" y="162" text-anchor="end">4.谷门（夜间巡查起点）</text>
    <circle cx="290" cy="275" r="5" fill="#7c8796"/><text x="280" y="284" text-anchor="end">5.粪厂门</text>
    <circle cx="352" cy="308" r="5" fill="#14a3a3"/><text x="364" y="315">6.泉门（近王园）</text>
    <circle cx="408" cy="252" r="5" fill="#3b8fd9"/><text x="418" y="256">7.水门（尼8宣读律法）</text>
    <circle cx="430" cy="188" r="5" fill="#f08a24"/><text x="440" y="192">8.马门</text>
    <circle cx="430" cy="138" r="5" fill="#e9b949"/><text x="440" y="142">9.东门</text>
    <circle cx="418" cy="92" r="5" fill="#d6457a"/><text x="428" y="96">10.哈米弗甲门</text>
  </g>
</svg>'''
    return (
        '<div class="temple-viz reveal">'
        '<div class="tmp-h">🧱 尼希米记：主前 445 年耶路撒冷城墙与十大城门示意图（尼3；8:1–3）</div>'
        f'<div class="tmp-card">{svg}<p>尼希米记第 3 章按<b>逆时针方向</b>从东北角的<b>羊门</b>（大祭司以利亚实起首并分别为圣）绕城一周记述四十余组分段修造，最后回到羊门，共 52 天完工（尼6:15）。第 8 章全会众聚集在<b>水门前的宽阔处</b>听以斯拉宣读律法书。</p></div>'
        '</div>'
    )

def hebrew_glossary():
    rows = [
        ["חֶסֶד", "chesed", "慈爱、立约的忠诚之爱", "超越一时情感的盟约委身——波阿斯对路得、神对大卫家永不收回的慈爱。", "得1:8; 2:20; 撒下7:15"],
        ["בְּרִית", "berit", "约、圣约", "神主动设立并起誓维系的主仆关系（西奈之约、大卫之约），是历史书评判一切的准绳。", "书24:25; 撒下7; 王下23:3"],
        ["גֹּאֵל", "go'el", "至近亲属、赎买者", "替贫苦或亡故亲属赎地、赎身、留后的亲族——波阿斯预表基督为我们付上赎价。", "得2:20; 3:9; 4:1–10"],
        ["חֵרֶם", "cherem", "当灭之物、彻底归神", "分别出来全然归耶和华审判或专用之物；私取即犯圣约大罪（亚干、扫罗）。", "书6:17; 7:1; 撒上15:3"],
        ["שֹׁפֵט", "shofet", "士师、施行拯救与公义者", "不只是断案法官，更是神在危机中兴起的军事拯救者与约的维护者。", "士2:16–18; 撒上7:15"],
        ["מָשִׁיחַ", "mashiach", "受膏者（弥赛亚）", "被圣膏油膏立承担职分（先知、祭司、君王）之人；指向终极受膏者基督。", "撒上2:10; 24:6; 撒下22:51"],
        ["כָּבוֹד", "kavod", "荣耀、威严的同在", "原意「厚重」；约柜被掳时称「以迦博（荣耀离开）」，献殿时荣光充满圣殿。", "撒上4:21–22; 王上8:11"],
        ["בָּמָה", "bamah", "邱坛（高处祭坛）", "山丘上的敬拜场所，极易混入迦南巴力敬拜；列王纪以此检验诸王是否忠于独一圣所。", "王上3:2; 15:14; 王下18:4"],
        ["נַחֲלָה", "nachalah", "产业、承受之地", "神分给各支派不可永久变卖的恩典之地（拿伯的葡萄园），预表天上永存的基业。", "书11:23; 王上21:3"],
        ["שְׁאֵרִית", "she'erit", "余民、余种", "神在审判中凭拣选恩典保留下来的一小群忠信百姓，使应许不至断绝。", "王下19:30–31; 拉9:8,13–15"],
        ["תּוֹרָה", "torah", "律法、训诲、指引", "立约之神赐给百姓的生命之道；约西亚得律法书、以斯拉专心考究遵行并教训。", "书1:8; 王下22:8; 拉7:10"],
        ["שָׁלוֹם", "shalom", "平安、整全、和睦", "不只是停战，而是人在神圣约之下与神、与人、与地恢复完整秩序（所罗门之名源于此）。", "士6:24; 代上22:9; 斯10:3"],
    ]
    from lib import table
    return table(["希伯来原词", "音译", "核心含义", "在历史书中的神学角色", "代表经文"], rows)
