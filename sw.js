/* Minimal service worker so the scanner apps count as installable apps
   (Chrome "Install app", PWABuilder). It caches nothing on purpose:
   every page and the sheet always load fresh, so updates show right away. */
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', () => {});
