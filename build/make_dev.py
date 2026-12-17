#!/usr/bin/env python3
"""Make the test copy of the site: build/make_dev.py SOURCE.html → dev/index.html (no-breakers.com/dev/).
Same sheet and script as the live site, hidden from Google, a DEV ribbon on every page, no visit counting.
Promote = copy SOURCE.html over the live index.html (keeping the live page's pre-rendered card list)."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "index.html"), encoding="utf-8").read()
s = src
# pictures live in the site's top folder
s = s.replace('url("header.jpg")', 'url("/header.jpg")')
s = re.sub(r'"(headers/[^"\s]+|logo-badge\.png|logo-full\.png|share\.png|icon-[\w-]+\.png)"', r'"/\1"', s)
s = re.sub(r'"(rips/[^"\s]+)"', r'"/\1"', s)   # box rip photos (RIPS list) also live in the top folder's rips/
# hidden from Google, not counted as visits, no canonical pointing at the live site
s = s.replace('<meta name="viewport"', '<meta name="robots" content="noindex,nofollow">\n<meta name="viewport"', 1)
s = re.sub(r'<link rel="canonical"[^>]*>\n?', '', s)
s = re.sub(r'<!-- Cloudflare Web Analytics.*?End Cloudflare Web Analytics -->\n?', '', s, flags=re.S)
s = re.sub(r'<title>', '<title>[DEV] ', s, count=1)
s = s.replace('</body>', '<script>{ const t = document.querySelector("title"), fix = () => { if (!document.title.startsWith("[DEV]")) document.title = "[DEV] " + document.title; }; new MutationObserver(fix).observe(t, { childList: true }); fix(); }</script>\n</body>', 1)
# DEV ribbon
s = s.replace('</body>', '<div style="position:fixed;left:10px;bottom:10px;z-index:9999;padding:6px 12px;border-radius:999px;background:#d64545;color:#fff;font:800 13px system-ui,sans-serif;letter-spacing:.08em;box-shadow:0 4px 12px rgba(0,0,0,.35);pointer-events:none">DEV · test copy</div>\n</body>', 1)
os.makedirs(os.path.join(ROOT, "dev"), exist_ok=True)
open(os.path.join(ROOT, "dev", "index.html"), "w", encoding="utf-8").write(s)
print("dev/index.html written")
