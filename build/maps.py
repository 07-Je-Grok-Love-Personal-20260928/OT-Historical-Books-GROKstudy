# -*- coding: utf-8 -*-
"""旧约历史书地图：Natural Earth 公有领域底图（/workspace/ne），构建时预投影为静态 SVG（docs/assets/maps/*.svg），无 CDN。
地点坐标为通行考古/历史地理认定（多处为“约”）；古代海岸线（如波斯湾）与今日不同；路线为示意方向。"""
import os, html as H, re
import rmap
from rmap import PAL, ink
def M(k, n, en, lon, lat, y, t, c='blue', hl=False, ylab=False):
    return dict(k=k, n=n, en=en, ll=(lon, lat), y=y, t=t, c=c, hl=hl, ylab=ylab)
SPECS = {}
def S(**k): SPECS[k["id"]] = k; return k
# 1 征服迦南
S(id="conquest", title="约书亚征服迦南：过约旦河 → 中部 → 南方 → 北方", bbox=(34.15, 36.35, 30.95, 33.35), fine=True, fs=17,
  markers=[M("shi","什亭","Abel-shittim",35.66,31.84,"书2–3","摩押平原营地；探子由此出发去耶利哥。","gray"),
    M("gil","吉甲","Gilgal",35.50,31.85,"书4–5","过约旦河后第一营：立十二块石头、行割礼、守逾越节。","gold",True),
    M("jer","耶利哥","Jericho",35.44,31.87,"书6","绕城七日，城墙倒塌；喇合因信得救。","red",True),
    M("ai","艾城","Ai (et-Tell?)",35.26,31.92,"书7–8","因亚干取当灭之物而败；悔改后再战得胜。","orange"),
    M("ebal","以巴路山 · 示剑","Mt Ebal / Shechem",35.27,32.23,"书8:30–35; 24","筑坛、宣读祝福与咒诅；约书亚晚年在示剑立约。","purple",True),
    M("gib","基遍","Gibeon",35.18,31.85,"书9–10","基遍人用计立约；日头停留之战。","blue"),
    M("ajl","亚雅仑谷","Aijalon",35.02,31.84,"书10:12","“月亮啊，你要止在亚雅仑谷。”","blue"),
    M("lac","拉吉","Lachish",34.85,31.56,"书10:31–32","南方联军之一；第二日被攻取。","orange"),
    M("heb","希伯仑","Hebron",35.10,31.53,"书14; 15","迦勒八十五岁求得的山地。","green"),
    M("shl","示罗","Shiloh",35.29,32.06,"书18","会幕设立之地；在此拈阄分地。","gold"),
    M("haz","夏琐","Hazor",35.57,33.02,"书11","北方联盟之首，被火焚烧（考古见大火层，年代有争议）。","red")],
  routes=[("shi","gil","gold",.0),("gil","jer","red",.25),("jer","ai","orange",-.15),("gil","gib","blue",.2),("gib","lac","blue",.15),("gil","haz","red",-.18)],
  water=[("大海（地中海）",34.45,32.55),("盐海",35.62,31.35)], rcap="箭头为征服战役先后的示意方向（中部→南方→北方），不代表精确行军路线")
# 2 十二支派
S(id="tribes", title="十二支派分地（书13–21）与六座逃城", bbox=(34.15, 36.35, 30.95, 33.35), fine=True, fs=15,
  markers=[M("shl","示罗（会幕）","Shiloh",35.29,32.06,"书18:1","会众聚集，支起会幕，七支派在此拈阄。","gold",True),
    M("ked","基低斯","Kedesh",35.53,33.11,"逃城","拿弗他利山地的逃城（书20:7）。","red"),
    M("she","示剑","Shechem",35.28,32.21,"逃城","以法莲山地的逃城。","red"),
    M("heb","希伯仑","Hebron",35.10,31.53,"逃城","犹大山地的逃城（基列亚巴）。","red"),
    M("bez","比悉","Bezer",35.86,31.62,"逃城 · 约","约旦河东、旷野平原，属流便。","red"),
    M("ram","基列的拉末","Ramoth-gilead",35.85,32.52,"逃城 · 约","属迦得。","red"),
    M("gol","哥兰","Golan",35.83,32.86,"逃城 · 约","巴珊的逃城，属玛拿西。","red")],
  regions=[("流便",35.78,31.62,.16,.2,"teal"),("迦得",35.72,32.15,.17,.25,"teal"),("玛拿西（东半）",35.95,32.72,.25,.22,"teal"),
    ("犹大",34.98,31.42,.32,.22,"gold"),("西缅",34.72,31.17,.2,.12,"orange"),("便雅悯",35.30,31.84,.13,.07,"pink"),
    ("但（原分地）",34.88,31.92,.13,.1,"purple"),("以法莲",35.18,32.10,.2,.09,"green"),("玛拿西（西半）",35.12,32.40,.25,.14,"green"),
    ("以萨迦",35.45,32.62,.13,.09,"blue"),("西布伦",35.25,32.76,.11,.07,"blue"),("亚设",35.18,33.02,.12,.2,"purple"),("拿弗他利",35.50,32.98,.1,.22,"orange")],
  water=[("大海",34.45,32.6)], rcap="支派范围为示意椭圆（按书13–19的大致方位），边界不精确；逃城见书20")
# 3 士师与路得
S(id="judges", title="士师时代与路得记：拯救者、迁移与回归", bbox=(34.15, 36.35, 30.95, 33.35), fine=True, fs=16,
  markers=[M("tab","他泊山","Mt Tabor",35.39,32.69,"士4–5","底波拉与巴拉克在此集结，基顺河大败西西拉。","purple",True),
    M("har","哈律泉","Spring of Harod",35.36,32.55,"士7","基甸三百人在此被拣选。","green",True),
    M("miz","基列的米斯巴","Mizpah of Gilead",35.75,32.30,"士11","耶弗他被立为首领；轻率许愿。","orange"),
    M("jer","棕树城（耶利哥）","Jericho",35.44,31.87,"士3:13","摩押王伊矶伦占据此地；以笏刺杀伊矶伦。","blue"),
    M("zor","琐拉","Zorah",34.98,31.77,"士13","参孙出生之地（但支派）。","red"),
    M("tim","亭拿","Timnah",34.91,31.78,"士14","参孙娶非利士女子。","red"),
    M("gaz","迦萨","Gaza",34.46,31.50,"士16","参孙拆毁大衮庙，与非利士人同死。","red",True),
    M("dan","但（拉亿）","Dan / Laish",35.65,33.25,"士18","但人北迁，立米迦的雕像——私设敬拜。","gray"),
    M("gib","基比亚","Gibeah",35.23,31.82,"士19–21","利未人的妾受辱，内战几乎灭绝便雅悯。","gray"),
    M("bet","伯利恒","Bethlehem",35.20,31.70,"得1–4","以利米勒一家离开饥荒；路得随拿俄米归回，嫁波阿斯。","gold",True),
    M("moa","摩押地","Moab",35.75,31.35,"得1","以利米勒寄居之地；路得的故乡。","pink")],
  routes=[("bet","moa","gray",.15),("moa","bet","gold",.15),("zor","dan","purple",-.2)],
  water=[("大海",34.45,32.6),("盐海",35.55,31.45)], rcap="灰色：以利米勒去摩押；金色：拿俄米与路得归回伯利恒；紫色：但人北迁")
# 4 撒母耳记
S(id="samuel", title="撒母耳记：约柜的旅程、扫罗与大卫", bbox=(34.25, 36.0, 31.05, 32.85), fine=True, fs=16,
  markers=[M("shl","示罗","Shiloh",35.29,32.06,"撒上1–4","撒母耳在此长大；以利家衰败。","gold"),
    M("aph","亚弗 · 以便以谢","Aphek / Ebenezer",34.93,32.10,"撒上4","以色列战败，约柜被掳。","gray"),
    M("ash","亚实突","Ashdod",34.65,31.80,"撒上5","大衮倒在约柜前。","red"),
    M("bsh","伯示麦","Beth-shemesh",34.98,31.75,"撒上6","母牛直行把约柜送回。","orange"),
    M("kj","基列耶琳","Kiriath-jearim",35.10,31.81,"撒上7; 撒下6","约柜停放约二十年，后由大卫迎往耶路撒冷。","orange"),
    M("ram","拉玛","Ramah",35.23,31.85,"撒上7–8","撒母耳的家；百姓求立王。","gold"),
    M("gib","基比亚","Gibeah of Saul",35.23,31.82,"撒上10–15","扫罗的王城。","purple"),
    M("mic","密抹","Michmash",35.28,31.87,"撒上14","约拿单攀崖突袭非利士营。","purple"),
    M("ela","以拉谷","Valley of Elah",34.97,31.68,"撒上17","大卫击杀歌利亚。","green",True),
    M("gat","迦特","Gath",34.85,31.70,"撒上21; 27","歌利亚的城；大卫两度投奔亚吉。","red"),
    M("zik","洗革拉","Ziklag",34.80,31.40,"撒上27–30","亚吉赐给大卫的城。","green"),
    M("eng","隐基底","En-gedi",35.39,31.46,"撒上24","大卫在洞中割下扫罗衣襟。","green"),
    M("glb","基利波山","Mt Gilboa",35.41,32.45,"撒上31","扫罗与约拿单阵亡。","purple",True),
    M("heb","希伯仑","Hebron",35.10,31.53,"撒下2–5","大卫作犹大王七年半。","green"),
    M("jeru","耶路撒冷","Jerusalem",35.23,31.78,"撒下5–7","大卫攻取锡安保障，迎约柜，得大卫之约。","gold",True),
    M("mah","玛哈念","Mahanaim",35.67,32.18,"撒下17","押沙龙叛乱时大卫退到此地。","blue")],
  routes=[("aph","ash","gray",.15),("ash","bsh","orange",.2),("bsh","kj","orange",-.3),("kj","jeru","gold",-.3),("heb","jeru","green",.2)],
  water=[("大海",34.45,32.5),("盐海",35.52,31.35)], rcap="约柜旅程（灰→橙→金）：亚弗→亚实突（另经迦特、以革伦）→伯示麦→基列耶琳→耶路撒冷；绿色：大卫从希伯仑到耶路撒冷")
# 5 分裂王国
S(id="divided", title="分裂王国：北国以色列与南国犹大（主前931–586）", bbox=(33.9, 37.0, 30.7, 34.0), fine=True, fs=16,
  markers=[M("jeru","耶路撒冷","Jerusalem",35.23,31.78,"南国首都","大卫王朝、圣殿所在；主前586年被巴比伦焚毁。","gold",True),
    M("she","示剑","Shechem",35.28,32.21,"王上12","罗波安在此拒绝民意，十个支派分裂。","gray"),
    M("bet","伯特利","Bethel",35.22,31.93,"王上12:29","耶罗波安所立金牛犊之一（南端）。","red",True),
    M("dan","但","Dan",35.65,33.25,"王上12:29","另一只金牛犊（北端）。","red",True),
    M("tir","得撒","Tirzah",35.35,32.29,"王上14–16","北国早期王城。","purple"),
    M("sam","撒玛利亚","Samaria",35.19,32.28,"王上16:24","暗利所建北国首都；主前722年陷落于亚述。","purple",True),
    M("car","迦密山","Mt Carmel",35.08,32.67,"王上18","以利亚与巴力先知对决：“耶和华是神！”","orange",True),
    M("jez","耶斯列","Jezreel",35.33,32.56,"王上21; 王下9","拿伯的葡萄园；耶户除灭亚哈家。","purple"),
    M("meg","米吉多","Megiddo",35.18,32.59,"王下23:29","约西亚战死于法老尼哥之手（主前609）。","gray"),
    M("lac","拉吉","Lachish",34.85,31.56,"王下18:14","西拿基立围攻（主前701），亚述宫墙浮雕所刻。","red"),
    M("dam","大马士革","Damascus",36.29,33.51,"亚兰","亚兰首都；以利沙、乃缦、哈薛的故事。","blue"),
    M("tyr","推罗","Tyre",35.20,33.27,"腓尼基","希兰为所罗门供应香柏木；耶洗别出自西顿人。","teal"),
    M("zar","撒勒法","Zarephath",35.30,33.45,"王上17","以利亚与寡妇的面和油。","orange"),
    M("rg","基列的拉末","Ramoth-gilead",35.85,32.52,"王上22","亚哈战死；耶户在此受膏。","blue")],
  regions=[("北国以色列（十支派）",35.45,32.55,.55,.45,"purple"),("南国犹大",35.05,31.5,.42,.3,"gold")],
  water=[("大海",34.3,32.8),("盐海",35.55,31.4)], rcap="两国范围为示意椭圆，边界随时代变动")
# 6 帝国与被掳归回
S(id="empires", title="古近东帝国：被掳与归回的路线（主前722–445）", bbox=(28.5, 56.0, 23.5, 39.5), fs=19,
  markers=[M("jeru","耶路撒冷","Jerusalem",35.23,31.78,"586 / 538","南国被掳与归回的中心。","gold",True),
    M("sam","撒玛利亚","Samaria",35.19,32.28,"722","北国陷落，居民被掳往亚述，外族被迁入。","purple"),
    M("nin","尼尼微","Nineveh",43.15,36.36,"612 亡","亚述首都；主前612年被巴比伦与米底攻陷。","red",True),
    M("goz","歌散（哈博河）","Gozan",40.04,36.83,"王下17:6","北国被掳者被安置之地之一。","red"),
    M("car","迦基米施","Carchemish",38.01,36.83,"605","尼布甲尼撒击败埃及，称霸西亚。","gray"),
    M("rib","利比拉","Riblah",36.55,34.45,"586","西底家在此被剜眼；巴比伦王的前线大营。","gray"),
    M("bab","巴比伦","Babylon",44.42,32.54,"605–539","南国被掳之地；主前539年被波斯古列攻取。","orange",True),
    M("nip","尼普尔（迦巴鲁河）","Nippur",45.23,32.13,"结1","以西结与被掳者住在迦巴鲁河边（附近）。","orange"),
    M("sus","书珊","Susa",48.26,32.19,"斯; 尼1","波斯王宫；以斯帖与尼希米的舞台。","green",True),
    M("ecb","亚马他（埃克巴他拿）","Ecbatana",48.52,34.80,"拉6:2","在此宫中找到古列的诏书。","green"),
    M("per","波斯波利斯","Persepolis",52.89,29.93,"大流士起","波斯礼仪首都。","green"),
    M("mem","孟斐斯","Memphis",31.25,29.85,"埃及","下埃及首都；约西亚之死与埃及势力（法老尼哥）。","blue"),
    M("dam","大马士革","Damascus",36.29,33.51,"732","亚述攻陷亚兰。","blue")],
  routes=[("sam","goz","red",-.12),("jeru","bab","orange",.34),("bab","jeru","gold",-.12),("sus","jeru","green",.18)],
  regions=[("亚述",43.0,36.0,2.2,1.4,"red"),("巴比伦尼亚",45.2,31.6,2.0,1.4,"orange"),("米底",49.5,35.6,2.6,1.6,"teal"),("波斯（帕尔斯）",53.0,29.8,2.4,1.6,"green"),("埃及",31.0,27.5,2.2,2.6,"blue")],
  water=[("大海（地中海）",31.5,33.6),("波斯湾",51.2,27.4),("红海",36.0,24.8)],
  rcap="红：北国被掳往亚述（722）；橙：南国被掳往巴比伦（605、597、586，沿肥沃月湾北绕）；金：所罗巴伯（538）与以斯拉（458）归回；绿：尼希米从书珊回耶路撒冷（445）。古代波斯湾海岸线比今日更靠西北")
# 7 波斯帝国（以斯帖）
S(id="persia", title="以斯帖记的世界：“从印度直到古实”的波斯帝国（斯1:1）", bbox=(22.0, 74.0, 12.0, 44.5), fs=21,
  markers=[M("sus","书珊城堡","Susa",48.26,32.19,"斯1–10","亚哈随鲁（薛西一世）的冬宫；普珥节的起源。","green",True),
    M("per","波斯波利斯","Persepolis",52.89,29.93,"礼仪首都","大流士与薛西建造的宫殿群。","green"),
    M("ecb","埃克巴他拿","Ecbatana",48.52,34.80,"夏宫","米底旧都。","teal"),
    M("bab","巴比伦","Babylon",44.42,32.54,"省会","许多犹太人仍留在此地。","orange"),
    M("sar","撒狄","Sardis",28.04,38.49,"西端","吕底亚省会；薛西远征希腊的集结地（主前480）。","purple"),
    M("jeru","耶路撒冷","Jerusalem",35.23,31.78,"河西省","重建后的圣殿（主前516）所在。","gold",True),
    M("mem","孟斐斯","Memphis",31.25,29.85,"埃及省","波斯治下的埃及。","blue")],
  regions=[("印度（印度河流域）",69.5,27.0,3.2,4.0,"pink"),("古实（努比亚）",32.5,18.5,3.0,3.5,"orange")],
  water=[("地中海",19.0,35.0),("波斯湾",51.5,26.8),("阿拉伯海",63.0,20.0)],
  rcap="斯1:1 一百二十七省；粉色与橙色示意帝国的东西（南）两端")
# 8 陆桥与两条大道
S(id="landbridge", title="迦南陆桥：沿海大道（Via Maris）与君王大道", bbox=(29.5, 45.5, 27.5, 37.5), fs=18,
  markers=[M("mem","孟斐斯","Memphis",31.25,29.85,"埃及","下埃及的中心；出埃及与后期法老势力的参照点。","blue"),
    M("gaz","迦萨","Gaza",34.46,31.50,"沿海南门","非利士五城之南；沿海大道由此北上。","red"),
    M("meg","米吉多","Megiddo",35.18,32.59,"关隘","沿海大道进入耶斯列谷的咽喉；约西亚战死于此。","orange",True),
    M("haz","夏琐","Hazor",35.57,33.02,"北关","北部要冲，控制通往大马士革与美索不达米亚的道路。","orange"),
    M("tyr","推罗","Tyre",35.20,33.27,"腓尼基","香柏木与紫色染料；海上贸易枢纽。","teal"),
    M("dam","大马士革","Damascus",36.29,33.51,"亚兰","内陆商路枢纽；君王大道与美索不达米亚相连。","blue",True),
    M("jeru","耶路撒冷","Jerusalem",35.23,31.78,"山地心脏","不在国际大道上，却是神立名的地方。","gold",True),
    M("rbt","拉巴（亚扪）","Rabbah",35.93,31.95,"君王大道","亚扪都城；大道沿外约旦北上。","purple"),
    M("bos","波斯拉（以东）","Bozrah",35.73,30.74,"君王大道南","以东要邑。","purple"),
    M("car","迦基米施","Carchemish",38.01,36.83,"幼发拉底","埃及与巴比伦争霸之地（605）。","gray")],
  lines=[("沿海大道（Via Maris）",[(32.3,31.0),(34.46,31.50),(34.9,32.2),(35.18,32.59),(35.57,33.02),(36.29,33.51)],"green"),
         ("君王大道",[(35.73,30.74),(35.75,31.35),(35.93,31.95),(36.2,32.8),(36.29,33.51),(38.01,36.83)],"purple")],
  water=[("地中海",32.6,33.2),("红海",34.5,28.6)],
  rcap="绿虚线：沿海大道（国际商路，非利士与米吉多）；紫虚线：君王大道（外约旦，通往大马士革与两河流域）。耶路撒冷偏在中央山地，不在两条干道上")
# 9 犹大心脏
S(id="heartland", title="犹大山地心脏：圣殿、京城与四周关隘", bbox=(34.55, 35.70, 31.25, 32.25), fine=True, fs=17,
  markers=[M("jeru","耶路撒冷（圣殿）","Jerusalem",35.23,31.78,"撒下5; 王上8","大卫攻取锡安，所罗门建殿；主前586年被焚，516年第二圣殿完工。","gold",True),
    M("bet","伯利恒","Bethlehem",35.20,31.70,"得4; 撒上16","大卫与路得的城，弥赛亚将出生之地。","gold"),
    M("heb","希伯仑","Hebron",35.10,31.53,"撒下2","大卫作犹大王七年半；列祖坟墓所在。","green"),
    M("gib","基遍","Gibeon",35.18,31.85,"书10; 王上3","日头停留；所罗门在此求智慧。","blue"),
    M("gbs","基比亚","Gibeah of Saul",35.23,31.82,"撒上10–15","扫罗的王城。","purple"),
    M("ram","拉玛","Ramah",35.23,31.85,"撒上7–8","撒母耳之家；百姓在此求王。","orange"),
    M("miz","米斯巴","Mizpah",35.23,31.89,"撒上7; 王下25","撒母耳招聚以色列；被掳后省长基大利驻此。","orange"),
    M("betl","伯特利","Bethel",35.22,31.93,"王上12:29","北国金牛犊南端——距圣殿仅十余公里。","red"),
    M("jer","耶利哥","Jericho",35.44,31.87,"书6","裂谷中的棕树城，进入山地的东门。","teal"),
    M("lac","拉吉","Lachish",34.85,31.56,"王下18","西南关隘；亚述与巴比伦都先攻此处再逼京城。","red",True),
    M("bsh","伯示麦","Beth-shemesh",34.98,31.75,"撒上6","示非拉的门口；约柜由此回来。","blue"),
    M("ela","以拉谷","Valley of Elah",34.97,31.68,"撒上17","大卫击杀歌利亚——山地与沿海之间的谷口。","green")],
  water=[("盐海",35.48,31.40)],
  rcap="放大犹大山地：圣殿在海拔约750米的山梁上；西有示非拉谷口（以拉、拉吉），东有下到耶利哥的陡坡")
# 11 五条纵带
S(id="zones", title="迦南五条纵带：沿海平原 → 示非拉 → 中央山地 → 裂谷 → 外约旦", bbox=(34.15, 36.45, 30.85, 33.35), fine=True, fs=16,
  markers=[M("gaz","迦萨（沿海）","Gaza",34.46,31.50,"非利士","沿海平原南门；国际大道由此北上。","red"),
    M("asd","亚实突","Ashdod",34.65,31.80,"非利士","五城之一；约柜曾停于此。","red"),
    M("ela","以拉谷（示非拉）","Valley of Elah",34.97,31.68,"缓冲带","山地与沿海之间的谷口；大卫与歌利亚。","orange",True),
    M("lac","拉吉","Lachish",34.85,31.56,"示非拉关隘","犹大西南门；亚述与巴比伦都先攻此处。","orange"),
    M("jeru","耶路撒冷（中央山地）","Jerusalem",35.23,31.78,"心脏","海拔约750米；圣殿所在，不在国际大道上。","gold",True),
    M("she","示剑","Shechem",35.28,32.21,"以法莲山地","立约与分裂都发生在此地。","gold"),
    M("jer","耶利哥（裂谷）","Jericho",35.44,31.87,"约旦河谷","地表最低带的东门；过河后第一座城。","teal",True),
    M("dsea","盐海","Dead Sea",35.50,31.50,"裂谷","约 −430 米，地表最低。","teal"),
    M("moa","摩押（外约旦）","Moab",35.75,31.35,"高原","路得的故乡；君王大道经过。","purple"),
    M("rbt","拉巴（亚扪）","Rabbah",35.93,31.95,"君王大道","外约旦北段要邑。","purple"),
    M("meg","米吉多","Megiddo",35.18,32.59,"沿海北口","沿海大道进入耶斯列谷的咽喉。","green",True)],
  regions=[("沿海平原",34.70,32.10,.18,.7,"green"),("示非拉",34.95,31.70,.14,.28,"orange"),("中央山地",35.22,31.95,.16,.55,"gold"),
           ("约旦河谷",35.50,31.90,.10,.7,"teal"),("外约旦高原",35.90,31.80,.22,.7,"purple")],
  water=[("大海",34.40,32.55),("盐海",35.52,31.40)],
  rcap="五条南北向地带从西到东并列：沿海（国际大道、非利士）→ 示非拉（谷口战场）→ 中央山地（以色列的心脏）→ 裂谷（耶利哥、盐海）→ 外约旦（君王大道）。色块为示意范围")

# 10 文化区域
S(id="culture", title="古近东文化区域：历史书的列国舞台", bbox=(28.5, 56.0, 23.5, 39.5), fs=19,
  markers=[M("mem","埃及（孟斐斯）","Egypt",31.25,29.85,"文明古国","尼罗河灌溉、法老王权、多神庙宇；以色列在此为奴，后又常向埃及求援。","blue",True),
    M("gaz","非利士（五城）","Philistia",34.6,31.7,"海上民族","铁器优势、大衮崇拜；士师至大卫时期的主要敌人。","red"),
    M("tyr","腓尼基（推罗、西顿）","Phoenicia",35.20,33.27,"航海商民","字母、紫色染料、香柏木；耶洗别把巴力崇拜带进北国。","teal"),
    M("can","迦南（山地）","Canaan",35.2,31.9,"应许之地","巴力与亚舍拉的丰饶崇拜；宗主条约文化；城邦林立。","gold",True),
    M("dam","亚兰（大马士革）","Aram",36.29,33.51,"内陆商国","亚兰文后来成为帝国行政语言；与北国时战时和。","purple"),
    M("nin","亚述（尼尼微）","Assyria",43.15,36.36,"军事帝国","残暴、迁民政策、楔形文字年鉴；灭北国的工具。","red",True),
    M("bab","巴比伦","Babylonia",44.42,32.54,"两河心脏","塔庙、星象、法典传统；灭犹大、焚圣殿。","orange",True),
    M("sus","埃兰 / 波斯（书珊）","Elam / Persia",48.26,32.19,"高原帝国","古列允许民族归乡、恢复神庙；驿站与“不可更改的法令”。","green",True),
    M("them","摩押 / 亚扪 / 以东","Transjordan",35.8,31.3,"亲属之邦","罗得与以扫的后裔；时为亲戚、时为仇敌（路得来自摩押）。","pink")],
  regions=[("埃及",31.0,27.5,2.2,2.6,"blue"),("迦南",35.3,32.0,.9,.9,"gold"),("亚述",43.0,36.0,2.2,1.4,"red"),("巴比伦尼亚",45.2,31.6,2.0,1.4,"orange"),("波斯（帕尔斯）",53.0,29.8,2.4,1.6,"green"),("米底",49.5,35.6,2.6,1.6,"teal")],
  water=[("地中海",31.5,33.6),("波斯湾",51.2,27.4),("红海",36.0,24.8)],
  rcap="颜色区块为文化圈示意，不是现代国界。读历史书时先问：这一章的对头属于哪一个文化圈，他们的神、王权与战争观是什么")

# 12 路得记
S(id="ruth", title="路得记：伯利恒 ↔ 摩押地的迁移与恩典归回（得1–4）", bbox=(34.60, 36.20, 31.05, 32.05), fine=True, fs=16,
  markers=[M("bet","伯利恒（“粮食之家”）","Bethlehem",35.20,31.70,"得1:1; 4:11","以利米勒故乡、波阿斯田间与城门口赎买之地；大卫与基督的诞生地。","gold",True),
    M("moab","摩押地（东岸高原）","Moab",35.78,31.38,"得1:1–6","死海东岸；以利米勒逃荒寄居十年，路得在此归信“你的百姓就是我的百姓”。","orange",True),
    M("jeru","耶路撒冷","Jerusalem",35.23,31.78,"北邻","距伯利恒北约 9 公里，后来成为大卫之城。","blue"),
    M("heb","希伯仑","Hebron",35.10,31.53,"犹大山地","犹大南方重镇，与伯利恒同属中央山地。","green"),
    M("jer","耶利哥渡口","Jericho Ford",35.50,31.85,"过河路线","从摩押北上绕死海北端渡约旦河回犹大地的通行路线。","teal")],
  routes=[("bet","jer","orange",.12),("jer","moab","orange",.1),("moab","jer","green",-.15),("jer","bet","green",-.12)],
  water=[("盐海（死海）",35.50,31.52)], rcap="橙线示意饥荒迁往摩押，绿线示意拿俄米与路得于收割大麦时归回伯利恒")
# 13 历代志（圣殿与犹大）
S(id="chronicles", title="历代志视角：以耶路撒冷圣殿为中心的犹大与全以色列", bbox=(34.35, 35.85, 31.05, 32.20), fine=True, fs=16,
  markers=[M("jeru","耶路撒冷 · 摩利亚山圣殿","Jerusalem / Mt Moriah",35.23,31.78,"代上21; 代下3","阿珥楠禾场买地筑坛，所罗门在此建殿；历代志全书的属灵心脏。","gold",True),
    M("gib","基遍（会幕与铜祭坛）","Gibeon",35.18,31.85,"代上16:39; 代下1","大卫移约柜前，摩西所造的会幕与铜祭坛仍在此处。","blue"),
    M("kir","基列耶琳","Kiriath-jearim",35.11,31.80,"代上13","大卫迎回约柜的起点。","teal"),
    M("bet","伯利恒","Bethlehem",35.20,31.70,"代上11:17","大卫故乡；罗波安修筑的犹大坚固城之一（代下11:6）。","green"),
    M("heb","希伯仑","Hebron",35.10,31.53,"代上11:1–3","全以色列来膏大卫作王之地。","purple"),
    M("lac","拉吉","Lachish",34.85,31.56,"代下11:9; 32:9","示非拉重镇，犹大防卫西面的关键堡垒。","orange"),
    M("azk","亚西加","Azekah",34.93,31.70,"代下11:9","守卫以拉谷通道的坚固城。","orange"),
    M("bsh","别是巴","Beersheba",34.79,31.25,"代上21:2","传统南界（“从但到别是巴”）。","gray")],
  routes=[("kir","jeru","gold",.18),("heb","jeru","purple",-.15),("lac","jeru","orange",.12)],
  water=[("大海",34.48,31.95),("盐海",35.50,31.50)], rcap="历代志聚焦大卫圣约、利未敬拜与耶路撒冷圣殿，向归回百姓重申“神仍与圣殿和余民同在”")
# 14 尼希米记周边与犹大修墙诸城
S(id="nehemiah", title="尼希米记：耶路撒冷重建与四周仇敌及同工城邑（尼2–6）", bbox=(34.50, 36.10, 31.30, 32.35), fine=True, fs=16,
  markers=[M("jeru","耶路撒冷（52天重建城墙）","Jerusalem",35.23,31.78,"尼2–6","尼希米率百姓“一手做工，一手拿兵器”，五十二天修完城墙。","gold",True),
    M("sam","撒玛利亚（参巴拉）","Samaria",35.19,32.28,"北面仇敌","和伦人参巴拉的势力中心，屡次讥笑并图谋阻挠修墙。","red",True),
    M("rab","亚扪（多比雅）","Ammon / Rabbah",35.93,31.95,"东面仇敌","为奴的亚扪人多比雅，从河东与城内贵族勾结破坏。","red"),
    M("ash","亚实突（西面仇敌）","Ashdod",34.65,31.79,"尼4:7","沿海非利士旧城，与参巴拉联合威胁耶路撒冷西侧。","red"),
    M("miz","米斯巴","Mizpah",35.22,31.89,"尼3:7,19","参与分段修墙的便雅悯重镇。","green"),
    M("jer","耶利哥","Jericho",35.44,31.87,"尼3:2","耶利哥人紧接祭司之后修造城墙。","green"),
    M("tek","提哥亚","Tekoa",35.21,31.64,"尼3:5,27","提哥亚百姓热心修造两段（虽其贵族不肯肩负重担）。","teal"),
    M("kei","基伊拉","Keilah",35.01,31.61,"尼3:17–18","管理基伊拉一半的两位首领带队修墙。","teal")],
  routes=[("sam","jeru","red",.15),("rab","jeru","red",-.12),("ash","jeru","red",.1),("tek","jeru","green",.1),("jer","jeru","green",-.1)],
  water=[("盐海",35.50,31.50)], rcap="红线示意北、东、西三面仇敌施压（南面另有阿拉伯人基善）；绿线示意犹大诸城百姓前来同工修墙")

def build(outdir, ver):
    os.makedirs(outdir, exist_ok=True); out = {}
    for k, sp in SPECS.items():
        W = 1000 if sp["bbox"][1]-sp["bbox"][0] < 10 else 1200
        svg, w, h, hs = rmap.real_svg(sp, W)
        # 动态：路线虚线流动（SVG 内 CSS；尊重减少动态）
        # 静态 <img> 中的 SVG 动画无法在滚出视口时暂停，故不写入动画样式
        open(os.path.join(outdir, k + ".svg"), "w").write(svg)
        import scenes as _scenes, re as _re
        csvg = _scenes.concept(sp, 1040)
        if "xmlns=" not in csvg[:280]:
            csvg = _re.sub(r"<svg\b", '<svg xmlns="http://www.w3.org/2000/svg"', csvg, count=1)
        open(os.path.join(outdir, k + "-c.svg"), "w", encoding="utf-8").write(csvg)
        out[k] = (sp, w, h, hs)
    return out
def _base_of(sp):
    lo0, lo1, la0, la1 = sp["bbox"]
    return "ane" if (lo1-lo0) > 8 or (la1-la0) > 6 else "levant"
_NOTES_ON = False
def reset_notes():
    global _NOTES_ON; _NOTES_ON = False
MAP_SRC = """<p>地图方法：概念示意图按真实经纬度投影，配情景装饰与动画路线，完全离线。真实地形图使用公有领域 Natural Earth 数据，由本站预绘为静态 SVG，无瓦片、无 CDN；地点为通行历史地理认定（部分为“约”），路线为示意方向。实时图层提供多种无需密钥的瓦片源（OpenStreetMap、OSM 德/法、HOT、CyclOSM、CARTO、Esri 卫星/地形/街道/自然/晕渲/浅灰/国家地理、OpenTopoMap 等），失败或超时自动切换，全部失败则保留离线矢量底图。Leaflet 自托管，仅在点击后加载，以免滚动卡顿。</p>"""
def html(k, built, ver):

    import json, scenes, re
    sp, w, h, hs = built[k]
    t = H.escape(sp["title"])
    concept = scenes.concept(sp, 1040)
    vm=re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', concept)
    cw, ch = (vm.group(1), vm.group(2)) if vm else ("1040","700")
    hsb = "".join(f'<button class="hs" style="left:{x:.2f}%;top:{y:.2f}%" data-i="{i}" aria-label="{i+1} {H.escape(m["n"])}"></button>' for i, (m, (x, y)) in enumerate(hs))
    li = "".join(f'<li data-i="{i}" tabindex="0" style="--c:{PAL[m.get("c","blue")]};--t:{ink(PAL[m.get("c","blue")])}"><b>{i+1}</b><span><strong>{H.escape(m["n"])}</strong> <i>{H.escape(m["en"])}</i> · <em>{H.escape(m["y"])}</em>：{H.escape(m["t"])}</span></li>' for i, m in enumerate(sp["markers"]))
    places = [dict(k=m["k"], n=m["n"], i=str(i+1), lat=m["ll"][1], lng=m["ll"][0], w=m["y"], d=m["t"], c=PAL[m.get("c","blue")], en=m.get("en","")) for i,m in enumerate(sp["markers"])]
    routes = [dict(a=a, b=b, k=c, bend=(rest[0] if rest else .18)) for a,b,c,*rest in sp.get("routes",())]
    data = json.dumps(dict(id=k, title=sp["title"], base=_base_of(sp), places=places, routes=routes, bbox=sp["bbox"]), ensure_ascii=False)
    cap = H.escape(sp.get("rcap",""))
    global _NOTES_ON
    if not _NOTES_ON:
        import lib as _lib
        _lib.add_note(MAP_SRC); _NOTES_ON = True
    return (f'<figure class="mapbox reveal" id="map-{k}" data-map="{k}">'
            f'<div class="mb-h"><div class="mb-t">🗺️ {t}</div>'
            f'<div class="mtabs" role="tablist" aria-label="地图视图">'
            f'<button type="button" class="on" role="tab" aria-selected="true" data-v="c">🎨 概念示意图</button>'
            f'<button type="button" role="tab" aria-selected="false" data-v="g">🗺️ 真实地形图（离线）</button>'
            f'<button type="button" role="tab" aria-selected="false" data-v="l">📡 实时地图 · 多源瓦片</button>'
            f'<button type="button" class="mplay">▶ 按地点播放</button></div></div>'
            f'<div class="mview mv-c on"><div class="cmap cmap-static" data-src="assets/maps/{k}-c.svg?v={ver}"><img src="assets/maps/{k}-c.svg?v={ver}" width="{cw}" height="{ch}" loading="lazy" decoding="async" alt="{t}（概念示意图）"><button type="button" class="ib cmap-play">▶ 播放路线动画</button></div>'
            f'<p class="map-note">点按列表或编号查看各地；箭头为示意方向。</p></div>'
            f'<div class="mview mv-g"><div class="gmap-inner"><div class="gm-bar"><span>离线地形底图</span><span class="gm-z"><button type="button" data-z="-1" aria-label="缩小">－</button><button type="button" data-z="0" aria-label="复位">⟲</button><button type="button" data-z="1" aria-label="放大">＋</button></span></div>'
            f'<div class="gm-view"><div class="gm-in" style="aspect-ratio:{w}/{h}"><img src="assets/maps/{k}.svg?v={ver}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{t}">{hsb}</div></div></div>'
            f'<p class="map-note">{cap}</p></div>'
            f'<div class="mview mv-l"><div class="lmap" data-idle role="application" aria-label="{t} 交互地图"><div class="map-arm"><button type="button" class="ib" data-arm>📡 加载实时地图（多源瓦片，失败自动切换）</button><p>概念示意图与离线地形图已可离线使用。实时瓦片只在点击后加载，以免滚动时卡顿。</p></div></div>'
            f'<p class="map-note">点按后加载瓦片；失败自动切换，全部失败则保留离线底图。</p></div>'
            f'<div class="minfo">点按编号或下方列表，查看该地在历史书中的意义。</div>'
            f'<ol class="gm-leg">{li}</ol>'
            f'<script type="application/json" class="mdata">{data}</script></figure>')
