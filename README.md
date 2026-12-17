# Card Bin Inventory — v8.15

*Released December 17, 2026. See `CHANGELOG.md` for what's new.*

A free inventory system for trading cards kept in bins:

- **Public site** (`index.html`), two ways:
  - **On phones (for shows):** every bin and what's in it. Each bin has a QR code; scanning it opens that bin's list, grouped by team. Buyers can flip through a whole bin photo by photo, add cards to a cart and send you a request.
  - **On computers (the shop):** a top bar with search, an **All cards** page, a filter sidebar (team, price, year, photo, highlight video, bin), a sortable table or photo grid, **player pages**, **team pages**, **star showcases**, a cart that stays open on the right, **Just added**, a footer and share previews.
  - Sold-out cards hide automatically, and held cards show "On hold". Cards with a highlight video get a **▶ Highlight** button.
- **Google Sheet**: holds the inventory. Edit it like any spreadsheet.
- **AI scanner app** (`addAI.html`): for your phone.
  - **Add**: photograph a card, Claude identifies it, and one tap (or auto-add) puts it in the sheet with its photo.
  - **Sold**: find a card by search or photo, mark it sold, and the sale is logged to a private sheet with today's total.
  - **Requests**: buyers' cart requests, with Hold / Sold / Cancel (one at a time or select several), and a ready-to-send PayPal message.
  - **Batch**: add a whole stack at once from a card scanner (Epson FastFoto) or flatbed scans, with a price for all, duplicate merging and AI card finding.
- **🏒 Cards menu in the sheet**: tidy up (sort, team colours, filters) and fill in missing teams with AI.

Your password and API key live only in the Google Sheet's script, never in these files.

---

## Files

| File | Goes where | What it is |
|---|---|---|
| `index.html` | GitHub | Public inventory site and QR labels |
| `addAI.html`, `manifest-ai.webmanifest`, `icon-ai-192.png`, `icon-ai-512.png`, `icon-ai-maskable-512.png` | GitHub | AI scanner app |
| `header.jpg` | GitHub (optional) | Header picture for the site. Without it, the built-in pixel arena shows. |
| `logo-badge.png`, `logo-full.png` | GitHub (optional) | Your logo: the round badge in the header and browser tab, and the full logo on QR labels. Without them, a built-in puck badge shows. |
| `sw.js` | GitHub | Makes the app installable (caches nothing) |
| `jsqr.min.js` | GitHub, next to `addAI.html` | QR code reader for highlight videos (used when the phone has no built-in reader). Apache 2.0 licence. |
| `build/prerender.py` | GitHub | Writes the card list into `index.html` as plain HTML and rebuilds `sitemap.xml`. Run every hour by the workflow below. |
| `.github/workflows/prerender.yml` | GitHub | The hourly job (Actions → **Pre-render inventory**) that runs `build/prerender.py` and commits only when something changed |
| `build/make_dev.py` | GitHub | Builds the test copy of the site, `dev/index.html` (see **Dev copy and promote**) |
| `sitemap.xml` | GitHub (made by the hourly job) | Every player, team, tier and bin page for Google. Don't edit it by hand. |
| `robots.txt` | GitHub | Keeps the scanner app and `/dev/` out of Google and points to the sitemap |
| `dev/` | GitHub | The test copy: `dev/index.html` (no-breakers.com/dev/), `dev/match/` (Rink Match test copy and its pictures) and any picture being tested, like `dev/shipping.png` |
| `match/` | GitHub | Rink Match, the card matching game (`match/index.html`) and its six pictures |
| `headers/`, `icon-512.png` | GitHub | Team header pictures and the site icon |
| `CNAME` | GitHub (made by GitHub) | Holds your domain name for GitHub Pages. Leave it there. |
| `share.png` | GitHub (optional) | The picture shown when your link is shared on Facebook, Discord, texts… |
| `apps-script.gs` | Google Sheet's Apps Script. **Never GitHub.** | Adds and sells cards, saves photos, logs sales, calls Claude |
| `CHANGELOG.md` | Read it | What changed in each version |
| `ANDROID.md` | Read it | Options for putting the app on Android |
| `assetlinks.example.json` | Only for option B2 in `ANDROID.md` | Removes the address bar in a packaged Android app |

## Dev copy and promote

Every change goes to the **dev copy first**: **no-breakers.com/dev/**. It uses the same sheet as the live site, has a red **DEV · test copy** ribbon, is hidden from Google and doesn't count visits.

- **Build the dev copy:** `python3 build/make_dev.py path/to/your-edited-index.html` writes `dev/index.html`. Commit and push it, then check it at /dev/.
- **Promote** (make it live): copy your edited page over `index.html`, but keep the live page's block between `<!-- PRERENDER:START -->` and `<!-- PRERENDER:END -->` (the hourly job wrote it), bump the version comment at the top (`<!-- Card Bin Inventory vX -->`), rebuild the dev copy, then commit and push.
- **Always `git pull` first.** The hourly job commits `index.html` and `sitemap.xml` on its own.
- **Pictures** follow the same rule: test them under `dev/` (for example `dev/shipping.png`, `dev/match/skates.png`), and promote copies them to the live folder.

## Developer tools and hourly updates

You don't need these to run the site. They're for when you change the code.

```
python3 build/prerender.py                 # refresh the card list in index.html and sitemap.xml now
python3 build/make_dev.py index.html       # build dev/index.html from a page
```

- `prerender.py` reads the sheet's CSV link from `index.html`, so there's nothing to set up.
- On GitHub it runs **every hour** (at :23) from `.github/workflows/prerender.yml`. It commits only when the cards changed, then asks GitHub Pages to publish.
- To run it right now: **Actions → Pre-render inventory → Run workflow**.

---

## 1. Google Sheet

1. Create a sheet. Row 1 headers: `Bin | Year | Set | Player | Card # | Qty | Price | Notes`.
   - **Bin must be column A.** Only Bin is required; other columns are optional and can be renamed.
   - A `Photo` column is added automatically the first time a photo is saved.
2. One row per card. To make a bin appear in the app's bin list before it has cards, add a row with only the bin name.
3. Pricing: for bins where every card costs the same, put **one** price in the bin name, e.g. `A1 - $5`. A name with a range or "and up" (`$20+`, `H1 - $20 - $100`, `H2 - $100 & Up`) never sets a price. For individually priced cards, fill the **Price** column. A card's own price always wins over the bin's.
4. Select all, then **Format → Number → Plain text**. This keeps card numbers like `US285` intact.
5. **Share → General access → Anyone with the link → Viewer.** Never Editor. Then click **Share → ⚙ gear** and untick **"Viewers and commenters can see the option to download, print, and copy"**, so nobody can copy your sheet (and its script).
6. Copy the sheet's ID from its address: `docs.google.com/spreadsheets/d/`**`THIS-PART`**`/edit`.

Don't put private info (what you paid, buyer names) in this sheet. Anyone with the link can read every tab. Sales go to a separate private sheet (step 4).

## 2. Point the pages at your sheet

In `index.html` and `addAI.html`, set this line near the top:

```
const SHEET_CSV_URL = "https://docs.google.com/spreadsheets/d/YOUR-SHEET-ID/gviz/tq?tqx=out:csv&headers=1";
```

Optional, in `index.html` only: `const BRAND = "Your_Handle";` shows your handle as a logo on every page and on the QR labels. Leave it empty for no logo.

## 3. Host on GitHub Pages

1. Create a new **public** repository (e.g. `cardinventory`).
2. **Add file → Upload files**: everything except `apps-script.gs`, the `.md` files and `assetlinks.example.json`. Upload to the top level, not a folder.
3. **Settings → Pages → Deploy from a branch → main → / (root) → Save.**
4. After a minute your site is at `https://YOURNAME.github.io/cardinventory/`.

## 4. Apps Script

1. In the sheet: **Extensions → Apps Script**. Replace everything with `apps-script.gs`. **Save.**
2. **⚙️ Project Settings → Script Properties**, add:
   - `APP_PASSWORD`: a long password only you know.
   - `ANTHROPIC_API_KEY`: from console.anthropic.com → API Keys (starts with `sk-ant-api`).
3. Choose **`setup`** next to **▷ Run**, click **Run**, and allow every permission it asks for (Drive for photos, Sheets for the sales log, external service for Claude). **Check every box.** This also creates:
   - a Drive folder **Card Inventory Photos**, viewable by anyone with a link, so buyers see photos (up to 4 per card, stored space-separated in the Photo column)
   - a private sheet **Card Sales (private)**
4. **Deploy → New deployment → ⚙️ → Web app**. Set Execute as **Me** and Who has access **Anyone**, then **Deploy**. If Google warns, choose **Advanced → Go to project**. Copy the URL ending in `/exec`.
5. When you change the code later: **Deploy → Manage deployments → ✏️ → New version → Deploy**. The URL stays the same.

> **Golden rule:** saving the script does *not* change what's live. Every time you paste new code, do **Deploy → Manage deployments → ✏️ → New version → Deploy**. Adding or changing Script Properties (password, keys) needs no deploy.

**Claude API credits:** console.anthropic.com → **Add funds** ($5 minimum, separate from any Claude subscription). Keep auto-reload **off** so you can never be charged more than your balance. Each card costs roughly $0.0003 with the default Haiku model. To use Sonnet for better accuracy, change `MODEL` in the script.

## 4b. eBay prices (optional)

The AI app can show eBay prices for each card:

- **eBay sold ↗ button:** opens eBay's real *sold* listings for the identified card. Always available, no setup.
- **"Look up eBay price" switch:** fills **Price** with the *median asking price* of current Buy It Now listings, and shows the count and typical range. eBay only lets approved partners read sold prices through its API, so this uses current listings. Asking prices usually run a bit above what cards actually sell for.
  - In flat-price bins (a name like `A1 - $5`) it only shows the eBay number and doesn't change Price. Bins like `$20+` get the price filled in.
  - Raw cards ignore graded slabs and lots. If Notes has a grade like `PSA 9`, slabs are included.

**Setup (free, about 10 minutes):**
1. Sign up at **developer.ebay.com** (Join). Approval can take up to a business day.
2. Go to **Hi, name → Application Keysets → Create a keyset**, and choose **Production**.
3. eBay asks about **Marketplace Account Deletion notifications** before turning on production keys. Choose the **exemption** ("I do not persist eBay data"). This app only shows a price and never stores eBay user data.
4. Copy the **App ID (Client ID)** and **Cert ID (Client Secret)** from the Production keyset.
5. In Apps Script, go to **⚙️ Project Settings → Script Properties** and add `EBAY_CLIENT_ID` and `EBAY_CLIENT_SECRET`.
6. **Deploy → Manage deployments → ✏️ → New version → Deploy.**
7. In the app, open **Settings → Test & save**. It should say "AI is ready · eBay ready". Then turn on **Look up eBay price**.

## 4c. Cart and card requests (optional)

Buyers can tap **Add** on cards in any bin, review a cart with totals, and send a request with their name and phone or email. **Nothing is charged online.** You get an email, and the request appears in the app's **Requests** tab, where you can:
- **Sold ✓**: marks every card in the request sold (inventory and sales log update)
- **Hold**: reserves the cards. They show **On hold** on your site and can't be requested by anyone else. A **Held** column is added to your sheet automatically.
- **Cancel**: closes it and releases any held cards

Requests are stored in a **Requests** tab inside your private **Card Sales (private)** sheet.

**Setup:**
1. Paste the current `apps-script.gs`, **Save**, then run **`setup`** once and allow the new **send email** permission.
2. **Deploy → Manage deployments → ✏️ → New version → Deploy.** The URL stays the same.
3. In `index.html`, set `const REQUEST_URL = "…/exec";` to that same Web app URL. **Don't put your password anywhere in `index.html`.** Requests don't need it, and everything else still does.
4. Upload `index.html` and `addAI.html` to GitHub.

**Getting paid (PayPal):** set `const PAYPAL_ME = "YourName";` in `index.html`, using the part after `paypal.me/`, and enter the same name in the app under **Settings → PayPal.Me name**. When a request comes in, open it in the **Requests** tab, check the **Cards** amount (fill it in for cards priced on request) and type the **Shipping**. Then tap **Text buyer** or **Email buyer**. Your Messages or email app opens with the cards, subtotal, shipping, total and a PayPal link for the exact amount, ready to send. The cards are put **on hold** automatically. Tap **Sold ✓** once the payment arrives. If you'd rather buyers pay straight away with no shipping, set `const PAY_RIGHT_AWAY = true;` in `index.html`.

**Built-in protection:** prices and stock are always re-checked against your sheet, so buyers can't change prices. Requests are capped at the stock you have, and text is stored safely. A hidden trap field stops simple bots, with a limit of 40 requests an hour overall and 4 per contact. Your `/exec` URL is visible in the site's code, but every other action still needs your password.

**Things to know:** a new request doesn't reserve anything until you tap **Hold**. Two buyers can request the same card, and whoever you hold first gets it. The app warns you if a hold couldn't reserve a card.

## 5. Phone

1. Open `https://YOURNAME.github.io/cardinventory/addAI.html`.
2. Enter the `/exec` URL and your password, then tap **Test & save**. You should see "Connected — AI is ready".
3. Install it:
   - **Android:** Chrome ⋮ → **Install app** (or Add to Home screen). See `ANDROID.md` for other options.
   - **iPhone:** Safari Share → **Add to Home Screen**.

### Using the AI app

- **Add:** pick **📷 Camera** or **🖼 Gallery** at the top (remembered), then tap **Front** to take or choose a photo, and optionally the **Back**, which helps with year and number. Or tap **📁 Upload photos** to pick up to 4 at once (front, back, then extras). For the sharpest results, take photos with your phone's camera app in good light, then choose them here. Two more slots (**Photo 3**, **Photo 4**) take close-ups like corners, a serial number or a slab label. Only front and back go to the AI. All four are saved, and buyers can swipe through them on your site. Check the fields, then tap **Add to sheet**. The bin stays selected between cards. Adding the same card again raises its Qty instead of duplicating it.
- **Auto-add when sure:** when the AI reports high confidence, it saves after a 3-second countdown. Tap **Stop** to cancel. With the eBay lookup on, it waits for the price first.
- **eBay:** see step 4b.
- **Requests:** buyer requests from your site (step 4c). A red badge shows new ones.
- **Sold:** search, or tap **📷 Find** and photograph the card. Tap the card, set the quantity and price, then tap **Mark sold**. Qty drops by one; at 0 the card hides from the public site. The sale is logged to **Card Sales (private)**. The top of the screen shows today's cards and total.

### What buyers see on your site

- **Home page:** a tile for every bin, each with a random hockey drawing, plus a search box that looks through every bin.
- **Bin page** (what a QR code opens): a list with name, set, number, year, price and a photo thumbnail. A small number on the thumbnail means the card has more photos.
- **Photo viewer:** tap a photo. Arrows, swipes, or tapping the photo step through that card's photos and then on to the next card in the bin. The card's name, price and **Add to cart** sit under the photo. Closing it goes back to the list, scrolled to the last card viewed.
- **Next / previous bin:** buttons at the bottom of each bin page, or a firm swipe left or right on a phone.
- **Cart:** **Add** buttons, a cart bar with the running total, and a request form (step 4c).

## 6. QR labels

Open `https://YOURNAME.github.io/cardinventory/?labels` and print. Each code links to `…/?bin=BIN NAME`. Contents update from the sheet automatically. Reprint only if you rename a bin or move the site.

---

## 6b. An eBay bin (optional)

For cards you've listed on eBay: put them in a bin named **EBAY**, and add a column called **Link** to row 1 of your sheet. Paste each card's eBay listing address into its Link cell. On the site, that bin shows a **View on eBay ↗** button for each card instead of Add, and it isn't printed on the QR labels. When a card sells on eBay, set its Qty to 0 or delete the row.

## 6c. Adding a stack of cards (Batch tab)

For a card scanner such as the Epson FastFoto: scan a stack to a folder on your computer, then open the app on that computer (`/addAI.html`) and go to the **Batch** tab.

1. Type or pick the **bin** the cards go in.
2. Tap **Choose folder** (or **Choose pictures**) and pick the scans. Fronts and backs pair up by name: FastFoto saves the back of `FastFoto_0001.jpg` as `FastFoto_0001_b.jpg`. If you turned on FastFoto's enhanced copies (`_a`), those are used as the fronts.
3. Tap **Read all with AI** (tap twice to confirm). It reads 3 cards at a time. Each card is one AI read on your Anthropic credits.
4. Check the list and fix anything wrong. Cards it couldn't read are marked in red; type them in, or remove them with ×.
5. Tap **Save all**. Each card goes into the sheet with its front and back photos. Duplicates already in that bin just get their quantity raised.

Tip: in FastFoto's settings, turn on **Scan the back of my photos** (card backs always have printing, so they'll all be scanned) and set the file format to **JPEG**. Up to 200 cards at a time.

**Flatbed scanner:** open **📠 Scanned several cards at once on a flatbed?** on the Batch tab. Lay cards on the glass with space between them on a dark background (lid open, or black paper over them), scan the fronts, flip each card over in place, scan the backs, tap **🗂 Pick both scans** and select both files (older = fronts, newer = backs; **⇅ Swap** if needed), then tap **Cut out the cards**. On a laptop with a USB scanner, use the scanner's own software (HP Scan / Windows Scan / Image Capture): colour JPEG, 300 dpi, whole glass, auto-crop off. White-bordered cards need the dark background so their edges can be found.

## 6d. Teams

Add a column called **Team** to row 1 of your sheet (or let the app add it the first time it saves a card with a team). The AI fills in the team when it reads a card; you can also type it. On the site, each bin page groups its cards by team with buttons on top to jump to one. Cards with no team show under "Other". This needs the v5.3 `apps-script.gs`: paste it into Apps Script, save, then Deploy → Manage deployments → ✏️ → New version → Deploy.

To fill in teams for cards you already have, open Apps Script, pick **fillTeams** in the function menu at the top, and click **Run**. It looks up each card's team from its year, set and player (no rescanning), then logs how many it filled. If it says it paused, click Run again. Check a few afterward, especially players who were traded.

**Tidy up the sheet:** after updating the Apps Script, reload your Google Sheet. A **🏒 Cards** menu appears at the top. **Tidy up sheet** sorts your cards (bin → team → player), styles the header, adds stripes and filter buttons, and colours each team in its own colours. **Fill in missing teams (AI)** does the same as running fillTeams. The first time, Google asks you to allow the script; click through and allow it.

**Where request emails go:** by default, to the Google account that owns the Apps Script. To use another address, add a Script Property named `NOTIFY_EMAIL` with that address (Project Settings → Script Properties → Add script property). No redeploy needed for property changes.

## 6e. Desktop version, footer and share previews

On a computer the site gets a top bar, a filter sidebar, a sortable table or photo grid, an All cards page (`?all`) and a cart that stays open on the right. Phones are unchanged.

- **Footer text:** edit `ABOUT` (your story) and `SHOWS` (where to find you) near the top of `index.html`. Leave one as `""` to hide it.
- **Share previews:** upload `share.png` next to `index.html`. The `og:` lines near the top of `index.html` must use your full site address (e.g. `https://yourname.com/share.png`).
- **Just added:** new cards get an **Added** date automatically (v5.4 Apps Script). The strip appears once at least 3 cards have one.

## 6e2. Price tiers (bins inside bins)

Name a bin **Tier › Category** in the Bin column, e.g. `$3-$5 › Sizzle Reels $5`, `$3-$5 › Inserts`, `$5-$20 › Rookies`, `$20 & Up › Young Guns`. (`>` or `|` work too if › is hard to type. The site shows ›.)

- **Home page:** one tile per tier ($3-$5, $5-$20, $20 & Up), sorted by price, showing card and bin counts. Bins without a › (MISC, eBay, Merch, old-style "A1 - $3") stay as their own tiles after the tiers.
- **Tier page** (`?tier=$3-$5`): that tier's bins as tiles. On computers, all its cards are listed below with the usual filters.
- **Bin page:** shows the category name, with a "‹ $3-$5" link back to the tier.
- **Pricing:** only the part **after ›** counts. `$3-$5 › Sizzle Reels $5` prices every card in it at $5. `$3-$5 › Inserts` has no price, so each card needs its own **Price**. A card's own Price always wins.
- **After renaming bins:** nothing to do. Within the hour the pre-render job rebuilds the card list and `sitemap.xml`, so Google drops the old bin pages and finds the new ones. To do it right away: **Actions → Pre-render inventory → Run workflow** (or run `python3 build/prerender.py` and push).
- **Moving cards:** change the Bin cells in the sheet (Find and replace works: Ctrl+H, e.g. "A1 - $3" → "$3-$5 › Base $3"), or use the scanner app's Edit. Reprint QR labels from `?labels` afterwards.

## 6f. Highlight videos

Cards with a QR code that links to a highlight clip (like Upper Deck Sizzle Reel → NHL.com) are picked up automatically: the scanner reads the QR code from the photo and fills in **Video**. Upload `jsqr.min.js` next to `addAI.html`. Computers running Chrome on Windows have no built-in QR reader and need it. If it's missing, the app loads a public copy of the same reader. If a Sizzle Reel card's QR code can't be read, the app tells you: take a closer, straight-on photo of the back (out of the toploader if it glares), or paste the link. On the site those cards get a **▶ Highlight** button. You can also paste any NHL.com, YouTube or Vimeo link into the Video column yourself.

## 7. Your own domain name (optional)

**This site:** https://no-breakers.com (registered at GoDaddy). The app is at https://no-breakers.com/addAI.html and the labels at https://no-breakers.com/?labels.

GitHub Pages can serve the site at a domain you own (about $10–20 a year from a registrar).

1. Buy the domain, e.g. `yourcards.com`.
2. **GitHub first:** in the repository, go to **Settings → Pages → Custom domain**, type the domain and **Save**. Do this *before* the DNS step, so nobody else can claim it.
3. **DNS at your registrar:**
   - `www`: a **CNAME** record pointing to `YOURNAME.github.io` (no repository name).
   - Bare domain (`@`): four **A** records: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`.
   - Don't add wildcard (`*`) records.
4. Back in **Settings → Pages**, tick **Enforce HTTPS** once it's offered. It can take up to 24 hours; DNS changes can too.
5. **QR labels** already printed keep working, because GitHub redirects the old `github.io` address. New labels from `?labels` use your domain.
6. **Phone app:** open `yourdomain.com/addAI.html`, enter your Web app URL, password and PayPal.Me name in **Settings** again (the phone treats it as a new site), then add it to your home screen again.

## 6f2. Editing a card (photos and details)

In the scanner app, open **Sell / Edit**, find the card (type, or 📷 Find by photo), tap it, then tap **✏️ Edit**.
- **Photos:** tap a photo to replace it. ↻ rotates it 90° (tap again for more), ✕ removes it, ★ makes it the cover (first photo), and ＋ adds more (up to 4). You can take a new picture or pick one from your gallery. A rotated photo is saved as a new copy when you tap Save changes.
- **Details:** player, year, set, card #, bin, team, price (blank = the bin's price), qty, notes and highlight link.
- **Save changes** writes straight to your sheet. The site picks it up within a few minutes.
- **🗑 Delete this card** (at the bottom; tap twice) removes the card's row from the sheet. It's not a sale, so nothing goes in the sales log. Use Mark sold for sales. Cards on hold for a buyer request can't be deleted until that request is finished or cancelled.
- Removed or replaced photos stay in your Drive photo folder. They're just no longer linked to the card.

## 6f3. Other Stuff page (merch, links, videos, photos)

`?other`, linked in the top bar and footer, plus a 🎁 tile at the end of the bins on the home page.

**Merch for sale** (prints, jerseys, anything that isn't a card): add it to your **inventory** like a card, with a bin name starting with **Merch**, e.g. `Merch - Prints` or `Merch - Jerseys`.
- Each Merch bin becomes a section on the page. The **Player** column is the item name, **Set** is the size/maker line, **Notes** is the description, plus **Price**, **Qty** and **Photo**.
- It works with the cart, holds, requests, Mark sold and the scanner app's Edit, exactly like cards. You can add merch with the scanner app's Add tab: pick the Merch bin and type the name.
- Merch bins don't show in the card bins, All cards, QR labels or Just added.

**Links, videos and photos:** in the sheet, 🏒 Cards → **Set up the Other Stuff page (Links tab)**. Then one row per thing:

| Type | Title | Link | Text | Photo |
|---|---|---|---|---|
| Social | Instagram | https://www.instagram.com/your_name | New adds and show pics | |
| Video | Bedard OT winner | a YouTube link (plays on the page) | My PSA 10 rookie | |
| Photo | Show table | | Novi, Dec 2026 | a Google Drive photo link (shared "Anyone with the link") |

Social and Link rows become buttons, with icons for Instagram, eBay, YouTube, TikTok, Facebook, X, Whatnot and Threads. Your contact email is added automatically. To hide the page, set `OTHER_PAGE = ""`.

## 6f4. Offers and bundle deals

- **Make offer** shows under Add on cards priced $25 and up. The buyer enters an amount, their name and contact.
  - The script re-checks the card's real price. Offers under 70% are turned down with "Offers on this card need to be at least $X".
  - You get an email titled "Offer from …" (reply goes to the buyer), and the request shows in your scanner app's Requests tab with **[OFFER $X]** in the message.
  - Its total is the offer, so if you accept, send the PayPal link from there. Mark sold logs the offer price.
  - To decline, cancel it. Tap Hold if you want the card held while you talk.
- **Bundle deal:** 5+ cards in the cart = 10% off the cards, applied automatically.
  - At 3–4 cards the cart nudges: "Add 1 more card and save 10%".
  - The discount is shown in the cart, the email and the request total.
  - Shipping is based on the discounted total.
  - Offers don't stack with the bundle deal: an offer is for one card.

## 6f5. 🔎 Grade check (scanner app)

An estimate to help **you** decide which cards are worth sending to PSA. It's never a grade for listings.

**Where:**
- **Add tab:** below the price, using the photos you just took. **Save to card** stores it with the card when you tap Add.
- **Card editor** (Sell / Edit → ✏️ Edit): uses the card's saved front and back. **Save to card**, then Save changes.

**What you get:**
- **Centering, measured by code, not AI:** front and back, left-right and top-bottom (e.g. 60/40, 53/47).
  - You see the photo with the lines it measured: red = card edge, green = inside of the border. If the lines aren't on the border, ignore the numbers.
  - It says "not measured" for full-bleed cards, busy backgrounds or cards in a toploader, instead of guessing.
  - The measured centering caps the estimate using PSA's limits (10 = 55/45 front, 9 = 60/40, 8 = 65/35…).
- **Corners, edges and surface, read by AI** from the photos plus a close-up of each corner. The estimate is a PSA range with a confidence level.
- **Worth grading?** Current eBay asking prices for raw, PSA 9 and PSA 10, against your grading cost (`GRADING_COST` = $25 at the top of the editor code in `addAI.html`), with a verdict.

**Saving:** it goes in the **Grade check** column, e.g. "AI est. PSA 8-9 (medium confidence) · Centering front 60/40… · Corners: front top-left slight wear · 2026-12-14 · by Claude Sonnet 5.5".

**On the site:** the card's ⓘ Info popup shows the result:
- **AI guess grade**, e.g. "PSA 8–9 (medium confidence). An AI estimate from photos, not a professional grade"
- **Centering** and **Corners**
- **Graded with** the AI model, "code-measured centering" and the date

On **showcase** pages (your star players), a graded card also gets a **🔎 AI grade: PSA 8–9** button under its price. It opens the same kind of popup as ⓘ Info, with just the grade details.

To keep a card's result off the site, clear its Grade check cell.

**Check many existing cards at once:** Sell / Edit → **🔎 Grade check all**.
1. Set the minimum price ($25 by default), then tap **Find cards**. It finds cards with photos at that price or more that haven't been checked yet (tick the box to re-check), and shows how many and the rough AI cost.
2. Nothing runs until you tap **Yes, check N cards**. It checks the most expensive first and saves each result to the Grade check column.
3. The list at the end has the best candidates first (✅ worth grading, then 🤔 only if it's a 10). Tap **Details** for the full report. You can Stop at any time.

**Best photos:** out of the toploader, flat, straight-on, even light, no glare. Flatbed scans are ideal.

**Cost:** one AI call per check, a few cents. It uses a stronger model than identify; change it with the optional Script Property `GRADE_MODEL`. Flat photos can't show every surface flaw, so treat it as a sorting tool.

## 6f5b. Reports (scanner app)

In the scanner app, go to **Sell / Edit → 📊 Reports**, pick one, then tap **⬇️ Excel / Sheets** (a .csv file) or **🖨️ Print / PDF**. To save a PDF instead of printing, choose "Save as PDF" in the print window.

- **Full inventory:** every card with bin, player, team, year, set, number, price, qty, value, notes and date added. Totals are at the top.
- **Player stats + my cards:** one row per player you stock, with team, current league, season stats, points in the last 5 games, career numbers, how many of his cards you have, their total value, and the low and high price. The hottest players come first. Merch is left out. The stats come from the Rink Report's Stats tab.
- **Card show sheet:** your cards grouped by bin (cheapest tier first) with prices and a ☐ "sold" box to tick at the table.

The reports are only in the scanner app, behind your password. They're never on the public site.

## 6f6. Google (search engines)

**Readable without JavaScript (v8.12):** search engines and AI search see real text, not just "Loading inventory…".
- **The page title and heading** use the shop name in plain words: `SITE_NAME` ("No Breakers"), `HOME_PAGE_TITLE` and `HOME_TITLE`. `BRAND` is only the logo.
- **"Why No Breakers?"** is a section on the home page. It explains what a break is, what getting skunked means, and why singles avoid it, then gives an About paragraph (Michigan, shipping) and a FAQ. It's plain HTML near the top of `<main>` in index.html, so edit it freely. If you change the facts, change the matching FAQ answers in the `ld-faq` script in `<head>` too.
- **Shop details for Google** (name, Michigan, email, Instagram) are in the `ld-shop` script in `<head>`.
- **Pre-rendered inventory:** every hour, a GitHub Action (`.github/workflows/prerender.yml`, running `build/prerender.py`) reads your sheet and writes the list of bins and cards into index.html as plain HTML, between the `PRERENDER` markers. It also rebuilds **sitemap.xml**, so you no longer need the scanner's sitemap tool. It commits only when something changed. To run it now: **Actions → Pre-render inventory → Run workflow**.


**Built in:**
- Every page sets its own title and description, e.g. "Lane Hutson Cards for Sale — Young Guns, Sizzle Reel | Your_Name" / "12 Lane Hutson cards in stock from $3: …".
- Every page also gets a canonical address and product data (name, photo, price, in stock), so Google can show prices in results.
- `robots.txt` keeps the scanner app out of Google and points to your sitemap.

**Sitemap:** automatic. The hourly pre-render job rebuilds `sitemap.xml` with every player, team, tier and bin page, and commits it when it changes. Don't upload one by hand, or the next run replaces it.
- **Optional backup:** the scanner app's Sell / Edit → **🗺️ Make a sitemap for Google** still works (it needs `SITE_URL` at the top of addAI.html). Use it only if the hourly job is turned off.

**Google Search Console (one-time):**
1. Go to search.google.com/search-console and click **Add property** → **Domain** → type your domain (no https).
2. Google shows a **TXT record**. At GoDaddy: My Products → your domain → **DNS** → **Add New Record** → Type **TXT**, Name **@**, Value = paste Google's text, TTL default → Save.
3. Back in Search Console, click **Verify** (it can take a few minutes, sometimes up to an hour).
4. Open **Sitemaps** (left menu), enter `sitemap.xml`, and click **Submit**.
5. Optional: **URL Inspection** → paste a player page address → **Request indexing** for your best pages.

Results take a few weeks. Check **Performance** in Search Console to see which searches find you.

## 6f7. Visitor stats (Cloudflare Web Analytics, optional)

Free, no cookies, and no DNS change needed. It shows visits, top pages, where visitors came from (Instagram, Google, QR codes), countries and devices.

1. Sign up at dash.cloudflare.com, then go to **Web Analytics → Add a site** and enter your domain.
2. Copy the JS snippet Cloudflare shows.
3. Paste it into `index.html` just above `</body>`. Leave it out of addAI.html, so your own scanning doesn't count.
4. After GitHub updates, open your site once. Stats show up in **Web Analytics** within a few minutes.

The token in the snippet isn't secret; it only says which site the visits belong to. Visitors with ad blockers may not be counted, so the numbers run a little low. To turn it off, delete the snippet.

## 6f7b. Desktop / mobile view switch

Every page has a small **🖥️ Desktop view** / **📱 Mobile view** link, at the corner of the banner and at the end of the footer's Browse list.
- **On a phone:** Desktop view shows the full desktop layout (zoomed out), and Mobile view goes back.
- **On a computer:** Mobile view shows the site in a phone-sized frame, which is handy for checking how it looks on phones, and "Back to desktop view" ends it.

The choice is remembered in that browser until it's switched back. Nothing to set up.

## 6f7c. MVP Battles (card battle game + show giveaway)

The game lives at `?battle`, with a tile on the Other Stuff page. It's three rounds: the player sees their card, picks a stat (points, goals, assists or overall), then the other card flips. It uses your Upper Deck MVP cards from the **Battle Deck** tab and their NHL stats (season stats when both players are active, career otherwise). Ties go to the player.

**At card shows, everyone wins a free card:**
1. **Set up once:** 🏒 Cards → **MVP Battles: set up (tabs + settings)**. It adds the Settings rows (Show mode, Hit odds, Plays per day, Show word) and three tabs, then shows what's loaded. Any time after: **MVP Battles: check my bins**.
   - **Battle Deck** tab (`Year | Set | Player | Card # | Team | Photo`): the game cards (skaters; goalies are skipped). Until it has cards, the game uses all your cards. Its players get NHL stats in the hourly update like the rest.
   - **Prizes** tab (`Pile | Year | Set | Player | Card # | Team | Qty | Notes | Photo`): the sweep prizes. **Pile** is **good** or **hit** (a parallel or insert), picked from a dropdown. Notes is just for you.
   - **Giveaways** tab: the log of every prize (time, code, status pending/claimed, card, phone).
   - Game cards stay out of your inventory, the shop, Google and the sitemap.
2. **Load cards with the scanner:** pick the bin **Battle Deck**, **Prizes · good** or **Prizes · hit**. Batch mode works too. Those cards go to the game tabs, not your inventory; scanning the same prize again adds 1 to its Qty. Fix mistakes right on the tab (game cards don't show in Sell / Edit). Battle Deck cards only use the front photo (the Back slot hides), since the game just needs the player's name. Tick **Crop to the player's face** (shows only for Battle Deck, in single and batch scanning) and the AI also finds the face and saves a headshot in the tab's **Face** column; the game shows it instead of the whole card. Tap **✕ No face** to skip one. You can also paste rows straight into the tabs.
3. **Set your PIN once:** 🏒 Cards → **MVP Battles: set redeem PIN…** (4 digits). It's stored in the script, never in the sheet.
4. **Turn on Show mode:** 🏒 Cards → **MVP Battles: Show mode ON**. It also picks today's code word.
5. **Print the table sign:** open `no-breakers.com/?battle&sign` and print it.
6. **How prizes work:**
   - **0, 1 or 2 wins:** the screen says **Pick any card from my prize box**, with a prize code. Your prize box is a physical box of base cards at the table, so there's nothing to load or count.
   - **3-0 sweep:** the player picks one of three face-down cards and it flips to their prize: a **hit** at your **Hit odds** (Settings, 1 in N, default 20), otherwise a **good** card. If those piles are empty, it falls back to a pick from the box. More copies of a card make it more likely. The script picks the prize; which card they tap doesn't change it.
   - Every prize screen shows a prize code, a live clock and today's word, so old screenshots stand out.
7. **Hand it over:** tap **For the seller: redeem** on their phone and type your PIN. The claim turns green in **Giveaways**, and for a good or hit card its Qty on the Prizes tab goes down by 1.
8. **After the show:** 🏒 Cards → **MVP Battles: Show mode OFF**. The game keeps working just for fun (no prizes).

**Limits:** one prize per phone per day (Settings → **Plays per day**). Unredeemed sweep prizes hold their card until the end of the day. Keep it free to play with no purchase required.

**Holiday look:** `BATTLE_HOLIDAY` near the top of `index.html`. `"auto"` (default) turns it on Dec 1 to Jan 6: falling snow, red and green colours, wrapped presents for the face-down cards, holiday headlines and a holiday table sign. `"on"` keeps it on, `""` turns it off. `BATTLE_BG` can point to your own background art.

**Testing on the dev site:** open `no-breakers.com/dev/?battle&reset` to forget today's prize on your phone and play for a prize again. It only works on the dev copy. Delete your test rows from **Giveaways** when you're done.

## 6f8. Hockey Trivia (Other Stuff page)

A trivia page that runs itself. It needs the Rink Report stats (section 6g) and at least 6 active players.

- **Daily 5:** five multiple-choice questions a day, made from your Stats and Standings tabs (points and goal leaders, numbers, teams, birthplaces, draft picks, division leaders). After each answer, a link goes to your cards of that player.
- **Guess the player:** a mystery player from your bins. Each miss unlocks a clue (team colours on a jersey, position, season stats, team, number, birthplace, draft). There's a practice round for more.
- **Same every day:** everyone gets the same puzzle each day, and it changes at midnight. Scores, "days in a row" and a **Share score** button (a Wordle-style grid) are saved in the visitor's browser. Nothing is sent to you.

Rename the page with `TRIVIA`, or set it to `""` to hide it.

## 6f9. Sizzle Reels page

`?reels`: every in-stock card with a link in its **Video** column, made for watching. Linked in the top bar, the footer and a 🎬 tile on the home page.
- **Now playing** at the top changes each day. Below it, rows of **Goals**, **Big saves**, **Power plays** and **More highlights**, then **Watch by team**.
- **What the play says** comes from the NHL.com link (for example `…/tor-ott-knies-scores-goal-against-linus-ullmark…` becomes "Scores against Linus Ullmark · TOR vs OTT"). To write it yourself, add a **Play** column to the sheet; what you type there wins.
- Videos are free to watch: each reel says **▶ Watch free**, and the card's price shows separately ("Card $3").
- Rename it with `SIZZLE_PAGE`, or set it to `""` to hide it.

## 6f10. Rink Match (card matching game)

`match/` (no-breakers.com/match/), linked by a 🃏 tile on the Other Stuff page. 12 cards, 6 pairs, with sound (on/off button), moves, time and a best score.
- **Pictures:** as many as you like next to the game, numbered with no gaps: `1.jpg`, `2.jpg`, `3.jpg`… Each game picks 6 at random. The game counts up from `1.jpg` and stops at the first missing number. To swap one, upload a new picture with the same number. About 600 × 840 px (5:7, card shape), under 300 KB each. With fewer than 6, the rest show a "goes here" box. To put a line under a picture, add it to `LABELS` (e.g. `{ 3: "Skates" }`).
- **Test first:** upload new pictures to `dev/match/` and check no-breakers.com/dev/match/ (it also has a **Try my pictures** button that previews pictures without uploading). Promote copies the game and its pictures to `match/`.
- **Your own sounds (optional):** `sounds/flip.mp3`, `match.mp3`, `miss.mp3`, `win.mp3` next to the game (test in `dev/match/sounds/`). MP3, 44.1 kHz, mono is fine, 96–128 kbps, under 50 KB each (`win.mp3` under 150 KB). Flip under 0.3 s, match under 1 s, miss under 0.7 s, win 2–4 s. Cut the silence at the start and keep them about equally loud. A missing file keeps the built-in sound. No NHL goal horns, arena recordings or songs.
- No team logos, crests or player photos on the pictures.
- Rename the tile with `RINK_MATCH`, or set it to `""` to hide it.

## 6f11. Look: ice rink background and game tiles

- **Ice rink background** on every page (light ice with faint blue lines and a red center line; a dark version in dark mode). Showcase player pages keep their jersey background. The colour is `--bg`; the lines are the `body:not(.jersey)` rule.
- **Game tiles** (on the dev copy, not live yet) on Other Stuff (MVP Battles, Rink Match, Hockey Trivia) are light tints with a coloured badge, set per tile with `style="--c:#…"` (Battles red, Rink Match blue, Trivia gold).

## 6f12. Shipping and returns

*On the dev copy, not live yet.* A section on the home page, inside "Why No Breakers?", between About and Questions.
- **Picture:** `shipping.png`, 1080 × 1350 px (4:5), PNG, under about 500 KB, next to `index.html`. Until it's there, a dashed box shows what's needed. Test it at `dev/shipping.png` first. The picture's description carries the whole policy, so Google and screen readers can read it.
- **The rules** (also in the About paragraph and the FAQ): $2 plain envelope (no tracking) or $9 tracked and insured; +$1 for each extra card, up to 9; 10 or more cards ship in a box for $15 flat, tracked and insured. Returns within 24 hours of delivery; the buyer pays return shipping unless the card arrived damaged or isn't as pictured.
- If you change the rules, change the About paragraph, the FAQ answers and the matching answers in the `ld-faq` script in `<head>`, and make a new picture.

## 6g. Rink Report: NHL stats, scores and your news (optional)

The **Rink Report** page (`?stats`, linked in the top bar and footer) shows:
- **News**: your own updates, from the sheet's **News** tab.
- **🔥 Heating up**: your players with 3+ points (goalies: 3+ wins) in their last 5 games. It also shows on the home page on computers.
- **My players this season**: a sortable table of goals, assists, points and the last 5 games, with how many cards you have and your lowest price.
- **Scores**: yesterday and today.
- **Standings**: by division.

Player pages also get a season stat box with the last 5 games, plus a bio "card back" in the team's colours (number, position, height, weight, shoots/catches, age, birth date and place, draft). The ⓘ Info panel shows a "This season" line.

**Turn it on (once):**
1. Paste the new `apps-script.gs` and save. No redeploy is needed for stats, but redeploy anyway if you changed anything else.
2. Reload the Google Sheet, then choose **🏒 Cards → Turn on hourly NHL stats**. Allow what Google asks: it needs permission to run on a timer.
3. Four tabs appear at the end: **Stats**, **Standings**, **Scores** and **News**. Your inventory stays the first tab.

**How it works:** Google fetches the NHL's free public feed (the one nhl.com uses) once an hour and writes it to those tabs. The site reads the tabs, so visitors never call the NHL. If the feed is down, the last good numbers stay.

**Your part:**
- **News tab:** add a row with Date, Headline, Text and an optional Link. The newest shows first, and the site shows four.
- **Wrong player?** Two NHL players can share a name. Paste the right number in the **NHL ID** column: it's the number at the end of the player's nhl.com address, e.g. `nhl.com/player/lane-hutson-8483457` → `8483457`.
- A **-** in NHL ID means "not found, skip". Clear the cell to try again, or type the ID.
- Cards in MISC bins are skipped. A card like "McDavid / Draisaitl" counts for both players, but it has no stat box on the site.
- **Turn it off:** 🏒 Cards → Turn off NHL stats. To hide it on the site, set `RINK_REPORT = ""`.

No NHL logos or player photos are used. The feed is unofficial, so if the NHL changes it someday, the script may need a fix.


**Ultimate Team and Matchup Predictor:** two more tabs on the Rink Report page.
- **🏆 Ultimate Team** (`?stats&tab=team`): visitors draft a starting six (LW, C, RW, two D and a G) from cards in stock, within a budget ($25, $50, $100, $250 or no limit).
  - Each card costs its price.
  - Players get a 45–99 rating from their NHL stats: points per game and +/- for skaters, save % and wins for goalies. Players not in the NHL right now use career stats, minus 8.
  - Forwards can play any forward spot, at −2 or −3 off position. Two or more teammates add up to +3 chemistry.
  - **🪄 Auto-draft** finds the best team for the budget. Visitors can also **🛒 Add team to cart** (when the cart is on) or share the team.
- **🔮 Matchup Predictor** (`?stats&tab=predict`): pick any two teams, or tap an upcoming game, to get win odds, a predicted score and the reasons behind it.
  - It weighs goals for and against, the last 10 games, the probable goalie's save %, home ice, and top scorers who didn't dress in the team's last game.
  - It needs the Teams tab, which the hourly update fills in (the script adds it). Without it, the predictor uses standings only.

**Current league:** the stat box on player pages shows where the player is now.
- **NHL**, or the league and team for players in the minors, juniors or Europe (e.g. "AHL · Rockford IceHogs", "OHL · Saginaw Spirit").
- **Last: league · team (season)** when the player's latest listed season was last year and nothing is listed yet for this one.
- **🏁 Retired** only when he hasn't played anywhere for more than a season. NHL.com marks anyone without an NHL contract "not active", so a player in the KHL shows as "KHL · Dinamo Minsk", not retired.
- It comes from the Stats tab's `League` column, which the hourly update fills in.
## Settings in one place

**Top of `index.html`** (edit on GitHub; keep each setting on one line, with quotes at both ends):

| Setting | What it does |
|---|---|
| `SHEET_CSV_URL` | Your Google Sheet's CSV link |
| `REQUEST_URL` | Your Apps Script `/exec` address (turns on the cart) |
| `PAYPAL_ME`, `PAY_RIGHT_AWAY` | PayPal.Me name; whether buyers pay straight away |
| `BRAND`, `LOGO_BADGE`, `LOGO_FULL` | Your handle and logo images |
| `MISC_LIST` | Bullet list printed on MISC bin labels |
| `CONTACT_EMAIL` | "Email us" link in the cart and footer |
| `ABOUT`, `SHOWS` | Footer text: your story, where to find you |
| Fonts | Set in the `<link>` near the top (Google Fonts) and the "Fonts:" block at the end of the styles. Name: Faster One · headings: Alfa Slab One · text: Barlow |
| Colours | The "Theme:" block at the end of the styles: `--bg`, `--ink` and friends are the slate neutrals; `--cta` is the Add-button colour. The header photo fade is `.top::after`. Team pages swap in team colours automatically. |
| `HOME_TITLE`, `HOME_SUB` | Home page heading on computers ("Bin Diving"); `{min}` becomes your lowest price |
| `OFFER_MIN`, `OFFER_FLOOR` | **Make offer** button on cards priced `OFFER_MIN` and up (25). Offers under `OFFER_FLOOR` of the price (0.70 = 70%) are turned down before they reach you. **Set the same at the top of `apps-script.gs`.** |
| `BUNDLE_QTY`, `BUNDLE_OFF` | Automatic bundle deal: `BUNDLE_QTY`+ cards = `BUNDLE_OFF` off the cards (5 and 0.10 = 10%). `BUNDLE_OFF = 0` turns it off. **Same in `apps-script.gs`.** |
| `SHIP_HOW` | How tracked orders are packed, shown in the cart's shipping note |
| `SHIP_PWE`, `SHIP_TRACKED`, `SHIP_TRACKED_OVER` | Cart shipping: orders over `SHIP_TRACKED_OVER` (cards total) ship tracked for `SHIP_TRACKED`, smaller ones PWE (no tracking) for `SHIP_PWE`. All 0 hides shipping. **Set the same three at the top of `apps-script.gs`** (they go in your request emails and the app's Shipping box). |
| `OTHER_PAGE` | Name of the merch/links page (`"Other Stuff"`); `""` hides it |
| `RINK_REPORT` | Name of the NHL stats page (`"Rink Report"`); `""` hides it and the stat boxes |
| `STAR_HEADERS` | Optional header picture per showcase star, e.g. `{ "Connor Bedard": "headers/bedard.jpg" }` (upload a wide image, about 1600 × 500, into a `headers` folder). Stars without one get an automatic header: their priciest card photo, blurred and tinted in team colours. Use your own photos or art, not NHL/news photos. |
| `CART_ON` / `CART_OFF_TEXT` | Cart switch. Normally you flip it from the sheet: **🏒 Cards > Turn cart OFF (browse only)** / **Turn cart ON** (writes a `Settings` tab; the site picks it up within about a minute, no upload). While off, prices still show, Add / Make offer / Cart are hidden, the script refuses requests, and `CART_OFF_TEXT` is shown at the top of every page. `CART_ON` is only the default when there's no Settings tab. |
| `TRIVIA` | Name of the trivia page (`?trivia`), shown as a tile at the top of the Other Stuff page. It has a Daily 5 quiz and Guess the player, both built from your Rink Report stats. `""` hides it. |
| `SHOWCASE_JERSEY` | `true` gives showcase pages a jersey background in the player's team colours: two fabric halves with a stitched seam, mesh weave and cloth folds. `false` keeps the plain page. |
| `STARS_PAGE` | Name of the home tile and page (`?stars`) that lists your showcase stars, each with their header picture, season stats and last 5 games, linking to their showcase. `""` hides it. Bins named `SuperStars › Player` (same name as this setting) are folded into it: no separate tier tile, and their players get showcases even if they're not in `STARS`. |
| `STARS` | Players who get a showcase page, e.g. `["Sidney Crosby", "Lane Hutson"]` |
| `og:` lines in `<head>` | Share preview title, text and picture (use your full address) |

**Apps Script → Project Settings → Script Properties** (never in code):

| Property | What it does |
|---|---|
| `APP_PASSWORD` | Password for the scanner app (required) |
| `ANTHROPIC_API_KEY` | Your Claude API key (required for AI) |
| `NOTIFY_EMAIL` | Where buyer request emails go (default: your Google account) |
| `CUT_MODEL` | Model for finding cards on flatbed scans (default: the normal model) |
| `EBAY_CLIENT_ID`, `EBAY_CLIENT_SECRET` | eBay price lookup (optional) |
| `SALES_SHEET_ID`, `PHOTO_FOLDER_ID` | Set automatically; leave them alone |

After changing the **code** in Apps Script: Deploy → Manage deployments → ✏️ → **New version** → Deploy. Changing a **property** needs no redeploy.

## Plans and limits

- **GitHub Pages limits:** about 1 GB per site and a soft limit of 100 GB of traffic a month (far more than this site uses, since photos live in Google Drive), and a soft limit of **10 builds an hour**. Batch your uploads: lots of quick uploads can leave builds queued.
- **Moving to Cloudflare Pages (planned):** GitHub's terms say Pages isn't meant for online stores. Cloudflare Pages is free, allows commercial sites and publishes from your (then private) GitHub repo. The domain stays at GoDaddy; Cloudflare takes over its DNS (check the email **MX** records come across). Old `github.io` QR labels need a small public forwarding repo, or reprint them.
- **Secure checkout (planned):** PayPal Checkout in the cart. The Apps Script checks prices and stock, creates the PayPal payment, and marks cards sold when it's paid.
- **Search engines (planned):** per-page titles and descriptions, product data for Google, image descriptions, a sitemap, `robots.txt`, and Google Search Console.
- **Backburner:** AI condition guess, a version for other collectibles, shipment tracking, a paid price guide.

## Troubleshooting

| Problem | Fix |
|---|---|
| Site shows HTML code | You opened the github.com file view. Use the `github.io` address. |
| Yellow "sample data" bar | `SHEET_CSV_URL` is empty in that file. |
| Changes not showing | Hard refresh (Ctrl+Shift+R), or wait ~5 min for Google and GitHub. |
| "Wrong password" | Check the `APP_PASSWORD` property (exact name, no spaces), and that the deployment is from the current code. |
| "permission to call UrlFetchApp" (or Drive) | Run `setup` again and check every box. Or remove the project at myaccount.google.com/permissions and run `setup` again. |
| "credit balance is too low" | Add funds in the Claude Console. |
| Rink Report says "Stats aren't available" | Run 🏒 Cards → Turn on hourly NHL stats, then check that the Stats tab has numbers. Tab names must stay exactly Stats, Standings, Scores and News. |
| Blank white page (empty `<body>` in DevTools) | The browser served an empty saved copy. DevTools → Application → Storage → Clear site data (and unregister any service worker), turn Brave Shields off for the site, then Ctrl+Shift+R. |
| "Just added" shows old cards | New cards now save the time they were added, so they sort properly. Cards added earlier only have a date, so cards from the same day can be out of order. Run 🏒 Cards → Tidy up sheet once: it also fixes any Added cells that Sheets turned into real dates (those can make the site skip the column). |
| Sizzle Reel link not filled in | Upload `jsqr.min.js` next to `addAI.html`, and photograph the back closer and straight on. You can always paste the link into the Video box.

**Cards you already uploaded:** in the scanner app, open **Sell / Edit → ▶ Find missing highlight videos → Start**. It reads the QR codes on saved photos (backs first) for Sizzle Reel / highlight cards with no video link ("Sizzle", "Highlight" or "QR" in Set/Notes, or a card # like SR-79) and saves any links it finds. Tick the box to check every card without a video. It uses no AI credits, so keep the screen open while it runs. Cards with no readable code are listed with an **Edit** button so you can paste the link. |
| A player has no stat box | Their NHL ID is "-" or blank in the Stats tab, or the name in your sheet doesn't match. Paste the ID and run 🏒 Cards → Refresh NHL stats now. |
| "eBay sign-in failed" | Check `EBAY_CLIENT_ID` / `EBAY_CLIENT_SECRET` are the **Production** keys, and that the keyset is enabled (step 4b.3). |
| Cart doesn't show on the site | `REQUEST_URL` is empty in `index.html` (step 4c). |
| "Couldn't send" on a request | Run `setup` again for the email permission, deploy a **New version**, and check `REQUEST_URL` ends in `/exec`. |
| eBay price looks high | It's the median *asking* price. Tap **eBay sold ↗** to compare with real sales. |
| Card not in the Sold list | Google refreshes the public sheet every few minutes. Wait, then reopen the Sold tab. |
| "Card not found" when selling | Its Year, Set, Player or Card # changed in the sheet since the list loaded. Reopen the Sold tab. |
| No photos on the site | Only cards added after `setup` have photos. Check the Photo column has `drive.google.com` links. |
| Bin list hides bins | Fixed: tapping the Bin field shows all bins. Make sure the current `addAI.html` is uploaded. |
| Bins won't load after editing a setting | A line break or missing quote crept in (often when editing on GitHub). Keep each setting on one line; in GitHub's editor, a new line number means a real line break. |
| GitHub build "queued" for a long time | GitHub is busy or you hit 10 builds an hour. Wait; after ~15 min, Actions → the run → Cancel, then Re-run all jobs. The site keeps showing the last version meanwhile. |
| Flatbed missed a card or mixed up a pair | Use a dark background, leave a pencil's width between cards, keep the 🤖 AI option on. If it's still off, try `CUT_MODEL` = `claude-sonnet-5-5`. |
| Highlight video not found | Upload `jsqr.min.js` next to `addAI.html`, and make sure the QR code is in focus in the photo. You can paste the link into the Video column too. |
| Card numbers missing | Set the sheet to Plain text (step 1.4). |

## Security in one line each

- The inventory and card photos are public on purpose; the inventory sheet is view-only.
- Adding and selling need the private `/exec` URL **and** the password. Nothing is ever deleted through the app, and Sheets keeps version history.
- The API key and password live only in Script Properties. Sales live in a private sheet.
- Turn on Google 2-step verification. If you lose your phone, change `APP_PASSWORD`.
