# -*- coding: utf-8 -*-
from lib import *

def _svg_offices():
    return '''<div class="vizbox reveal"><div class="viz-t">✝️ 历史书中的三重职分汇聚于基督</div>
<svg class="vsvg" viewBox="0 0 860 320" role="img" aria-label="先知、祭司、君王三重职分从历史书汇聚于基督">
  <defs>
    <linearGradient id="gPro" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="var(--blue)" stop-opacity=".28"/><stop offset="100%" stop-color="var(--blue)" stop-opacity=".85"/></linearGradient>
    <linearGradient id="gPri" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="var(--teal)" stop-opacity=".28"/><stop offset="100%" stop-color="var(--teal)" stop-opacity=".85"/></linearGradient>
    <linearGradient id="gKin" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="var(--gold)" stop-opacity=".28"/><stop offset="100%" stop-color="var(--gold)" stop-opacity=".85"/></linearGradient>
  </defs>
  <!-- Left office boxes -->
  <rect x="18" y="24" width="274" height="74" rx="14" fill="var(--glass2)" stroke="var(--blue)" stroke-width="2"/>
  <text x="34" y="52" fill="var(--hd)" font-size="16" font-weight="800">📣 先知职分 · 传讲圣言</text>
  <text x="34" y="76" fill="var(--ink2)" font-size="12">撒母耳 · 拿单 · 以利亚 · 以利沙 · 户勒大</text>

  <rect x="18" y="123" width="274" height="74" rx="14" fill="var(--glass2)" stroke="var(--teal)" stroke-width="2"/>
  <text x="34" y="151" fill="var(--hd)" font-size="16" font-weight="800">🕯️ 祭司职分 · 献祭代求</text>
  <text x="34" y="175" fill="var(--ink2)" font-size="12">非尼哈 · 撒督 · 耶何耶大 · 大祭司约书亚</text>

  <rect x="18" y="222" width="274" height="74" rx="14" fill="var(--glass2)" stroke="var(--gold)" stroke-width="2"/>
  <text x="34" y="250" fill="var(--hd)" font-size="16" font-weight="800">👑 君王职分 · 牧养争战</text>
  <text x="34" y="274" fill="var(--ink2)" font-size="12">大卫 · 所罗门 · 希西家 · 约西亚</text>

  <!-- Middle failure/shadow pill -->
  <rect x="332" y="42" width="212" height="44" rx="10" fill="var(--glass)" stroke="var(--line)"/>
  <text x="438" y="69" text-anchor="middle" fill="var(--ink2)" font-size="13">受拒、逼迫 · 假先知混杂</text>

  <rect x="332" y="138" width="212" height="44" rx="10" fill="var(--glass)" stroke="var(--line)"/>
  <text x="438" y="165" text-anchor="middle" fill="var(--ink2)" font-size="13">牛羊之血不能除罪 · 祭司必死</text>

  <rect x="332" y="236" width="212" height="44" rx="10" fill="var(--glass)" stroke="var(--line)"/>
  <text x="438" y="263" text-anchor="middle" fill="var(--ink2)" font-size="12">大卫犯罪 · 列王背约 · 王位中断</text>

  <!-- Connecting curves -->
  <path d="M292 61 L332 64" stroke="url(#gPro)" stroke-width="3" fill="none"/>
  <path d="M292 160 L332 160" stroke="url(#gPri)" stroke-width="3" fill="none"/>
  <path d="M292 259 L332 258" stroke="url(#gKin)" stroke-width="3" fill="none"/>
  <path d="M544 64 C575 64, 580 135, 610 148" stroke="var(--blue)" stroke-width="3" fill="none"/>
  <path d="M544 160 L610 160" stroke="var(--teal)" stroke-width="3" fill="none"/>
  <path d="M544 258 C575 258, 580 185, 610 172" stroke="var(--gold)" stroke-width="3" fill="none"/>

  <!-- Right Christ convergence node -->
  <rect x="610" y="66" width="232" height="188" rx="20" fill="var(--glass2)" stroke="var(--pink)" stroke-width="2.5"/>
  <text x="726" y="102" text-anchor="middle" fill="var(--pink)" font-size="18" font-weight="900">✝️ 耶稣基督 · 受膏者</text>
  <text x="726" y="130" text-anchor="middle" fill="var(--hd)" font-size="13.5" font-weight="700">大先知：完全启示救赎旨意</text>
  <text x="726" y="160" text-anchor="middle" fill="var(--hd)" font-size="13.5" font-weight="700">唯一大祭司：一次献上自己</text>
  <text x="726" y="190" text-anchor="middle" fill="var(--hd)" font-size="13.5" font-weight="700">永远君王：用道与灵统管护卫</text>
  <text x="726" y="226" text-anchor="middle" fill="var(--ink2)" font-size="12.5">《海德堡要理问答》第 31 问</text>
</svg></div>'''

def _svg_cov_cycle():
    return '''<div class="vizbox reveal"><div class="viz-t">🔄 申命记圣约律法在历史书中的展开与基督的成全</div>
<svg class="vsvg" viewBox="0 0 860 230" role="img" aria-label="圣约赐福、背约受咒、被掳管教、认罪回转与基督代受咒诅">
  <rect x="16" y="70" width="142" height="86" rx="14" fill="var(--glass2)" stroke="var(--teal)" stroke-width="2"/>
  <text x="87" y="102" text-anchor="middle" fill="var(--hd)" font-size="14.5" font-weight="800">① 立约与赐福</text>
  <text x="87" y="126" text-anchor="middle" fill="var(--ink2)" font-size="12">申28:1-14 · 书21:43</text>
  <text x="87" y="144" text-anchor="middle" fill="var(--ink2)" font-size="12">得地 · 享安息</text>

  <path d="M158 113 L188 113" stroke="var(--orange)" stroke-width="2.5" fill="none"/>
  <polygon points="188,108 198,113 188,118" fill="var(--orange)"/>

  <rect x="200" y="70" width="142" height="86" rx="14" fill="var(--glass2)" stroke="var(--red)" stroke-width="2"/>
  <text x="271" y="102" text-anchor="middle" fill="var(--hd)" font-size="14.5" font-weight="800">② 背约与受咒</text>
  <text x="271" y="126" text-anchor="middle" fill="var(--ink2)" font-size="12">申28:15-68 · 士2</text>
  <text x="271" y="144" text-anchor="middle" fill="var(--ink2)" font-size="12">拜偶像 · 战败饥荒</text>

  <path d="M342 113 L372 113" stroke="var(--red)" stroke-width="2.5" fill="none"/>
  <polygon points="372,108 382,113 372,118" fill="var(--red)"/>

  <rect x="384" y="70" width="142" height="86" rx="14" fill="var(--glass2)" stroke="var(--purple)" stroke-width="2"/>
  <text x="455" y="102" text-anchor="middle" fill="var(--hd)" font-size="14.5" font-weight="800">③ 被掳与管教</text>
  <text x="455" y="126" text-anchor="middle" fill="var(--ink2)" font-size="12">王下17; 25 · 申28:64</text>
  <text x="455" y="144" text-anchor="middle" fill="var(--ink2)" font-size="12">地享安息 · 余民留存</text>

  <path d="M526 113 L556 113" stroke="var(--blue)" stroke-width="2.5" fill="none"/>
  <polygon points="556,108 566,113 556,118" fill="var(--blue)"/>

  <rect x="568" y="70" width="128" height="86" rx="14" fill="var(--glass2)" stroke="var(--green)" stroke-width="2"/>
  <text x="632" y="102" text-anchor="middle" fill="var(--hd)" font-size="14.5" font-weight="800">④ 回转归回</text>
  <text x="632" y="126" text-anchor="middle" fill="var(--ink2)" font-size="12">王上8:46-53 · 尼9</text>
  <text x="632" y="144" text-anchor="middle" fill="var(--ink2)" font-size="12">认罪 · 重建圣殿</text>

  <path d="M696 113 L716 113" stroke="var(--pink)" stroke-width="2.5" fill="none"/>
  <polygon points="716,108 726,113 716,118" fill="var(--pink)"/>

  <rect x="728" y="48" width="118" height="130" rx="16" fill="var(--glass2)" stroke="var(--pink)" stroke-width="2.5"/>
  <text x="787" y="84" text-anchor="middle" fill="var(--pink)" font-size="15" font-weight="900">✝️ 基督成全</text>
  <text x="787" y="110" text-anchor="middle" fill="var(--hd)" font-size="12.5" font-weight="700">代受律法咒诅</text>
  <text x="787" y="132" text-anchor="middle" fill="var(--ink2)" font-size="12">加3:13</text>
  <text x="787" y="156" text-anchor="middle" fill="var(--hd)" font-size="12.5" font-weight="700">成就永约之福</text>
</svg></div>'''

def body():
    o = []
    o.append('''<section class="hero reveal"><div class="kick">THEMATIC STUDY · CONTINENTAL REFORMED · GROKstudy 20261226-v8</div>
<h1>✝️ 三重职分与圣约主线</h1>
<p class="lead">如果只按卷次读历史书，容易被众多人名与战役淹没；从欧陆改革宗圣约神学切入，三条纵贯全书的深层主轴立刻浮现：<b class="xr">基督的三重职分</b>（先知·祭司·君王）、<b class="cv">申命记的约福与约咒</b>，以及<b class="k">神与民同在的敬拜中心</b>。</p>
<div class="chips"><span class="chip">📣 先知 · 🕯️ 祭司 · 👑 君王</span><span class="chip">📜 申命记约福约咒</span><span class="chip">🏛️ 会幕 → 圣殿 → 基督</span><span class="chip">📖 海德堡 31 问 · 比利时 21/26 条</span></div></section>''')

    o.append('''<div class="qstrip reveal">
<div class="qcard" style="--qc:var(--pink)"><span class="qn">1</span><div><b>三重受膏职分</b><p>旧约先知、祭司、君王分立且相继失败，唯有受膏者基督将三职完全合于一身。</p></div></div>
<div class="qcard" style="--qc:var(--gold)"><span class="qn">2</span><div><b>圣约解经钥匙</b><p>申28章的约福与约咒是约书亚记至列王纪的裁判尺度，最终指向基督代受咒诅（加3:13）。</p></div></div>
<div class="qcard" style="--qc:var(--teal)"><span class="qn">3</span><div><b>同在与敬拜主线</b><p>从示罗会幕到第一、第二圣殿，荣耀离开又归回，最终在道成肉身的基督里实现（约1:14）。</p></div></div>
</div><!--QSTRIP_END-->''')

    # 1. 三重职分
    o.append(H2("off-tri", "✝️", "基督的三重职分在历史书中的展开", "var(--pink)"))
    o.append(_svg_offices())

    o.append(H3("off-prophet", "📣", "先知职分：圣约检察官与神的话"))
    o.append('<p>摩西预言神必兴起一位像他的先知，百姓必须听从他（申18:15-18）。在历史书中，先知并不是预测未来的算命者，而是<b class="cv">圣约的检察官</b>——每当君王与百姓偏离律法，神便差派先知直指其罪，宣告约的审判与恩典。</p>')
    o.append(grid([
        card("撒母耳：转折点的先知", "<p>在「耶和华的言语稀少」的黑暗世代（撒上3:1），撒母耳以神的话立王、责备扫罗「听命胜于献祭」（撒上15:22），确立了<b class='k'>王权必须服在神的话之下</b>。</p>", "📣", "var(--blue)"),
        card("拿单与迦得：大卫王座旁的圣言", "<p>大卫贵为君王，拿单仍凭神的话宣告大卫之约（撒下7:4-17），并在大卫犯奸淫杀人后当面指责「你就是那人」（撒下12:7）。</p>", "⚖️", "var(--purple)"),
        card("以利亚与以利沙：与巴力争战", "<p>北国深陷巴力敬拜时，以利亚在迦密山以天降之火显明唯有耶和华是神（王上18:36-39）；神仍为自己留下七千未向巴力屈膝的余民（王上19:18）。</p>", "🔥", "var(--red)"),
        card("户勒大与以斯拉：律法的复兴", "<p>约西亚在殿中得见律法书，女先知户勒大宣告圣约审判必临（王下22:14-20）；归回后，文士以斯拉「定志考究遵行耶和华的律法，又将律例典章教训以色列人」（拉7:10）。</p>", "📜", "var(--gold)")
    ], 260))

    o.append(H3("off-priest", "🕯️", "祭司职分：赎罪、圣洁与中保代求"))
    o.append('<p>罪人不能直接站在圣洁之神面前，必须藉着合法祭司、按律法献祭与代求。历史书一面记述忠心祭司如何维系敬拜，一面毫不留情地揭露人手祭司的败坏与必死性，使人仰望那位<b class="xr">永远常存的大祭司</b>（来7:23-25）。</p>')
    o.append(grid([
        card("非尼哈与示罗会幕", "<p>约书亚记中，大祭司以利亚撒与约书亚同分迦南地（书14:1）；非尼哈为神忌邪，领受「永远当祭司职任的约」（民25:12-13；书22:13）。</p>", "⛺", "var(--teal)"),
        card("以利家的败落与撒督系兴起", "<p>以利二子亵渎圣物（撒上2:12-17），神宣告必为自己立一个「忠心的祭司」（撒上2:35），经撒督（王上2:35）一路指向基督。</p>", "🕯️", "var(--orange)"),
        card("耶何耶大与大祭司约书亚", "<p>耶何耶大冒险藏匿约阿施、废除亚他利雅并重新立约（王下11）；归回时，大祭司约书亚与所罗巴伯同筑祭坛（拉3:2），成为基督洁净与加冕的预表（亚3:1-5）。</p>", "🛡️", "var(--green)")
    ], 260))

    o.append(H3("off-king", "👑", "君王职分：从「以色列中没有王」到大卫永约"))
    o.append('<p>士师记四次强调「那时以色列中没有王，各人任意而行」（士17:6；士21:25）。但扫罗证明「像列国一样」的王只会奴役百姓（撒上8:11-18）；唯有按神心意、在圣约之下牧养百姓的王，才能带来公义与安息。</p>')
    o.append(table(["历史书阶段", "先知职分焦点", "祭司职分焦点", "君王职分焦点", "指向基督的张力"], [
        ["约书亚记", "约书亚宣读摩西律法（书8:34）", "抬约柜过约旦河；示罗立会幕（书3；书18:1）", "耶和华军队的元帅（书5:14）", "地上的安息尚未完全（来4:8）"],
        ["士师·路得", "底波拉作先知与士师（士4:4）", "利未人漂泊败坏（士17–19）", "「以色列中没有王」；伯利恒预备大卫家谱（得4:17）", "急需一位公义、永远的王"],
        ["撒母耳记", "撒母耳、拿单以圣言膏王责王", "以利家受审，预言忠心祭司（撒上2:35）", "大卫之约：国位坚定到永远（撒下7:12-16）", "大卫仍犯罪软弱，非终极君王"],
        ["列王纪", "以利亚、以利沙、以赛亚力挽狂澜", "所罗门建殿献祭；后期圣殿被玷污", "王国分裂；希西家、约西亚复兴仍难阻被掳", "大卫的灯不灭，却等待新大卫"],
        ["历代志·归回", "先知哈该、撒迦利亚激励建殿；以斯拉讲律法", "大卫编排祭司班次；约书亚重建祭坛", "所罗巴伯为大卫后裔却无王冠；波斯王为器皿", "三职合一唯有在弥赛亚身上成就"]
    ]))

    # 2. 申命记约福约咒
    o.append(H2("cov-curse", "📜", "申命记的约福与约咒：历史书的解经钥匙", "var(--gold)"))
    o.append(_svg_cov_cycle())
    o.append(H3("cov-key", "🔑", "为什么历史书是「申命记式」的救赎史"))
    o.append('<p>在进迦南之前，摩西在摩押平原藉《申命记》28章把生死祸福陈明在以色列面前：<b class="k">顺服耶和华的声音，必在应许之地享安息与丰盛；离弃神去事奉别神，必招致战败、饥荒，直到被赶出那地</b>（申28:1-68）。约书亚记至列王纪的作者，正是手握这把圣约尺子来衡量每一代百姓与君王。</p>')
    o.append(KEY('<p><b>两条不可割裂的线：</b>如果只看西奈之约的律法条款（顺服蒙福、背约被掳），以色列的历史本该在主前 586 年彻底终结；但神早在<b class="cv">亚伯拉罕之约</b>（创15；创17）与<b class="cv">大卫之约</b>（撒下7）里以自己起誓施恩。因此，<b class="k">圣约的公义带来被掳，圣约的恩典带来余民与归回</b>，最终在十字架上相遇——基督为我们受了律法的咒诅（加3:13），使亚伯拉罕的福临到万民（加3:14）。</p>'))

    o.append(H3("cov-stages", "📊", "五大历史应验阶段"))
    o.append(table(["阶段", "经文坐标", "申命记条款应验", "恩约如何保守"], [
        ["① 得地享安息", "书21:43-45；书24", "「耶和华应许赐福给以色列家的话，一句也没有落空」", "神信实成就亚伯拉罕得地之约"],
        ["② 士师循环", "士2:11-23", "离弃耶和华即交在仇敌手中（申28:25）", "百姓哀声叹气，神仍动怜悯兴起士师"],
        ["③ 王国兴衰", "王上8；王上11；王下17", "所罗门献殿祷告明引申28；北国因金牛犊与巴力被掳", "神「因他仆人大卫的缘故」为犹大留灯（王上11:36）"],
        ["④ 南国被掳", "王下24–25；代下36:21", "耶路撒冷被焚，地享安息七十年（利26:34-35）", "约雅斤蒙恩抬头（王下25:27-30），王室血脉未绝"],
        ["⑤ 认罪归回", "拉9；尼9；代下7:14", "在被掳之地回心转意，神必听祷告领回（申30:1-5）", "感动古列下诏，余民重建圣殿与圣约群体"]
    ]))

    # 3. 会幕到圣殿
    o.append(H2("temple-line", "🏛️", "同在与敬拜：从会幕到圣殿到基督", "var(--teal)"))
    o.append(H3("temple-arc", "🛤️", "神的同在如何在历史书中移动"))
    o.append('<p>圣约的核心应许是「我要作你们的神，你们要作我的子民」（利26:12），其可见标记就是<b class="k">神的居所</b>。历史书忠实记录了敬拜中心从流动会幕到宏伟圣殿、再从荣光离去到归回重建的起伏，打破一切把建筑当护身符的迷信（撒上4:3；耶7:4）。</p>')
    o.append(table(["时期与居所", "经文", "神学意义", "失败或张力", "在基督里的成全"], [
        ["示罗会幕", "书18:1；撒上1–4", "神在应许之地设立敬拜中心", "百姓把约柜当法宝，约柜反被非利士人掳去（撒上4）", "基督的同在绝不可被人的宗教仪式操纵"],
        ["锡安帐幕", "撒下6；代上15–16", "大卫把约柜迎入耶路撒冷，王权与敬拜合一", "乌撒擅手扶约柜致死，显明神的圣洁", "唯有无罪的中保能敞开亲近神的道路"],
        ["所罗门第一圣殿", "王上6–8；代下5–7", "云彩充满圣殿，万民可向此殿祷告（王上8:41-43）", "天和天上的天尚且不足居住；百姓后在殿中立偶像（王下21）", "基督说「你们拆毁这殿，我三日内要再建立起来」（约2:19）"],
        ["所罗巴伯第二圣殿", "拉3–6", "余民先筑祭坛后立殿基，恢复按律法敬拜", "老年人见根基不及前殿而大哭（拉3:12）", "「这殿后来的荣耀必大过先前的荣耀」（该2:9）——基督亲临其中"],
        ["真圣殿与教会", "约1:14；约2:21；林前3:16", "道成肉身「支搭帐幕在我们中间」", "地上圣殿成为影儿，已在十字架幔子裂开时完成使命", "基督是真圣殿，教会是圣灵居住的活石之殿（彼前2:5）"]
    ]))

    # 4. 欧陆改革宗认信印证
    o.append(H2("off-conf", "📜", "欧陆改革宗认信逐字印证", "var(--purple)"))
    o.append(H3("off-hc31", "📖", "海德堡要理问答第 31 问：基督为何被称为「受膏者」"))
    o.append(cq("HC", 31))
    o.append(H3("off-bc21", "📖", "比利时信条第 21 条：唯一的大祭司基督"))
    o.append(cq("BC", 21))
    o.append(H3("off-bc26", "📖", "比利时信条第 26 条：基督的代求与唯一中保"))
    o.append(cq("BC", 26))

    return "".join(o)
