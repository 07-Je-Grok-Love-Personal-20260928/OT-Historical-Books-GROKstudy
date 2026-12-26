/* 旧约历史书 · 欧陆改革宗深读 — 离线缓存 Service Worker (v8)
   全部使用相对路径（基于 registration.scope），兼容 GitHub Pages 子路径与 Surge/Netlify 根路径 */
var VERSION = 'ot-hb-v8-20261226';
var SCOPE = self.registration.scope;
var u = function (rel) { return new URL(rel, SCOPE).href; };
var PRECACHE = [
  './',
  './index.html',
  './history.html',
  './history-geo.html',
  './history-world.html',
  './history-culture.html',
  './joshua.html',
  './judges.html',
  './samuel.html',
  './kings.html',
  './chronicles.html',
  './return.html',
  './offices.html',
  './confessions.html',
  './creeds.html',
  './compare.html',
  './memory.html',
  './guide.html',
  './sources.html',
  './manifest.json',
  './icon.svg',
  './assets/site.css?v=20261226-v8',
  './assets/site.js?v=20261226-v8',
  './assets/verse.js?v=20261226-v8',
  './assets/data/search-index.json'
];

self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(VERSION).then(function (c) {
    return Promise.all(PRECACHE.map(function (rel) {
      return c.add(new Request(u(rel), { cache: 'reload' })).catch(function () {});
    }));
  }).then(function () { return self.skipWaiting(); }));
});

self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (k) { return k.indexOf('ot-hb-') === 0 && k !== VERSION; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});

function put(req, res) {
  if (!res || !res.ok || res.type === 'opaque') return res;
  var copy = res.clone();
  caches.open(VERSION).then(function (c) { c.put(req, copy); }).catch(function () {});
  return res;
}

self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET') return;
  var url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  if (url.href.indexOf(SCOPE) !== 0) return;
  if (/\/sw\.js$/.test(url.pathname)) return;

  if (req.mode === 'navigate') {
    e.respondWith(fetch(req).then(function (res) { return put(req, res); }).catch(function () {
      return caches.match(req, { ignoreSearch: true }).then(function (hit) {
        return hit || caches.match(u('./index.html')) || caches.match(u('./')) || Response.error();
      });
    }));
    return;
  }
  e.respondWith(caches.match(req).then(function (hit) {
    var net = fetch(req).then(function (res) { return put(req, res); }).catch(function () { return hit || Response.error(); });
    return hit || net;
  }));
});
