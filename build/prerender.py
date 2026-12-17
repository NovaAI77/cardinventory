#!/usr/bin/env python3
"""Pre-render the inventory into index.html and rebuild sitemap.xml, so search engines
(and AI search) can read every card without running JavaScript.

Runs on GitHub every hour (.github/workflows/prerender.yml). It reads the sheet's CSV link
from index.html, writes a plain list of bins and cards between the PRERENDER markers inside
<div id="out">, and lists every player, team, tier and bin page in sitemap.xml.
The page's own script replaces the list with the interactive version when it loads.
"""
import csv, datetime, html, io, os, re, sys, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX, SITEMAP = os.path.join(ROOT, "index.html"), os.path.join(ROOT, "sitemap.xml")
START, END = "<!-- PRERENDER:START -->", "<!-- PRERENDER:END -->"
SEP = re.compile(r"\s*[›>|]\s*")
esc = lambda v: html.escape(str(v or ""), quote=True)

def const(src, name):
    m = re.search(r'^const ' + name + r' = "([^"\n]*)"', src, re.M)
    return m.group(1) if m else ""

def flat_price(bin_name):
    s = SEP.split(str(bin_name))[-1]
    found = re.findall(r"\$\s*\d+(?:\.\d+)?", s)
    if len(found) != 1 or re.search(r"\+|&|\bup\b|\bplus\b|\bor more\b|\bover\b|\bunder\b", s, re.I):
        return None
    return float(re.sub(r"[^\d.]", "", found[0]))

def money(v):
    return "" if v is None else "$" + (("%.2f" % v) if v % 1 else str(int(v)))

def tier_min(b):
    m = re.search(r"\$\s*(\d+(?:\.\d+)?)", SEP.split(b)[0])
    return float(m.group(1)) if m else 1e9

def rip_list(src):
    """The box rips in index.html's RIPS list (id, box, hit), only when RIPS_PAGE is on."""
    if not const(src, "RIPS_PAGE"):
        return []
    m = re.search(r"^const RIPS = \[(.*?)^\];", src, re.M | re.S)
    if not m:
        return []
    out = []
    for entry in re.findall(r"\{(.*?)\}\s*,?\s*$", m.group(1), re.M | re.S):
        f = dict(re.findall(r'\b(id|box|hit)\s*:\s*"((?:[^"\\]|\\.)*)"', entry))
        if f.get("id") and f.get("box"):
            out.append(f)
    return out

def main():
    src = open(INDEX, encoding="utf-8").read()
    if START not in src or END not in src:
        sys.exit("index.html has no PRERENDER markers")
    url = const(src, "SHEET_CSV_URL")
    site = (const(src, "SITE_URL") or "https://" + open(os.path.join(ROOT, "CNAME")).read().strip()).rstrip("/")
    if not url:
        sys.exit("no SHEET_CSV_URL")
    raw = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "prerender"}), timeout=60).read().decode("utf-8")
    rows = list(csv.DictReader(io.StringIO(raw)))
    if not rows or "Bin" not in rows[0]:
        sys.exit("sheet didn't load (no Bin column) — leaving the page as it is")
    cards = []
    for r in rows:
        r = {k.strip(): (v or "").strip() for k, v in r.items() if k}
        b = re.sub(r"\s+", " ", r.get("Bin", ""))
        if not b or r.get("Qty", "") == "0" or re.search(r"\bebay\b", b, re.I) or re.match(r"winner|battle", b, re.I):   # Winner / Battle bins = MVP Battles prizes and deck, not for sale
            continue
        if not (r.get("Player") or r.get("Card #") or r.get("Notes")):
            continue
        try:
            price = float(re.sub(r"[^\d.]", "", r.get("Price", "")))
        except ValueError:
            price = flat_price(b)
        r["Bin"], r["_price"] = b, price
        cards.append(r)
    cards_only = [r for r in cards if not re.match(r"merch\b", r["Bin"], re.I)]
    bins = sorted({r["Bin"] for r in cards}, key=lambda b: (bool(re.match(r"merch\b", b, re.I)), tier_min(b), b.lower()))
    prices = [r["_price"] for r in cards_only if r["_price"]]
    q = lambda k, v: "?" + k + "=" + urllib.parse.quote(v, safe="")
    out = [f'<div class="pre">',
           f'<p class="pre-sum"><b>{len(cards_only)} hockey cards in stock</b>' + (f', from {money(min(prices))}' if prices else '') +
           f', in {len(bins)} bins. Every card is a single you can see before you buy. <a href="?all">Browse all cards</a>.</p>']
    for b in bins:
        items = sorted([r for r in cards if r["Bin"] == b], key=lambda r: (r.get("Player") or "").lower())
        fp = flat_price(b)
        out.append(f'<section class="pre-bin"><h2><a href="{q("bin", b)}">{esc(b)}</a></h2><p>{len(items)} card{"s" if len(items) != 1 else ""}' + (f', {money(fp)} each' if fp is not None else '') + '</p><ul>')
        for r in items:
            who = r.get("Player") or r.get("Notes") or "Card"
            what = " ".join(x for x in [r.get("Year"), r.get("Set"), ("#" + r["Card #"]) if r.get("Card #") else ""] if x)
            team = r.get("Team", "")
            link = f'<a href="{q("player", r["Player"])}">{esc(who)}</a>' if r.get("Player") and not re.match(r"merch\b", b, re.I) else esc(who)
            out.append(f'<li>{link}' + (f' — {esc(what)}' if what else '') + (f' ({esc(team)})' if team else '') + (f' — {money(r["_price"])}' if r["_price"] else '') + '</li>')
        out.append('</ul></section>')
    rips = rip_list(src)
    if rips:
        out.append('<section class="pre-bin"><h2><a href="?rips">Fresh rips</a></h2><p>Boxes I opened. Buy just the singles you want.</p><ul>')
        for r in rips:
            out.append(f'<li><a href="{q("rip", r["id"])}">{esc(r["box"])}</a>' + (f' — big hit: {esc(r["hit"])}' if r.get("hit") else '') + '</li>')
        out.append('</ul></section>')
    out.append('</div>')
    block = START + "\n" + "\n".join(out) + "\n" + END
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: block, src, flags=re.S)
    if new != src:
        open(INDEX, "w", encoding="utf-8").write(new)
        print(f"index.html: {len(cards)} cards in {len(bins)} bins")
    # sitemap: every page that has cards
    today = datetime.date.today().isoformat()
    uniq = lambda vals: sorted({v.strip() for v in vals if v and v.strip()}, key=str.lower)
    players, teams = uniq(r.get("Player") for r in cards_only), uniq(r.get("Team") for r in cards_only)
    tiers = uniq(SEP.split(r["Bin"])[0] for r in cards if len(SEP.split(r["Bin"])) > 1)
    urls = [("", "1.0"), ("?all", "0.8"), ("?stats", "0.5"), ("?stats&tab=team", "0.5"), ("?stats&tab=predict", "0.5"), ("?other", "0.5"), ("?trivia", "0.4"), ("?battle", "0.4"), ("?stars", "0.7")]
    if rips:
        urls += [("?rips", "0.7")] + [(q("rip", r["id"]), "0.8") for r in rips]
    urls += [(q("tier", v), "0.8") for v in tiers] + [(q("player", v), "0.7") for v in players] + [(q("team", v), "0.6") for v in teams] + [(q("bin", v), "0.6") for v in bins]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(
        f"  <url><loc>{html.escape(site + '/' + u)}</loc><priority>{p}</priority></url>" for u, p in urls) + "\n</urlset>\n"
    old = open(SITEMAP, encoding="utf-8").read() if os.path.exists(SITEMAP) else ""
    if re.sub(r"<lastmod>[^<]*</lastmod>", "", old) != xml:
        open(SITEMAP, "w", encoding="utf-8").write(xml)
        print(f"sitemap.xml: {len(urls)} pages")

if __name__ == "__main__":
    main()
