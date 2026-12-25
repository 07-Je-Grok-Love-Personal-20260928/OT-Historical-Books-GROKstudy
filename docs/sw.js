/* 旧约历史书 GROKstudy · v7 offline cache. All paths are relative to the registration scope,
   so the same file works at the domain root (Surge / Netlify) and under a sub-path (GitHub Pages). */
'use strict';
var VERSION = 'ot-hb-v7-20261224';
var SCOPE = self.registration.scope;
var PAGES = ['index','bible','history','history-geo','history-world','history-culture','joshua','judges','samuel','kings','chronicles','return','confessions','creeds','compare','memory','sources'];
function u(rel) { return new URL(rel, SCOPE).href; }
var PRECACHE = [
  './', './index.html', './manifest.json', './icon.svg',
  './assets/site.css?v=20261224-v7', './assets/site.js?v=20261224-v7', './assets/verse.js?v=20261224-v7',
  './assets/data/search-index.json'
].concat(PAGES.filter(function (p) { return p !== 'index'; }).map(function (p) { return './' + p + '.html'; }))
 .concat(PAGES.map(function (p) { return './assets/data/rcuv/' + p + '.json'; }));

self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(VERSION).then(function (c) {
    return Promise.all(PRECACHE.map(function (rel) {
      return c.add(new Request(u(rel), { cache: 'reload' })).catch(function () { /* one missing file must not fail install */ });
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
  if (url.origin !== self.location.origin) return;          /* third-party map tiles: pass through */
  if (url.href.indexOf(SCOPE) !== 0) return;                  /* outside this site's scope */
  if (/\/sw\.js$/.test(url.pathname)) return;

  if (req.mode === 'navigate') {
    /* network-first for pages, fall back to cache (then home) when offline */
    e.respondWith(fetch(req).then(function (res) { return put(req, res); }).catch(function () {
      return caches.match(req, { ignoreSearch: true }).then(function (hit) {
        return hit || caches.match(u('./index.html')) || caches.match(u('./')) || Response.error();
      });
    }));
    return;
  }
  /* stale-while-revalidate for same-origin static assets, JSON and scripts */
  e.respondWith(caches.match(req).then(function (hit) {
    var net = fetch(req).then(function (res) { return put(req, res); }).catch(function () { return hit || Response.error(); });
    return hit || net;
  }));
});
