# Card Bin Inventory — v5.0 (template)

This copy has no links filled in. Follow steps 1–2 to connect your own Google Sheet; until then the site shows sample data. Add your own `header.jpg` if you want a header picture.

*Released December 10, 2026. See `CHANGELOG.md` for what's new.*

A free inventory system for trading cards kept in bins:

- **Public site** (`index.html`): every bin and what's in it, with up to 4 photos per card. Each bin has a QR code; scanning it opens that bin's list. Buyers can flip through a whole bin photo by photo, add cards to a cart and send you a request. Sold-out cards hide automatically, and held cards show "On hold".
- **Google Sheet**: holds the inventory. Edit it like any spreadsheet.
- **AI scanner app** (`addAI.html`): for your phone.
  - **Add**: photograph a card, Claude identifies it, and one tap (or auto-add) puts it in the sheet with its photo.
  - **Sold**: find a card by search or photo, mark it sold, and the sale is logged to a private sheet with today's total.

Your password and API key live only in the Google Sheet's script, never in these files.

---

## Files

| File | Goes where | What it is |
|---|---|---|
| `index.html` | GitHub | Public inventory site and QR labels |
| `addAI.html`, `manifest-ai.webmanifest`, `icon-ai-192.png`, `icon-ai-512.png`, `icon-ai-maskable-512.png` | GitHub | AI scanner app |
| `header.jpg` | GitHub (optional) | Header picture for the site. Without it, the built-in pixel arena shows. |
| `sw.js` | GitHub | Makes the app installable (caches nothing) |
| `apps-script.gs` | Google Sheet's Apps Script. **Never GitHub.** | Adds and sells cards, saves photos, logs sales, calls Claude |
| `CHANGELOG.md` | Read it | What changed in each version |
| `ANDROID.md` | Read it | Options for putting the app on Android |
| `assetlinks.example.json` | Only for option B2 in `ANDROID.md` | Removes the address bar in a packaged Android app |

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

- **Add:** tap **Front** to take a photo or choose one from your library, and optionally the **Back**, which helps with year and number. Or tap **📁 Upload photos** to pick up to 4 at once (front, back, then extras). For the sharpest results, take photos with your phone's camera app in good light, then choose them here. Two more slots (**Photo 3**, **Photo 4**) take close-ups like corners, a serial number or a slab label. Only front and back go to the AI. All four are saved, and buyers can swipe through them on your site. Check the fields, then tap **Add to sheet**. The bin stays selected between cards. Adding the same card again raises its Qty instead of duplicating it.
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

## Troubleshooting

| Problem | Fix |
|---|---|
| Site shows HTML code | You opened the github.com file view. Use the `github.io` address. |
| Yellow "sample data" bar | `SHEET_CSV_URL` is empty in that file. |
| Changes not showing | Hard refresh (Ctrl+Shift+R), or wait ~5 min for Google and GitHub. |
| "Wrong password" | Check the `APP_PASSWORD` property (exact name, no spaces), and that the deployment is from the current code. |
| "permission to call UrlFetchApp" (or Drive) | Run `setup` again and check every box. Or remove the project at myaccount.google.com/permissions and run `setup` again. |
| "credit balance is too low" | Add funds in the Claude Console. |
| "eBay sign-in failed" | Check `EBAY_CLIENT_ID` / `EBAY_CLIENT_SECRET` are the **Production** keys, and that the keyset is enabled (step 4b.3). |
| Cart doesn't show on the site | `REQUEST_URL` is empty in `index.html` (step 4c). |
| "Couldn't send" on a request | Run `setup` again for the email permission, deploy a **New version**, and check `REQUEST_URL` ends in `/exec`. |
| eBay price looks high | It's the median *asking* price. Tap **eBay sold ↗** to compare with real sales. |
| Card not in the Sold list | Google refreshes the public sheet every few minutes. Wait, then reopen the Sold tab. |
| "Card not found" when selling | Its Year, Set, Player or Card # changed in the sheet since the list loaded. Reopen the Sold tab. |
| No photos on the site | Only cards added after `setup` have photos. Check the Photo column has `drive.google.com` links. |
| Bin list hides bins | Fixed: tapping the Bin field shows all bins. Make sure the current `addAI.html` is uploaded. |
| Card numbers missing | Set the sheet to Plain text (step 1.4). |

## Security in one line each

- The inventory and card photos are public on purpose; the inventory sheet is view-only.
- Adding and selling need the private `/exec` URL **and** the password. Nothing is ever deleted through the app, and Sheets keeps version history.
- The API key and password live only in Script Properties. Sales live in a private sheet.
- Turn on Google 2-step verification. If you lose your phone, change `APP_PASSWORD`.
