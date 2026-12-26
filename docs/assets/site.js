/* v6.1 phone scroll bridge: on phones (<=760px) <body> is the scroll container (it ends above the dock zone).
   Forward body scroll events to window listeners and route window/root scroll APIs to body, so TOC jumps, progress, dock auto-hide keep working. */
(function(){
  var mq=window.matchMedia('(max-width:760px)');
  function bs(){return mq.matches && !!document.body;}
  window.__bodyScroll=bs;
  function bind(){ if(!document.body) return;
    document.body.addEventListener('scroll',function(){ if(bs()) window.dispatchEvent(new Event('scroll')); },{passive:true});
    document.body.addEventListener('scrollend',function(){ if(bs()) window.dispatchEvent(new Event('scrollend')); });
  }
  if(document.body) bind(); else document.addEventListener('DOMContentLoaded',bind);
  var nTo=window.scrollTo.bind(window), nBy=window.scrollBy.bind(window);
  function norm(a){var o={}; if(a.top!=null)o.top=a.top; if(a.left!=null)o.left=a.left; if(a.behavior)o.behavior=a.behavior; return o;}
  window.scrollTo=function(a,b){ if(bs()){ if(a&&typeof a==='object'){document.body.scrollTo(norm(a));} else {document.body.scrollTo(a||0,b||0);} return;} return nTo.apply(null,arguments); };
  window.scroll=window.scrollTo;
  window.scrollBy=function(a,b){ if(bs()){ if(a&&typeof a==='object'){document.body.scrollBy(norm(a));} else {document.body.scrollBy(a||0,b||0);} return;} return nBy.apply(null,arguments); };
  try{
    var wy=Object.getOwnPropertyDescriptor(window,'scrollY')||Object.getOwnPropertyDescriptor(Window.prototype,'scrollY');
    if(wy&&wy.get){Object.defineProperty(window,'scrollY',{configurable:true,get:function(){return bs()?document.body.scrollTop:wy.get.call(window);}});}
    var wp=Object.getOwnPropertyDescriptor(window,'pageYOffset')||Object.getOwnPropertyDescriptor(Window.prototype,'pageYOffset');
    if(wp&&wp.get){Object.defineProperty(window,'pageYOffset',{configurable:true,get:function(){return bs()?document.body.scrollTop:wp.get.call(window);}});}
    var ep=Object.getOwnPropertyDescriptor(Element.prototype,'scrollTop');
    Object.defineProperty(document.documentElement,'scrollTop',{configurable:true,get:function(){return bs()?document.body.scrollTop:ep.get.call(this);},set:function(v){ if(bs()) document.body.scrollTop=v; else ep.set.call(this,v); }});
    var sh=Object.getOwnPropertyDescriptor(Element.prototype,'scrollHeight');
    Object.defineProperty(document.documentElement,'scrollHeight',{configurable:true,get:function(){return bs()?document.body.scrollHeight:sh.get.call(this);}});
  }catch(e){}
})();
(function(){
var d=document,h=d.documentElement,LS=window.localStorage;
function g(k){try{return LS.getItem(k)}catch(e){return null}}function s(k,v){try{LS.setItem(k,v)}catch(e){}}
var wide=function(){return window.matchMedia('(min-width:1100px)').matches};
// ----- 3-level TOC: toggle, fold memory, resize, filter -----
var tb=d.getElementById('tocBtn');
if(tb)tb.addEventListener('click',function(){if(wide()){h.classList.toggle('toc-off');s('otb.toc',h.classList.contains('toc-off')?'off':'on')}else h.classList.toggle('toc-open')});
var sc=d.querySelector('.scrim');if(sc)sc.addEventListener('click',function(){h.classList.remove('toc-open')});
d.querySelectorAll('.toc a').forEach(function(a){a.addEventListener('click',function(){if(!wide())h.classList.remove('toc-open')})});
var foldKey='otb.tocfold.'+(location.pathname.split('/').pop()||'index.html');
function readFold(){try{return JSON.parse(g(foldKey)||'{}')}catch(e){return {}}}
function saveFold(){var o={};d.querySelectorAll('.toc li.has').forEach(function(li){o[li.getAttribute('data-id')||'']=li.classList.contains('closed')});s(foldKey,JSON.stringify(o))}
(function restoreFold(){
  var o=readFold();
  d.querySelectorAll('.toc li.has').forEach(function(li){
    var id=li.getAttribute('data-id');
    if(o[id]){li.classList.add('closed');var b=li.querySelector(':scope > .grp .tg');if(b)b.setAttribute('aria-expanded','false')}
  });
})();
d.querySelectorAll('.toc .tg').forEach(function(b){b.addEventListener('click',function(){var li=b.closest('li');li.classList.toggle('closed');b.setAttribute('aria-expanded',!li.classList.contains('closed'));saveFold()})});
var ex=d.getElementById('tocAll');if(ex)ex.addEventListener('click',function(){var c=d.querySelectorAll('.toc li.has.closed').length;var close=!c;d.querySelectorAll('.toc li.has').forEach(function(li){li.classList.toggle('closed',close);var b=li.querySelector(':scope > .grp .tg');if(b)b.setAttribute('aria-expanded',!close)});saveFold()});
var ti=d.getElementById('tocQ');if(ti)ti.addEventListener('input',function(){var q=ti.value.trim();d.querySelectorAll('.toc li').forEach(function(li){var show=!q||(li.textContent||'').indexOf(q)>=0;li.style.display=show?'':'none';if(q&&show){li.classList.remove('closed');var b=li.querySelector(':scope > .grp .tg');if(b)b.setAttribute('aria-expanded','true')}})});
function clampToc(w){
  var min=220, max=Math.min(640, Math.floor(innerWidth*(wide()?0.7:0.92)));
  return Math.max(min, Math.min(max, Math.round(w)));
}
function applyTocW(w){w=clampToc(w);h.style.setProperty('--tocw',w+'px');var r=d.getElementById('tocResize');if(r){r.setAttribute('aria-valuenow',w);r.setAttribute('aria-valuemin',220);r.setAttribute('aria-valuemax',640)}return w}
applyTocW(parseInt(getComputedStyle(h).getPropertyValue('--tocw'),10)||320);
(function tocResize(){
  var handle=d.getElementById('tocResize'), panel=d.getElementById('tocPanel');
  if(!handle||!panel)return;
  var dragging=false, startX=0, startW=0;
  function widthNow(){return panel.getBoundingClientRect().width}
  function down(ev){
    if(ev.pointerType==='mouse'&&ev.button!==0)return;
    ev.preventDefault();
    dragging=true; startX=ev.clientX; startW=widthNow();
    h.classList.add('toc-drag');
    try{handle.setPointerCapture(ev.pointerId)}catch(e){}
  }
  function move(ev){if(!dragging)return;ev.preventDefault();applyTocW(startW+(ev.clientX-startX))}
  function up(ev){
    if(!dragging)return;dragging=false;h.classList.remove('toc-drag');
    s('otb.tocw', String(clampToc(widthNow())));
    try{handle.releasePointerCapture(ev.pointerId)}catch(e){}
  }
  handle.addEventListener('pointerdown',down);
  handle.addEventListener('pointermove',move);
  handle.addEventListener('pointerup',up);
  handle.addEventListener('pointercancel',up);
  handle.addEventListener('keydown',function(e){
    var w=widthNow();
    if(e.key==='ArrowLeft'){e.preventDefault();s('otb.tocw',String(applyTocW(w-24)))}
    if(e.key==='ArrowRight'){e.preventDefault();s('otb.tocw',String(applyTocW(w+24)))}
    if(e.key==='Home'){e.preventDefault();s('otb.tocw',String(applyTocW(220)))}
    if(e.key==='End'){e.preventDefault();s('otb.tocw',String(applyTocW(640)))}
  });
})();
// theme (dock + legacy button)
function markTh(){var t=h.getAttribute('data-theme')||'night';if(t==='paper')t='dawn';
  d.querySelectorAll('.dock-th').forEach(function(b){b.classList.toggle('on',b.getAttribute('data-theme')===t)});}
d.querySelectorAll('.dock-th').forEach(function(b){b.addEventListener('click',function(){var t=b.getAttribute('data-theme');h.setAttribute('data-theme',t);s('otb.theme',t);markTh()})});
var th=d.getElementById('thBtn');if(th)th.addEventListener('click',function(){var n=h.getAttribute('data-theme')==='night'?'dawn':'night';h.setAttribute('data-theme',n);s('otb.theme',n);markTh()});
markTh();
// progress
var pr=d.querySelector('.prog'),tick=false;
var cssProg=false;try{cssProg=CSS.supports('animation-timeline','scroll()')}catch(e){}
function onS(){if(tick)return;tick=true;requestAnimationFrame(function(){var m=h.scrollHeight-h.clientHeight;pr.style.transform='scaleX('+(m>0?h.scrollTop/m:0)+')';tick=false})}
if(pr&&!cssProg){window.addEventListener('scroll',onS,{passive:true});onS()}
// scrollspy
var links={};d.querySelectorAll('.toc a[href^="#"]').forEach(function(a){links[a.getAttribute('href').slice(1)]=a});
function openAncestors(a){
  var li=a.closest('li');
  while(li){
    if(li.classList.contains('has')&&li.classList.contains('closed')){
      li.classList.remove('closed');
      var b=li.querySelector(':scope > .grp .tg');if(b)b.setAttribute('aria-expanded','true');
    }
    var ol=li.parentElement;li=ol?ol.closest('li'):null;
  }
}
var tocBusy=0,tocPanel=d.getElementById('tocPanel');
if(tocPanel)tocPanel.addEventListener('pointerdown',function(){tocBusy=Date.now()},{passive:true});
function focusBranch(a){
  if(!a)return;
  openAncestors(a);
  var root=d.getElementById('tocRoot')||d.querySelector('.toc-l1');
  var l1=a.closest('ol.toc-l1 > li');
  if(!l1||!root){
    try{if(a.scrollIntoViewIfNeeded)a.scrollIntoViewIfNeeded(false);else a.scrollIntoView({block:'nearest'})}catch(e){}
    return;
  }
  if(Date.now()-tocBusy>1200){
    root.querySelectorAll(':scope > li.has').forEach(function(x){
      if(x!==l1){x.classList.add('closed');var b=x.querySelector(':scope > .grp .tg');if(b)b.setAttribute('aria-expanded','false')}
    });
    l1.classList.remove('closed');
    l1.querySelectorAll('li.has').forEach(function(x){x.classList.remove('closed');var b=x.querySelector(':scope > .grp .tg');if(b)b.setAttribute('aria-expanded','true')});
    var tg=l1.querySelector(':scope > .grp .tg');if(tg)tg.setAttribute('aria-expanded','true');
    if(root.firstElementChild!==l1)root.insertBefore(l1, root.firstElementChild);
  }
  var sc=d.querySelector('.toc-scroll');
  if(sc){var top=l1.offsetTop-8;if(Math.abs(sc.scrollTop-top)>8)sc.scrollTop=top}
}
var spyIO=null,revealIO=null,cur=null;
if('IntersectionObserver' in window){
 spyIO=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var a=links[e.target.id];if(a&&a!==cur){if(cur)cur.classList.remove('on');a.classList.add('on');cur=a;focusBranch(a)}}})},{rootMargin:'-70px 0px -70% 0px'});
 d.querySelectorAll('main h2[id],main h3[id],main h4[id]').forEach(function(x){spyIO.observe(x)});
 if(!window.matchMedia('(prefers-reduced-motion:reduce)').matches){
  revealIO=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');revealIO.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
  d.querySelectorAll('.reveal').forEach(function(x){revealIO.observe(x)});
 } else d.querySelectorAll('.reveal').forEach(function(x){x.classList.add('in')});
} else d.querySelectorAll('.reveal').forEach(function(x){x.classList.add('in')});
window.__otbSpy=function(root){
  if(!root)return;
  if(spyIO)root.querySelectorAll('h2[id],h3[id],h4[id]').forEach(function(x){spyIO.observe(x)});
  if(revealIO)root.querySelectorAll('.reveal').forEach(function(x){revealIO.observe(x)});
  else root.querySelectorAll('.reveal').forEach(function(x){x.classList.add('in')});
};
// story stepper
d.querySelectorAll('.story').forEach(function(st){var ss=st.querySelectorAll('.st'),ds=st.querySelectorAll('.dot'),i=0,tm=null;
 function go(n){i=(n+ss.length)%ss.length;ss.forEach(function(x,j){x.classList.toggle('on',j===i)});ds.forEach(function(x,j){x.classList.toggle('on',j===i)})}
 ds.forEach(function(b,j){b.addEventListener('click',function(){stop();go(j)})});
 var pv=st.querySelector('[data-a=p]'),nx=st.querySelector('[data-a=n]'),pl=st.querySelector('[data-a=play]');
 function stop(){if(tm){clearInterval(tm);tm=null;if(pl)pl.textContent='▶ 自动播放'}}
 if(pv)pv.addEventListener('click',function(){stop();go(i-1)});if(nx)nx.addEventListener('click',function(){stop();go(i+1)});
 if(pl)pl.addEventListener('click',function(){if(tm){stop();return}pl.textContent='⏸ 暂停';tm=setInterval(function(){go(i+1)},4200)});go(0)});
// maps
d.querySelectorAll('.gmap').forEach(function(m){var inn=m.querySelector('.gm-in'),z=1,hs=m.querySelectorAll('.hs'),li=m.querySelectorAll('.gm-leg li');
 m.querySelectorAll('.gm-z button').forEach(function(b){b.addEventListener('click',function(){var k=+b.getAttribute('data-z');z=k===0?1:Math.max(1,Math.min(3,z+k*.5));inn.style.width=(z*100)+'%'})});
 function on(i,scroll){hs.forEach(function(x,j){x.classList.toggle('on',j==i)});li.forEach(function(x,j){x.classList.toggle('on',j==i)});
  if(scroll==='map'&&hs[i]){var v=m.querySelector('.gm-view'),r=hs[i];v.scrollTo({left:r.offsetLeft-v.clientWidth/2,top:r.offsetTop-v.clientHeight/2,behavior:'smooth'})}
  if(scroll==='leg'&&li[i]&&li[i].scrollIntoView){var p=li[i].parentElement;if(p.scrollHeight>p.clientHeight)p.scrollTop=li[i].offsetTop-p.offsetTop-40}}
 hs.forEach(function(b){b.addEventListener('click',function(){on(b.getAttribute('data-i'),'leg')})});
 li.forEach(function(x){function f(){on(x.getAttribute('data-i'),'map')}x.addEventListener('click',f);x.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();f()}})})});
// flip cards
d.querySelectorAll('.flip').forEach(function(f){f.setAttribute('tabindex','0');function t(){f.classList.toggle('on')}f.addEventListener('click',t);f.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();t()}})});
var fa=d.getElementById('flipAll');if(fa)fa.addEventListener('click',function(){var fs=d.querySelectorAll('.flip'),any=d.querySelectorAll('.flip.on').length;fs.forEach(function(f){f.classList.toggle('on',!any)})});
// quiz
d.querySelectorAll('.quiz').forEach(function(q){var tot=q.querySelectorAll('.qq').length,ok=0,sc=q.querySelector('.score');
 q.querySelectorAll('.qq').forEach(function(x){x.querySelectorAll('button.o').forEach(function(b){b.addEventListener('click',function(){if(x.classList.contains('done'))return;x.classList.add('done');
  if(b.hasAttribute('data-ok')){b.classList.add('ok');ok++}else{b.classList.add('no');var r=x.querySelector('[data-ok]');if(r)r.classList.add('ok')}
  if(sc)sc.textContent='得分 '+ok+' / '+tot})})});
 var rs=q.querySelector('[data-a=reset]');if(rs)rs.addEventListener('click',function(){ok=0;q.querySelectorAll('.qq').forEach(function(x){x.classList.remove('done');x.querySelectorAll('.o').forEach(function(b){b.classList.remove('ok','no')})});if(sc)sc.textContent='得分 0 / '+tot})});
// recite mode
d.querySelectorAll('[data-recite]').forEach(function(b){var c=d.getElementById(b.getAttribute('data-recite'));b.addEventListener('click',function(){c.classList.toggle('recite');c.querySelectorAll('.ln').forEach(function(l){l.classList.remove('show')});b.textContent=c.classList.contains('recite')?'👁️ 显示全文':'🙈 背诵模式（遮盖）'})});
d.querySelectorAll('.creed').forEach(function(c){c.addEventListener('click',function(e){var l=e.target.closest('.ln');if(l&&c.classList.contains('recite'))l.classList.toggle('show')})});
d.querySelectorAll('[data-big]').forEach(function(b){var c=d.getElementById(b.getAttribute('data-big'));b.addEventListener('click',function(){var f=parseFloat(getComputedStyle(c).fontSize);c.style.fontSize=(f*(b.getAttribute('data-d')==='+'?1.1:0.9))+'px'})});
var top=d.getElementById('toTop');if(top)top.addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'})});
})();

/* ===== v2.0: smooth nav, films, maps, prefetch, view-transitions ===== */
(function(){
var d=document,h=d.documentElement,LS=window.localStorage;
function g(k){try{return LS.getItem(k)}catch(e){return null}}function s(k,v){try{LS.setItem(k,v)}catch(e){}}
var RM=window.matchMedia('(prefers-reduced-motion:reduce)').matches;
/* accurate in-page nav with content-visibility sections */
function topOff(){return (parseInt(getComputedStyle(h).getPropertyValue('--top'))||58)+12}
function settle(t){
  d.querySelectorAll('.blk').forEach(function(c){
    if(c===t||c.contains(t)||(c.compareDocumentPosition(t)&Node.DOCUMENT_POSITION_FOLLOWING)) c.style.contentVisibility='visible';
  });
  t.getBoundingClientRect();
  setTimeout(function(){d.querySelectorAll('.blk').forEach(function(c){c.style.contentVisibility='';});},600);
}
function resolveTarget(t){
  if(!t)return t;
  var id=t.id;
  if(window.hydrateThrough){
    var sec=t.closest&&t.closest('.blk.is-lazy');
    window.hydrateThrough(sec||t);
  }
  return (id&&d.getElementById(id))||t;
}
function goTo(t,smooth){
  t=resolveTarget(t);
  settle(t);
  var y=function(){return t.getBoundingClientRect().top+(h.scrollTop||scrollY)-topOff();};
  var user=false;['wheel','touchstart','keydown','pointerdown'].forEach(function(ev){addEventListener(ev,function(){user=true},{once:true,passive:true})});
  var fix=function(){if(user)return;var df=t.getBoundingClientRect().top-topOff();if(Math.abs(df)>4)scrollTo({top:y(),behavior:'instant'})};
  if(smooth&&!RM){scrollTo({top:y(),behavior:'smooth'});addEventListener('scrollend',fix,{once:true});[800,1400].forEach(function(ms){setTimeout(fix,ms)})}
  else{scrollTo({top:y(),behavior:'instant'});requestAnimationFrame(fix)}
}
d.addEventListener('click',function(e){
  var a=e.target.closest('a[href^="#"]');if(!a||e.defaultPrevented||e.button!==0||e.metaKey||e.ctrlKey)return;
  var id=decodeURIComponent(a.getAttribute('href').slice(1));var t=id&&d.getElementById(id);if(!t)return;
  e.preventDefault();history.pushState(null,'','#'+id);goTo(t,true);
});
if(location.hash.length>1){var t0=d.getElementById(decodeURIComponent(location.hash.slice(1)));if(t0){if('scrollRestoration' in history)history.scrollRestoration='manual';requestAnimationFrame(function(){goTo(t0,false)})}}
/* legend popover */
var lp=d.getElementById('legBtn'),panel=d.querySelector('.legpop .panel');
if(lp){lp.addEventListener('click',function(e){e.stopPropagation();lp.parentElement.classList.toggle('open');lp.setAttribute('aria-expanded',lp.parentElement.classList.contains('open'))});
d.addEventListener('click',function(){if(lp.parentElement.classList.contains('open'))lp.parentElement.classList.remove('open')});
if(panel)panel.addEventListener('click',function(e){e.stopPropagation()})}
/* films share story-like controls */
d.querySelectorAll('.film').forEach(function(st){
  var ss=st.querySelectorAll('.st'),ds=st.querySelectorAll('.dot'),i=0,tm=null;
  function go(n){i=(n+ss.length)%ss.length;ss.forEach(function(x,j){x.classList.toggle('on',j===i)});ds.forEach(function(x,j){x.classList.toggle('on',j===i)})}
  ds.forEach(function(b,j){b.addEventListener('click',function(){stop();go(j)})});
  var pv=st.querySelector('[data-a=p]'),nx=st.querySelector('[data-a=n]'),pl=st.querySelector('[data-a=play]');
  function stop(){if(tm){clearInterval(tm);tm=null;if(pl)pl.textContent='▶ 播放短片'}}
  if(pv)pv.addEventListener('click',function(){stop();go(i-1)});
  if(nx)nx.addEventListener('click',function(){stop();go(i+1)});
  if(pl)pl.addEventListener('click',function(){if(tm){stop();return}pl.textContent='⏸ 暂停';tm=setInterval(function(){go(i+1)},RM?2800:2200)});
  go(0);
});
/* prefetch next/prev */
d.querySelectorAll('.pager a[href], .nav a[href]').forEach(function(a){
  var href=a.getAttribute('href');if(!href||href.indexOf('http')===0)return;
  var l=d.createElement('link');l.rel='prefetch';l.href=href;d.head.appendChild(l);
});
/* ---------- maps ---------- */
var TILES=[
 {id:'osm',n:'OpenStreetMap',u:'https://tile.openstreetmap.org/{z}/{x}/{y}.png',o:{maxZoom:19,attribution:'© <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>'}},
 {id:'voyager',n:'CARTO Voyager',u:'https://{s}.basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}{r}.png',o:{maxZoom:20,subdomains:'abcd',attribution:'© OSM · © <a href="https://carto.com/attributions" target="_blank" rel="noopener">CARTO</a>'}},
 {id:'positron',n:'CARTO 浅色',u:'https://{s}.basemaps.cartocdn.com/light_all/{z}/{x}/{y}{r}.png',o:{maxZoom:20,subdomains:'abcd',attribution:'© OSM · © CARTO'}},
 {id:'darkmatter',n:'CARTO 深色',u:'https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png',o:{maxZoom:20,subdomains:'abcd',attribution:'© OSM · © CARTO'}},
 {id:'esri-img',n:'Esri 卫星影像',u:'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',o:{maxZoom:19,attribution:'Tiles © Esri — Source: Esri, Maxar, Earthstar Geographics'}},
 {id:'esri-topo',n:'Esri 地形',u:'https://server.arcgisonline.com/ArcGIS/rest/services/World_Topo_Map/MapServer/tile/{z}/{y}/{x}',o:{maxZoom:19,attribution:'Tiles © Esri'}},
 {id:'esri-street',n:'Esri 街道',u:'https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}',o:{maxZoom:19,attribution:'Tiles © Esri'}},
 {id:'esri-phys',n:'Esri 自然地貌',u:'https://server.arcgisonline.com/ArcGIS/rest/services/World_Physical_Map/MapServer/tile/{z}/{y}/{x}',o:{maxZoom:8,attribution:'Tiles © Esri'}},
 {id:'hot',n:'OSM France · HOT',u:'https://{s}.tile.openstreetmap.fr/hot/{z}/{x}/{y}.png',o:{maxZoom:19,subdomains:'abc',attribution:'© OSM · HOT · OSM France'}},
 {id:'topo',n:'OpenTopoMap',u:'https://{s}.tile.opentopomap.org/{z}/{x}/{y}.png',o:{maxZoom:17,subdomains:'abc',attribution:'© OSM, SRTM, OpenTopoMap (CC-BY-SA)'}},
 {id:'osmde',n:'OSM 德国',u:'https://tile.openstreetmap.de/{z}/{x}/{y}.png',o:{maxZoom:19,attribution:'© <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>'}},
 {id:'osmfr',n:'OSM 法国',u:'https://{s}.tile.openstreetmap.fr/osmfr/{z}/{x}/{y}.png',o:{maxZoom:20,subdomains:'abc',attribution:'© OSM · OSM France'}},
 {id:'cyclosm',n:'CyclOSM',u:'https://{s}.tile-cyclosm.openstreetmap.fr/cyclosm/{z}/{x}/{y}.png',o:{maxZoom:20,subdomains:'abc',attribution:'© OSM · CyclOSM'}},
 {id:'esri-relief',n:'Esri 晕渲地形',u:'https://server.arcgisonline.com/ArcGIS/rest/services/World_Shaded_Relief/MapServer/tile/{z}/{y}/{x}',o:{maxZoom:13,attribution:'Tiles © Esri'}},
 {id:'esri-gray',n:'Esri 浅灰底图',u:'https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Light_Gray_Base/MapServer/tile/{z}/{y}/{x}',o:{maxZoom:16,attribution:'Tiles © Esri'}},
 {id:'esri-natgeo',n:'Esri 国家地理',u:'https://server.arcgisonline.com/ArcGIS/rest/services/NatGeo_World_Map/MapServer/tile/{z}/{y}/{x}',o:{maxZoom:16,attribution:'Tiles © Esri'}}
];
window.__tileLog=[];
var leafletP=null;
function loadLeaflet(){
  if(leafletP)return leafletP;
  leafletP=new Promise(function(res,rej){
    if(window.L)return res(window.L);
    var c=d.createElement('link');c.rel='stylesheet';c.href='assets/vendor/leaflet/leaflet.css';d.head.appendChild(c);
    var s=d.createElement('script');s.src='assets/vendor/leaflet/leaflet.js';s.onload=function(){res(window.L)};s.onerror=rej;d.head.appendChild(s);
  });
  return leafletP;
}
var geoP={};
function getGeo(b){return geoP[b]||(geoP[b]=fetch('assets/geo/'+b+'.json').then(function(r){if(!r.ok)throw new Error(r.status);return r.json()}))}
function curve(a,b,bend){var n=24,mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2,dx=b[0]-a[0],dy=b[1]-a[1],cx=mx-dy*bend,cy=my+dx*bend,pts=[];for(var i=0;i<=n;i++){var t=i/n,u=1-t;pts.push([u*u*a[0]+2*u*t*cx+t*t*b[0],u*u*a[1]+2*u*t*cy+t*t*b[1]])}return pts}
function liveMap(box,data,onPick){
  var el=box.querySelector('.lmap');el.textContent='🗺️ 地图加载中…';
  return loadLeaflet().then(function(L){
    el.textContent='';
    var coarse=matchMedia('(pointer:coarse)').matches;
    var map=L.map(el,{zoomSnap:.5,scrollWheelZoom:false,dragging:!coarse,tap:false,worldCopyJump:true});
    map.createPane('basePane').style.zIndex=150;
    var rend=L.canvas({pane:'basePane',padding:.3});
    map.attributionControl.setPrefix('<a href="https://leafletjs.com" target="_blank" rel="noopener">Leaflet</a>');
    map.attributionControl.addAttribution('离线底图 <a href="https://www.naturalearthdata.com/" target="_blank" rel="noopener">Natural Earth</a>（公有领域）');
    var st={map:map,base:null,layer:null,idx:-1,ok:0,err:0,timer:0};
    function probe(v){return getComputedStyle(h).getPropertyValue(v).trim()}
    function baseStyle(f){var k=f&&f.properties&&f.properties.k;var land=probe('--geo-land')||'#e4c88a',coast=probe('--geo-coast')||'#8a6a3a',riv=probe('--geo-river')||'#5eb0e6',sea=probe('--geo-sea')||'#16344f';
      return k==='river'?{color:riv,weight:1.4,opacity:.85,fill:false}:k==='lake'?{color:riv,weight:.6,fillColor:sea,fillOpacity:1}:{color:coast,weight:1,fillColor:land,fillOpacity:1}}
    el.style.background=probe('--geo-sea')||'#16344f';
    getGeo(data.base||'ane').then(function(gj){st.base=L.geoJSON(gj,{renderer:rend,pane:'basePane',interactive:false,style:baseStyle}).addTo(map)}).catch(function(e){console.warn('geo base',e)});
    var P=new Map(data.places.map(function(p){return [p.k,p]}));
    var mk=data.places.map(function(p,i){
      return L.marker([p.lat,p.lng],{title:p.n,riseOnHover:true,icon:L.divIcon({className:'',html:'<div class="lpin" style="--c:'+p.c+'">'+p.i+'</div>',iconSize:[28,28],iconAnchor:[14,14]})})
        .bindTooltip(p.n,{className:'ltip',direction:'right',offset:[12,0]})
        .bindPopup('<b>'+p.i+' '+p.n+'</b>'+(p.en?' <i>'+p.en+'</i>':'')+'<br><span class="d">'+p.w+'</span><p style="margin:.4em 0 0">'+p.d+'</p>',{maxWidth:280})
        .on('click',function(){onPick(i,true)}).addTo(map);
    });
    var rl=null;
    function drawRoutes(){
      if(rl)map.removeLayer(rl);
      rl=L.layerGroup((data.routes||[]).map(function(r){
        var a=P.get(r.a),b=P.get(r.b);if(!a||!b)return null;
        var col={'gold':'#f2c14e','red':'#ff6b5b','orange':'#ff9f43','blue':'#5aa9ff','green':'#3ccf8e','purple':'#a98bff','teal':'#2ed3c6','pink':'#ff7eb6','gray':'#8c97b2'}[r.k]||'#f2c14e';
        return L.polyline(curve([a.lat,a.lng],[b.lat,b.lng],r.bend||.16),{color:col,weight:3,opacity:.85});
      }).filter(Boolean)).addTo(map);
    }
    drawRoutes();
    var bds=L.latLngBounds(data.places.map(function(p){return [p.lat,p.lng]}));
    map.fitBounds(bds,{padding:[32,32],maxZoom:data.base==='levant'?11:7});
    var Ctl=L.Control.extend({onAdd:function(){var div=L.DomUtil.create('div','mctl');div.innerHTML='<span class="mst wait">⏳ 准备瓦片…</span><select aria-label="在线瓦片来源"><option value="auto">自动（失败时切换）</option>'+TILES.map(function(t){return '<option value="'+t.id+'">'+t.n+'</option>'}).join('')+'<option value="none">仅离线底图</option></select>';L.DomEvent.disableClickPropagation(div);L.DomEvent.disableScrollPropagation(div);return div}});
    var ctl=new Ctl({position:'topright'}).addTo(map),cd=ctl.getContainer(),stEl=cd.querySelector('.mst'),sel=cd.querySelector('select');
    function status(c,t){stEl.className='mst '+c;stEl.textContent=t;box.dataset.tiles=c+':'+(st.idx>=0?TILES[st.idx].id:'none')}
    var T=function(){return window.__tileTimeout||6000};
    function clear(){clearTimeout(st.timer);if(st.layer){var ly=st.layer;st.layer=null;map.removeLayer(ly);ly.off('tileload tileerror')}}
    function use(i){
      clear();var mode=sel.value;
      if(i<0||i>=TILES.length){st.idx=-1;status('off',mode==='none'?'🧭 仅离线底图（已手动选择）':'🧭 离线底图（在线瓦片均不可用）');window.__tileLog.push([data.id,'offline']);return}
      st.idx=i;st.ok=0;st.err=0;var t=TILES[i];status('wait','⏳ 正在连接 '+t.n+'…');
      var ly=L.tileLayer(t.u,Object.assign({updateWhenIdle:true,keepBuffer:1,referrerPolicy:'strict-origin-when-cross-origin',crossOrigin:true},t.o));
      st.layer=ly;
      ly.on('tileload',function(){if(st.layer!==ly)return;st.ok++;if(st.ok===1){clearTimeout(st.timer);status('on','✅ 在线瓦片：'+t.n);window.__tileLog.push([data.id,t.id,'ok'])}});
      ly.on('tileerror',function(){if(st.layer!==ly)return;st.err++;if((st.ok===0&&st.err>=3)||st.err-st.ok>=8)fail('error')});
      st.timer=setTimeout(function(){if(st.layer===ly&&st.ok===0)fail('timeout')},T());
      ly.addTo(map);
    }
    function fail(why){var t=TILES[st.idx];window.__tileLog.push([data.id,t&&t.id,why]);if(sel.value==='auto')use(st.idx+1);else{clear();st.idx=-1;status('off','❌ '+(t?t.n:'')+' 不可用，已保留离线底图')}}
    function apply(){var v=sel.value;v==='auto'?use(0):v==='none'?use(-1):use(TILES.findIndex(function(t){return t.id===v}))}
    sel.value=g('otb.tiles')||'auto';if(![].some.call(sel.options,function(o){return o.value===sel.value}))sel.value='auto';
    sel.addEventListener('change',function(){s('otb.tiles',sel.value);apply()});apply();
    if(coarse){var hint=L.DomUtil.create('div','lhint',el);hint.textContent='👆 点按地图以启用拖动；双指缩放';map.once('click',function(){map.dragging.enable();hint.remove()})}
    map.on('focus click',function(){map.scrollWheelZoom.enable()});map.on('blur',function(){map.scrollWheelZoom.disable()});
    st.focus=function(i,pan){var m=mk[i];if(!m)return;if(pan)map.panTo(m.getLatLng(),{animate:!RM});m.openPopup()};
    return st;
  }).catch(function(e){console.warn(e);el.innerHTML='<p style="padding:20px">交互地图组件加载失败；请改用「🎨 概念示意图」或「🗺️ 真实地形图」（均离线可用）。</p>';return null});
}
function initMapbox(box){
  var raw=box.querySelector('.mdata');if(!raw)return;
  var data;try{data=JSON.parse(raw.textContent)}catch(e){return}
  var tabs=box.querySelectorAll('.mtabs [data-v]'),views={c:box.querySelector('.mv-c'),g:box.querySelector('.mv-g'),l:box.querySelector('.mv-l')};
  var info=box.querySelector('.minfo'),lis=box.querySelectorAll('.gm-leg li'),pins=box.querySelectorAll('.hs'),play=box.querySelector('.mplay');
  var live=box.__live||null,liveP=null,cur=box.__cur||-1,timer=0;
  function show(i,fromMap){
    var p=data.places[i];if(!p)return;cur=i;box.__cur=i;
    pins.forEach(function(x,j){x.classList.toggle('on',j===i)});
    lis.forEach(function(x,j){x.classList.toggle('on',j===i)});
    if(info){info.style.setProperty('--c',p.c);info.innerHTML='<div><b>'+p.i+' '+p.n+'</b> '+(p.en?'<i>'+p.en+'</i>':'')+' · <span class="d">'+p.w+'</span> · <span class="mut">'+(i+1)+' / '+data.places.length+'</span></div><div>'+p.d+'</div>'}
    if(live&&!fromMap&&views.l.classList.contains('on'))live.focus(i,true);
    if(fromMap!== 'skipg'){
      var hs=pins[i],v=box.querySelector('.gm-view');
      if(hs&&v&&views.g.classList.contains('on'))v.scrollTo({left:hs.offsetLeft-v.clientWidth/2,top:hs.offsetTop-v.clientHeight/2,behavior:RM?'auto':'smooth'});
    }
  }
  function view(v){
    tabs.forEach(function(t){var on=t.getAttribute('data-v')===v;t.classList.toggle('on',on);t.setAttribute('aria-selected',on)});
    Object.keys(views).forEach(function(k){if(views[k])views[k].classList.toggle('on',k===v)});
    if(v==='l'){
      if(box.__live&&box.__live.map){live=box.__live;setTimeout(function(){live.map.invalidateSize()},80);return}
      if(!box.__armLive)armLive(box,data,show);
      /* do not auto-start Leaflet during scroll or tab peek — user clicks the button */
    }
  }
  tabs.forEach(function(t){t.addEventListener('click',function(){view(t.getAttribute('data-v'))})});
  pins.forEach(function(p){p.addEventListener('click',function(){stop();show(+p.getAttribute('data-i'),'skipg')})});
  lis.forEach(function(li){li.addEventListener('click',function(){stop();show(+li.getAttribute('data-i'))});li.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();stop();show(+li.getAttribute('data-i'))}})});
  var gm=box.querySelector('.gmap-inner')||box;
  var inn=box.querySelector('.gm-in'),z=1;
  box.querySelectorAll('.gm-z button').forEach(function(b){b.addEventListener('click',function(){if(!inn)return;var k=+b.getAttribute('data-z');z=k===0?1:Math.max(1,Math.min(3,z+k*.5));inn.style.width=(z*100)+'%'})});
  function stop(){clearTimeout(timer);timer=0;if(play){play.classList.remove('on');play.textContent='▶ 按地点播放'}}
  if(play)play.addEventListener('click',function(){
    if(timer){stop();return}play.classList.add('on');play.textContent='⏸ 暂停';
    var k=0,step=function(){show(k);k++;timer=k<data.places.length?setTimeout(step,RM?2600:2000):0;if(!timer)setTimeout(stop,1600)};step();
  });
  var cmap=box.querySelector('.cmap');
  if(cmap&&'IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){cmap.classList.toggle('play',e.isIntersecting);if(e.isIntersecting)cmap.classList.add('seen')})},{rootMargin:'0px 0px -10% 0px'});io.observe(cmap)}
}
function armLive(box, data, show){
  var el=box.querySelector('.lmap');if(!el||el.dataset.armed)return;
  el.dataset.armed='1';el.dataset.idle='1';
  el.innerHTML='<div class="map-arm"><button type="button" class="ib" data-arm>📡 加载实时地图（多源瓦片，失败自动切换）</button><p>概念示意图与离线地形图已可离线使用。实时瓦片只在点击后加载，以免滚动时卡顿。</p></div>';
  var btn=el.querySelector('[data-arm]');
  function start(){
    el.removeAttribute('data-idle');el.textContent='🗺️ 地图加载中…';
    liveMap(box,data,function(i){show(i,true)}).then(function(s){box.__live=s||null;if(box.__live&&box.__cur>=0)box.__live.focus(box.__cur,false)});
  }
  if(btn)btn.addEventListener('click',start);
  box.__armLive=start;
}
window.initMapbox=initMapbox;
/* cheap wiring now; Leaflet only after explicit click. Do not init during scroll. */
d.querySelectorAll('.mapbox').forEach(function(box){
  var raw=box.querySelector('.mdata');
  function wire(){
    if(box.dataset.ready)return;box.dataset.ready='1';
    initMapbox(box);
  }
  /* bind tabs immediately so first click works; initMapbox itself does not load Leaflet until live tab + arm */
  wire();
});
if('IntersectionObserver' in window){
  var playIO=new IntersectionObserver(function(es){es.forEach(function(e){e.target.classList.toggle('inview',e.isIntersecting);if(e.target.classList.contains('cmap'))e.target.classList.toggle('play',e.isIntersecting)})},{rootMargin:'0px',threshold:0.08});
  d.querySelectorAll('.film,.era,.mind,.cmap,.zones-film').forEach(function(x){playIO.observe(x)});
  window.__otbPlayIO=playIO;
}
})();

/* ===== v4.1: lazy section hydrate, static concept-map inline-on-click ===== */
(function(){
var d=document, RM=window.matchMedia('(prefers-reduced-motion:reduce)').matches;
function wireNew(root){
  if(!root)return;
  root.querySelectorAll('.story').forEach(function(st){
    if(st.dataset.wired)return;st.dataset.wired='1';
    var ss=st.querySelectorAll('.st'),ds=st.querySelectorAll('.dot'),i=0,tm=null;
    function go(n){i=(n+ss.length)%ss.length;ss.forEach(function(x,j){x.classList.toggle('on',j===i)});ds.forEach(function(x,j){x.classList.toggle('on',j===i)})}
    ds.forEach(function(b,j){b.addEventListener('click',function(){stop();go(j)})});
    var pv=st.querySelector('[data-a=p]'),nx=st.querySelector('[data-a=n]'),pl=st.querySelector('[data-a=play]');
    function stop(){if(tm){clearInterval(tm);tm=null;if(pl)pl.textContent='▶ 自动播放'}}
    if(pv)pv.addEventListener('click',function(){stop();go(i-1)});
    if(nx)nx.addEventListener('click',function(){stop();go(i+1)});
    if(pl)pl.addEventListener('click',function(){if(tm){stop();return}pl.textContent='⏸ 暂停';tm=setInterval(function(){go(i+1)},4200)});
    go(0);
  });
  root.querySelectorAll('.flip').forEach(function(f){
    if(f.dataset.wired)return;f.dataset.wired='1';
    f.setAttribute('tabindex','0');
    function t(){f.classList.toggle('on')}
    f.addEventListener('click',t);
    f.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();t()}});
  });
  root.querySelectorAll('.quiz').forEach(function(q){
    if(q.dataset.wired)return;q.dataset.wired='1';
    var tot=q.querySelectorAll('.qq').length,ok=0,sc=q.querySelector('.score');
    q.querySelectorAll('.qq').forEach(function(x){x.querySelectorAll('button.o').forEach(function(b){b.addEventListener('click',function(){
      if(x.classList.contains('done'))return;x.classList.add('done');
      if(b.hasAttribute('data-ok')){b.classList.add('ok');ok++}else{b.classList.add('no');var r=x.querySelector('[data-ok]');if(r)r.classList.add('ok')}
      if(sc)sc.textContent='得分 '+ok+' / '+tot})})});
    var rs=q.querySelector('[data-a=reset]');
    if(rs)rs.addEventListener('click',function(){ok=0;q.querySelectorAll('.qq').forEach(function(x){x.classList.remove('done');x.querySelectorAll('.o').forEach(function(b){b.classList.remove('ok','no')})});if(sc)sc.textContent='得分 0 / '+tot});
  });
  root.querySelectorAll('.film').forEach(function(st){
    if(st.dataset.wired)return;st.dataset.wired='1';
    var ss=st.querySelectorAll('.st'),ds=st.querySelectorAll('.dot'),i=0,tm=null;
    function go(n){i=(n+ss.length)%ss.length;ss.forEach(function(x,j){x.classList.toggle('on',j===i)});ds.forEach(function(x,j){x.classList.toggle('on',j===i)})}
    ds.forEach(function(b,j){b.addEventListener('click',function(){stop();go(j)})});
    var pv=st.querySelector('[data-a=p]'),nx=st.querySelector('[data-a=n]'),pl=st.querySelector('[data-a=play]');
    function stop(){if(tm){clearInterval(tm);tm=null;if(pl)pl.textContent='▶ 播放短片'}}
    if(pv)pv.addEventListener('click',function(){stop();go(i-1)});
    if(nx)nx.addEventListener('click',function(){stop();go(i+1)});
    if(pl)pl.addEventListener('click',function(){if(tm){stop();return}pl.textContent='⏸ 暂停';tm=setInterval(function(){go(i+1)},RM?2800:2200)});
    go(0);
  });
  root.querySelectorAll('.mapbox').forEach(function(box){
    if(box.dataset.ready)return;
    box.dataset.ready='1';
    if(typeof initMapbox==='function')initMapbox(box);
  });
  if(window.__otbPlayIO){
    root.querySelectorAll('.film,.era,.mind,.cmap,.zones-film').forEach(function(x){window.__otbPlayIO.observe(x)});
  }
  if(window.__otbSpy)window.__otbSpy(root);
}
function hydrate(sec){
  if(!sec||!sec.classList||!sec.classList.contains('is-lazy'))return;
  var ids=sec.querySelector(':scope > .lazy-ids'); if(ids)ids.remove();
  var t=sec.querySelector(':scope > template.lazy-body');
  var ph=sec.querySelector(':scope > .lazy-ph');
  if(t){sec.insertBefore(t.content, ph||null); t.remove()}
  if(ph)ph.remove();
  sec.classList.remove('is-lazy');
  wireNew(sec);
}
function hydrateThrough(el){
  d.querySelectorAll('.blk.is-lazy').forEach(function(s){
    if(!el||s===el||s.contains(el)||(el.compareDocumentPosition&&(s.compareDocumentPosition(el)&4))) hydrate(s);
  });
}
window.hydrate=hydrate;
window.hydrateThrough=hydrateThrough;
window.hydrateAll=function(){d.querySelectorAll('.blk.is-lazy').forEach(hydrate)};
var q=[],busy=false;
function sched(sec){
  if(!sec||!sec.classList.contains('is-lazy'))return;
  if(q.indexOf(sec)>=0)return;
  q.push(sec);
  if(!busy){busy=true;requestAnimationFrame(flush)}
}
function flush(){
  var s=q.shift();
  if(s)hydrate(s);
  if(q.length)requestAnimationFrame(flush);
  else busy=false;
}
if('IntersectionObserver' in window){
  var hIO=new IntersectionObserver(function(es){
    es.forEach(function(e){if(e.isIntersecting){hIO.unobserve(e.target);sched(e.target)}});
  },{rootMargin:'1200px 0px 1200px 0px'});
  d.querySelectorAll('.blk.is-lazy').forEach(function(s){hIO.observe(s)});
}else window.hydrateAll();
d.addEventListener('click',function(e){
  var b=e.target.closest('.cmap-play'); if(!b)return;
  e.preventDefault();
  var box=b.closest('.cmap'); if(!box)return;
  var src=box.getAttribute('data-src'); if(!src)return;
  b.disabled=true; b.textContent='…';
  fetch(src).then(function(r){return r.text()}).then(function(svg){
    box.classList.remove('cmap-static');
    box.classList.add('play','seen');
    box.innerHTML=svg;
  }).catch(function(){b.disabled=false;b.textContent='▶ 播放路线动画'});
});
})();

/* ===== v5: memory-map tabs + tile popover (transform/opacity only) ===== */
(function(){
  var d=document, RM=window.matchMedia('(prefers-reduced-motion:reduce)').matches;
  function ensurePane(root, key){
    var p=root.querySelector('.mmap-pane[data-pane="'+key+'"]');
    if(p) return p;
    var t=root.querySelector('template.mmap-pane-src[data-pane="'+key+'"]');
    if(!t) return null;
    var div=document.createElement('div');
    div.className='mmap-pane';
    div.setAttribute('data-pane', key);
    div.setAttribute('role','tabpanel');
    div.appendChild(t.content.cloneNode(true));
    t.parentNode.insertBefore(div, t);
    t.remove();
    return div;
  }
  function showPane(root, key){
    ensurePane(root, key);
    root.querySelectorAll('.mmap-tab').forEach(function(x){
      var on=x.getAttribute('data-pane')===key;
      x.classList.toggle('on', on);
      x.setAttribute('aria-selected', on?'true':'false');
    });
    root.querySelectorAll('.mmap-pane').forEach(function(p){
      var show=p.getAttribute('data-pane')===key;
      if(show){
        p.removeAttribute('hidden');
        p.classList.add('on');
        if(!RM){p.classList.remove('on'); void p.offsetWidth; p.classList.add('on')}
      }else{
        p.setAttribute('hidden','');
        p.classList.remove('on');
      }
    });
    var pop=root.querySelector('.mmap-pop'); if(pop) pop.hidden=true;
  }
  function fillPop(root, a){
    var pop=root.querySelector('.mmap-pop'); if(!pop||!a) return;
    var ic=pop.querySelector('.mmap-pop-ic');
    var h=pop.querySelector('h4');
    var p=pop.querySelector('p');
    var go=pop.querySelector('.mmap-pop-go');
    var full=a.getAttribute('data-full')||a.getAttribute('title')||'';
    var short=a.getAttribute('data-short')||'';
    if(ic) ic.textContent=a.getAttribute('data-e')||'';
    if(h) h.textContent=(a.querySelector('b')?a.querySelector('b').textContent+' ':'')+full;
    if(p) p.textContent=a.getAttribute('data-blurb')||short;
    if(go) go.setAttribute('href', a.getAttribute('href')||'#');
    pop.hidden=false;
  }
  d.addEventListener('click', function(e){
    var tab=e.target.closest('.mmap-tab');
    if(tab){
      e.preventDefault();
      var root=tab.closest('.mmap'); if(!root) return;
      showPane(root, tab.getAttribute('data-pane'));
      return;
    }
    var close=e.target.closest('.mmap-pop-x');
    if(close){
      var root=close.closest('.mmap');
      if(root){var pop=root.querySelector('.mmap-pop'); if(pop) pop.hidden=true;}
      return;
    }
    var go=e.target.closest('.mmap-pop-go');
    if(go){ var root=go.closest('.mmap'); if(root){var pop=root.querySelector('.mmap-pop'); if(pop) pop.hidden=true;} return; }
    var t=e.target.closest('a.icm-t, a.mmap-kw');
    if(!t) return;
    if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey) return;
    var root=t.closest('.mmap'); if(!root) return;
    e.preventDefault();
    fillPop(root, t);
  });
  d.addEventListener('keydown', function(e){
    if(e.key==='Escape'){ d.querySelectorAll('.mmap-pop').forEach(function(p){p.hidden=true}); }
  });
})();

/* v6.0 dock auto-hide */
(function(){
  var de=document.documentElement, lastY=window.scrollY||0, ticking=false;
  function upd(){
    ticking=false;
    var y=window.scrollY||0;
    var nearTop=y<120;
    var bs=window.__bodyScroll&&window.__bodyScroll();var sh=bs?document.body.scrollHeight:de.scrollHeight;var vh=bs?document.body.clientHeight:window.innerHeight;
    var nearBot=(y+vh)>(sh-100);
    /* keyboard focus inside the dock keeps it visible */
    var kb=false; try{var ae=d.activeElement; kb=!!(ae&&ae.closest&&ae.closest('.dock')&&ae.matches(':focus-visible'));}catch(e){}
    if(nearTop||nearBot||kb||de.classList.contains('toc-open')){
      de.classList.remove('dock-hide');
    }else if(y>lastY+24){
      de.classList.add('dock-hide');
    }else if(y<lastY-18){
      de.classList.remove('dock-hide');
    }
    lastY=y;
  }
  window.addEventListener('scroll', function(){
    if(!ticking){ticking=true; requestAnimationFrame(upd);}
  }, {passive:true});
})();

/* ===== v7: print hydration, full-site search, offline cache, mobile top-nav centering ===== */
(function(){
var d=document, h=d.documentElement;
/* --- print: hydrate every lazy <template> section before printing --- */
function hydrateForPrint(){
  try{ if(window.hydrateAll) window.hydrateAll(); }catch(e){}
  d.querySelectorAll('details').forEach(function(x){ if(!x.dataset.wasOpen){ x.dataset.wasOpen = x.open ? '1':'0'; } });
  d.querySelectorAll('.reveal').forEach(function(x){ x.classList.add('in'); });
  d.querySelectorAll('.mmap').forEach(function(m){
    m.querySelectorAll('template.mmap-pane-src').forEach(function(src){
      var key=src.getAttribute('data-pane');
      if(m.querySelector('.mmap-pane[data-pane="'+key+'"]')) return;
      var div=d.createElement('div'); div.className='mmap-pane'; div.setAttribute('data-pane',key); div.setAttribute('role','tabpanel');
      var tab=m.querySelector('.mmap-tab[data-pane="'+key+'"]');
      if(!(tab && tab.classList.contains('on'))) div.setAttribute('hidden','');
      div.appendChild(src.content.cloneNode(true)); src.parentNode.insertBefore(div, src); src.remove();
    });
  });
}
window.addEventListener('beforeprint', hydrateForPrint);
try{
  var mq=window.matchMedia('print');
  var onmq=function(e){ if(e.matches) hydrateForPrint(); };
  if(mq.addEventListener) mq.addEventListener('change', onmq); else if(mq.addListener) mq.addListener(onmq);
}catch(e){}
d.addEventListener('click', function(e){
  var b=e.target.closest && e.target.closest('[data-print]'); if(!b) return;
  e.preventDefault(); hydrateForPrint();
  var tocOpen=h.classList.contains('toc-open');
  setTimeout(function(){ window.print(); }, 60);
});

/* --- mobile top nav: center active item + edge fade hints --- */
(function(){
  var wrap=d.querySelector('.navwrap'), nav=d.querySelector('.nav');
  if(!wrap||!nav) return;
  function fades(){
    var max=nav.scrollWidth-nav.clientWidth;
    wrap.classList.toggle('can-l', nav.scrollLeft>4);
    wrap.classList.toggle('can-r', max>4 && nav.scrollLeft<max-4);
  }
  function center(smooth){
    var on=nav.querySelector('.ng.on, a.on');
    if(on && nav.scrollWidth>nav.clientWidth+2){
      var left=on.offsetLeft - (nav.clientWidth-on.offsetWidth)/2;
      left=Math.max(0, Math.min(left, nav.scrollWidth-nav.clientWidth));
      try{ nav.scrollTo({left:left, behavior:smooth?'smooth':'auto'}); }catch(e){ nav.scrollLeft=left; }
    }
    fades();
  }
  nav.addEventListener('scroll', function(){ requestAnimationFrame(fades); }, {passive:true});
  var rt; window.addEventListener('resize', function(){ clearTimeout(rt); rt=setTimeout(function(){ center(false); }, 120); });
  if(window.ResizeObserver){ try{ new ResizeObserver(function(){ fades(); }).observe(nav); }catch(e){} }
  center(false);
  window.addEventListener('load', function(){ center(false); });
  if(d.fonts && d.fonts.ready) d.fonts.ready.then(function(){ center(false); });
})();

/* --- offline indicator (quiet, footer only) --- */
(function(){
  var n=d.getElementById('offlineNote'); if(!n) return;
  function upd(){ n.hidden = navigator.onLine !== false; }
  window.addEventListener('online', upd); window.addEventListener('offline', upd); upd();
})();

/* --- service worker (relative path: works at root and under a sub-path) --- */
if('serviceWorker' in navigator && (location.protocol==='https:' || location.hostname==='localhost' || location.hostname==='127.0.0.1')){
  window.addEventListener('load', function(){
    navigator.serviceWorker.register('./sw.js', {scope:'./'}).catch(function(){});
  });
}
})();

/* ===== v7: full-site search ===== */
(function(){
var d=document, h=d.documentElement;
var modal=null, input=null, list=null, status=null, idx=null, loading=null, active=-1, results=[], lastFocus=null, timer=null;
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function fold(s){
  s=String(s||'').toLowerCase();
  try{ s=s.normalize('NFD').replace(/[\u0300-\u036f]/g,''); }catch(e){}
  return s.replace(/[\u05b0-\u05c7]/g,'');
}
function load(){
  if(idx) return Promise.resolve(idx);
  if(!loading) loading=fetch('assets/data/search-index.json').then(function(r){ if(!r.ok) throw 0; return r.json(); }).then(function(j){
    idx=(j.items||[]).map(function(it){
      it._h=fold(it.h); it._t=fold(it.t); it._r=fold(it.r); it._p=fold(it.pt); it._k=fold(it.k||'');
      return it;
    });
    return idx;
  }).catch(function(){ loading=null; return null; });
  return loading;
}
function ensure(){
  if(modal) return modal;
  modal=d.createElement('div'); modal.className='smodal'; modal.id='searchModal'; modal.hidden=true;
  modal.innerHTML='<div class="smodal-scrim" data-sclose></div><div class="smodal-box" role="dialog" aria-modal="true" aria-label="全站搜索">'
   +'<div class="smodal-head"><span class="smodal-ic" aria-hidden="true">🔎</span><input id="searchInput" type="search" autocomplete="off" spellcheck="false" placeholder="搜索全站：关键词、书卷、经文、希伯来词…" aria-label="搜索关键词" aria-controls="searchResults">'
   +'<button type="button" class="smodal-x" data-sclose aria-label="关闭搜索">✕</button></div>'
   +'<div class="smodal-status" id="searchStatus" aria-live="polite">输入关键词即可搜索 18 个页面 · 多个词用空格分开 · Esc 关闭</div>'
   +'<ol class="smodal-list" id="searchResults" role="listbox"></ol></div>';
  d.body.appendChild(modal);
  input=modal.querySelector('#searchInput'); list=modal.querySelector('#searchResults'); status=modal.querySelector('#searchStatus');
  modal.addEventListener('click', function(e){ if(e.target.closest('[data-sclose]')) close(); });
  input.addEventListener('input', function(){ clearTimeout(timer); timer=setTimeout(run, 120); });
  input.addEventListener('keydown', function(e){
    if(e.key==='ArrowDown'){ e.preventDefault(); move(1); }
    else if(e.key==='ArrowUp'){ e.preventDefault(); move(-1); }
    else if(e.key==='Enter'){ var a=list.querySelectorAll('a.sres')[Math.max(0,active)]; if(a){ e.preventDefault(); a.click(); } }
  });
  list.addEventListener('click', function(e){
    var a=e.target.closest('a.sres'); if(!a) return;
    if(e.metaKey||e.ctrlKey||e.shiftKey||e.button!==0) return;
    var href=a.getAttribute('href'); var hash=href.indexOf('#')>=0 ? href.slice(href.indexOf('#')+1) : '';
    var page=href.split('#')[0];
    var here=location.pathname.split('/').pop() || 'index.html';
    if(!page || page===here){
      e.preventDefault(); close();
      if(hash){ var t=d.getElementById(decodeURIComponent(hash)); if(t){ history.pushState(null,'','#'+hash); jump(t); } }
    } else {
      close();
    }
  });
  return modal;
}
function jump(t){
  if(window.hydrateThrough){ var sec=t.closest && t.closest('.blk.is-lazy'); window.hydrateThrough(sec||t); t=d.getElementById(t.id)||t; }
  var top=(parseInt(getComputedStyle(h).getPropertyValue('--top'))||58)+12;
  var y=t.getBoundingClientRect().top + (h.scrollTop||window.scrollY) - top;
  window.scrollTo({top:y, behavior:'smooth'});
  setTimeout(function(){ var t2=t; var df=t2.getBoundingClientRect().top-top; if(Math.abs(df)>6) window.scrollTo({top:t2.getBoundingClientRect().top + (h.scrollTop||window.scrollY) - top, behavior:'instant'}); t2.classList.add('search-hit'); setTimeout(function(){ t2.classList.remove('search-hit'); }, 2200); }, 900);
}
function open(){
  ensure(); lastFocus=d.activeElement;
  modal.hidden=false; h.classList.add('search-open');
  load().then(function(){ if(input.value.trim()) run(); });
  setTimeout(function(){ input.focus(); input.select(); }, 30);
}
function close(){
  if(!modal || modal.hidden) return;
  modal.hidden=true; h.classList.remove('search-open');
  if(lastFocus && lastFocus.focus) try{ lastFocus.focus({preventScroll:true}); }catch(e){}
}
function terms(q){
  return fold(q).split(/\s+/).filter(Boolean);
}
function count(hay, t){ var n=0, i=0; while((i=hay.indexOf(t,i))>=0){ n++; i+=t.length; if(n>6) break; } return n; }
function search(q){
  var ts=terms(q); if(!ts.length || !idx) return [];
  var out=[];
  idx.forEach(function(it){
    var score=0, ok=true;
    ts.forEach(function(t){
      var s=0;
      if(it._h.indexOf(t)>=0) s+=12 + (it._h===t?6:0);
      if(it._p.indexOf(t)>=0) s+=5;
      if(it._r.indexOf(t)>=0) s+=6;
      if(it._k.indexOf(t)>=0) s+=4;
      var c=count(it._t,t); if(c) s+=Math.min(c,4)*2;
      if(!s) ok=false;
      score+=s;
    });
    if(ok) out.push({it:it, s:score});
  });
  out.sort(function(a,b){ return b.s-a.s; });
  return out.slice(0,40);
}
/* highlight on original text by mapping folded positions approximately: highlight case-insensitive raw matches and folded latin */
function mark(text, ts){
  var src=String(text||'');
  if(!ts.length) return esc(src);
  var ranges=[];
  ts.forEach(function(t){
    if(!t) return;
    /* direct case-insensitive */
    var low=src.toLowerCase(), i=0;
    while((i=low.indexOf(t,i))>=0){ ranges.push([i,i+t.length]); i+=t.length; }
    /* diacritic-insensitive for latin terms */
    if(/[a-z]/.test(t)){
      for(var j=0;j<src.length;j++){
        var seg=src.substr(j, t.length+3);
        for(var L=t.length; L<=t.length+3 && j+L<=src.length; L++){
          if(fold(src.substr(j,L))===t){ ranges.push([j,j+L]); break; }
        }
      }
    }
  });
  if(!ranges.length) return esc(src);
  ranges.sort(function(a,b){return a[0]-b[0]});
  var merged=[]; ranges.forEach(function(r){ var m=merged[merged.length-1]; if(m && r[0]<=m[1]) m[1]=Math.max(m[1],r[1]); else merged.push([r[0],r[1]]); });
  var o='', p=0;
  merged.forEach(function(r){ o+=esc(src.slice(p,r[0]))+'<mark>'+esc(src.slice(r[0],r[1]))+'</mark>'; p=r[1]; });
  return o+esc(src.slice(p));
}
function snippet(it, ts){
  var t=it.t||'';
  var ft=fold(t), pos=-1;
  ts.forEach(function(x){ var i=ft.indexOf(x); if(i>=0 && (pos<0 || i<pos)) pos=i; });
  if(pos>60){ t='…'+t.slice(Math.max(0,pos-40)); }
  return t.slice(0,180);
}
function run(){
  var q=input.value.trim();
  active=-1;
  if(!q){ list.innerHTML=''; status.textContent='输入关键词即可搜索 17 个页面 · 多个词用空格分开 · Esc 关闭'; return; }
  if(!idx){ status.textContent='正在载入搜索索引…'; load().then(function(x){ if(x) run(); else status.textContent='搜索索引暂时无法载入（可能离线且尚未缓存）。'; }); return; }
  results=search(q);
  var ts=terms(q);
  if(!results.length){ list.innerHTML=''; status.textContent='没有找到「'+q+'」。试试更短的词、书卷名或经文出处。'; return; }
  status.textContent='找到 '+results.length+(results.length>=40?'+':'')+' 条结果';
  list.innerHTML=results.map(function(r,i){
    var it=r.it;
    var href=it.p+'.html'+(it.id?'#'+encodeURIComponent(it.id):'');
    var refs=it.r ? '<span class="sres-refs">'+mark(it.r.split(' ').slice(0,6).join(' · '), ts)+'</span>' : '';
    return '<li role="option"><a class="sres" href="'+href+'"><span class="sres-page">'+esc(it.pt)+'</span><span class="sres-h">'+mark(it.h, ts)+'</span><span class="sres-t">'+mark(snippet(it, ts), ts)+'</span>'+refs+'</a></li>';
  }).join('');
}
function move(dir){
  var as=list.querySelectorAll('a.sres'); if(!as.length) return;
  active=(active+dir+as.length)%as.length;
  as.forEach(function(a,i){ a.classList.toggle('active', i===active); a.parentNode.setAttribute('aria-selected', i===active?'true':'false'); });
  as[active].scrollIntoView({block:'nearest'});
}
d.addEventListener('click', function(e){
  var b=e.target.closest && e.target.closest('#searchBtn, [data-search]');
  if(b){ e.preventDefault(); open(); }
});
d.addEventListener('keydown', function(e){
  var tag=(e.target && e.target.tagName)||'';
  var typing=/^(INPUT|TEXTAREA|SELECT)$/.test(tag) || (e.target && e.target.isContentEditable);
  if((e.key==='k' || e.key==='K') && (e.ctrlKey || e.metaKey)){ e.preventDefault(); if(modal && !modal.hidden) close(); else open(); return; }
  if(e.key==='/' && !typing && !e.ctrlKey && !e.metaKey && !e.altKey){ e.preventDefault(); open(); return; }
  if(e.key==='Escape' && modal && !modal.hidden){ e.preventDefault(); close(); }
});
window.otbSearch={open:open, close:close};
})();


/* ===== v8: grouped nav dropdowns + reference-style TOC level controls ===== */
(function(){
  var d=document, h=d.documentElement;
  // 1. Grouped top navigation dropdowns (fixed positioning, never clipped by horizontal nav scroll)
  var groups=[].slice.call(d.querySelectorAll('.nav .ng'));
  function closeAll(except){
    groups.forEach(function(g){
      if(g===except) return;
      g.classList.remove('open');
      var b=g.querySelector('.ngb'); if(b) b.setAttribute('aria-expanded','false');
    });
  }
  function positionMenu(g){
    var b=g.querySelector('.ngb'), m=g.querySelector('.ndd');
    if(!b||!m) return;
    var r=b.getBoundingClientRect();
    var vw=d.documentElement.clientWidth;
    m.style.top=(Math.round(r.bottom)+6)+'px';
    var mw=Math.min(320, vw-16);
    var left=Math.max(8, Math.min(r.left, vw-mw-8));
    m.style.left=Math.round(left)+'px';
  }
  groups.forEach(function(g){
    var b=g.querySelector('.ngb');
    if(!b) return;
    b.addEventListener('click', function(e){
      e.stopPropagation();
      var willOpen=!g.classList.contains('open');
      closeAll(willOpen?g:null);
      if(willOpen){
        g.classList.add('open');
        b.setAttribute('aria-expanded','true');
        positionMenu(g);
      } else {
        g.classList.remove('open');
        b.setAttribute('aria-expanded','false');
      }
    });
  });
  d.addEventListener('click', function(e){
    if(!e.target.closest || !e.target.closest('.ng')) closeAll(null);
  });
  d.addEventListener('keydown', function(e){
    if(e.key==='Escape') closeAll(null);
  });
  window.addEventListener('resize', function(){ closeAll(null); }, {passive:true});
  var navEl=d.querySelector('.nav');
  if(navEl) navEl.addEventListener('scroll', function(){ closeAll(null); }, {passive:true});

  // 2. TOC close button
  var tocClose=d.getElementById('tocClose');
  if(tocClose) tocClose.addEventListener('click', function(){
    if(window.innerWidth<1100){
      h.classList.remove('toc-open');
    } else {
      h.classList.add('toc-off');
      try{ localStorage.setItem('otb.toc','off'); }catch(e){}
    }
  });

  // 3. TOC level expand bar (1级 / 2级 / 3级 / 全部)
  var lvBtns=[].slice.call(d.querySelectorAll('.toclv button[data-lv]'));
  function setTocLevel(lv){
    d.querySelectorAll('.toc li.has').forEach(function(li){
      var isL1=li.classList.contains('l1');
      var isL2=li.classList.contains('l2');
      var closed=false;
      if(lv===1) closed=true;
      else if(lv===2) closed=!isL1;
      else if(lv===3) closed=!(isL1||isL2);
      else closed=false;
      li.classList.toggle('closed', closed);
      var tg=li.querySelector(':scope > .grp > .tg');
      if(tg) tg.setAttribute('aria-expanded', closed?'false':'true');
    });
    lvBtns.forEach(function(b){ b.setAttribute('aria-pressed', (+b.getAttribute('data-lv'))===lv ? 'true':'false'); });
  }
  lvBtns.forEach(function(b){
    b.addEventListener('click', function(){
      setTocLevel(+b.getAttribute('data-lv'));
    });
  });
})();
