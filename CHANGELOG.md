# Card Bin Inventory — changelog

## Next up (planned)

- PayPal Checkout in the cart (pay instantly, cards marked sold automatically).
- Search engine setup: page titles, product data, sitemap, Google Search Console.
- Move hosting to Cloudflare Pages and make the GitHub repo private.

## v5.5 — December 13, 2026

- **README:** new "Settings in one place" and "Plans and limits" sections, and more troubleshooting.
- **Highlight videos (Sizzle Reel cards and others):** when you scan a card with a QR code that links to a highlight clip (NHL.com video, YouTube or Vimeo), the scanner reads the code from the photo and fills in a new **Video** box, on the Add tab and in Batch. No typing. The script adds a **Video** column the first time. Needs the new `apps-script.gs` (new deployment version) and the new file `jsqr.min.js` next to `addAI.html` (the QR reader, used when the phone doesn't have one built in).
- **Flatbed mode (Batch tab):** scan several cards at once on a flatbed, on a dark background (lid open or black paper over them). Pick the **fronts scan** and, after flipping each card over where it lies, the **backs scan**, then tap **Cut out the cards**. The app finds each card, crops it, and pairs each back with its front by position (it also handles the whole group being flipped left↔right). The cards land in the Batch list, ready for Read all with AI. Highlight-video QR codes on the backs are picked up too.
- **Flatbed: 🤖 Let AI find and match the cards** (on by default): Claude looks at the fronts and backs scans, finds every card (sleeves and toploaders included) and matches each back to its front by what's printed on it (name, number) as well as position. On a dark background the app then tightens each box to the card's real edges; on a light background it uses the AI's box. If the AI step fails, it falls back to the quick finder. Uses 1 AI read per pair of scans. **Needs the new `apps-script.gs` and a new deployment version.**
- **Batch: Clear all** button removes every card and scan from the list (tap twice if some aren't saved yet). **Clear saved** still removes only the saved ones.
- **Team pages:** click a team name anywhere (table chip, grid, the team headings on phone bin pages, star showcases) to see every card for that team across all bins (`?team=Montreal Canadiens`), with filters and sorting. Team chips now show in each team's colours, and the team page header gets a stripe in the team colour.
- On the site, cards with a video get a red **▶ Highlight** button (bin lists, table, grid), star showcases get a big **▶ Watch the highlight** button, and the filter sidebar gets **Has a highlight video**. The clip opens on NHL.com (NHL doesn't reliably allow its videos to play inside other sites).

## v5.4 — December 13, 2026

Desktop version of the site. **Phones look and work the same as before**; all of this kicks in on wide screens (about laptop size and up).

- **Top bar** on wide screens: logo, Bins, All cards, a search box (press `/` to jump to it) and a Cart button with a count.
- **All cards page** (`?all`): every card in every bin, with filters and sorting. Linked from the top bar, the home page and the footer. On phones it shows as a 2-column photo grid with a Filters button.
- **Filter sidebar** on bin pages and All cards: teams, price range, year, has a photo, and (on All cards) bins. **Clear filters** resets them.
- **Sortable table:** click a column header (Player, Team, Year, Set, #, Bin, Price, Qty) to sort; click again to reverse. Or use the Sort menu (price low/high, newest added…).
- **List / Grid switch:** grid shows big card photos. The choice is remembered.
- **Showcase pages for star players:** players listed in `STARS` near the top of `index.html` (Celebrini, Caufield and Crosby to start) get a showcase instead of the normal list: a big photo of the selected card on a dark stage, its other photos as thumbnails underneath, the price, Add button, details and AI notes, and all that player's cards on the right (best first) to click through. Arrow keys move between cards; clicking the big photo opens the full-screen viewer. On phones it stacks: photo, details, then the list.
- **Player pages:** click a player's name anywhere (table, grid, bin list on phones) to see every card of that player across all bins, with the same filters and sorting (`?player=Connor McDavid`).
- **Info opens as a side panel** on wide screens; click another card's Info and it updates.
- **Docked cart:** on wide screens the cart stays open on the right while it has cards. Close it with ×; it comes back when you add a card.
- **Just added** strip on the home page with the newest 12 cards (shows once at least 3 cards have an Added date). **The scanner now records an Added date for new cards** (the script creates the column). **Needs the new `apps-script.gs` and a new deployment version.**
- **Footer** on every page: an About section, how buying works, your email, links. Edit `ABOUT` and `SHOWS` near the top of `index.html`.
- **Share previews:** links posted on Facebook, Discord, texts etc. show `share.png` (your logo on a rink) and a short description. Upload `share.png` next to `index.html`.
- **Big inventories load in chunks** of 60 as you scroll.
- QR labels link moved to the footer.

## v5.3 — December 12, 2026

- **Batch tab** in the scanner app: add a whole stack of scanned cards at once. Pick the scanner's pictures (or a whole folder), pick the bin, tap **Read all with AI**, check and fix the list, then **Save all**. Fronts and backs are paired by file name the way Epson FastFoto saves them (`NAME.jpg` + `NAME_b.jpg`; the enhanced `NAME_a.jpg` is used as the front when it's there), or in order (front, back, front, back) for other scanners. Up to 200 cards per run; 3 are read at a time. Uses one AI read per card. Only `addAI.html` changed; no Apps Script update needed.
- **Request emails to your shop address:** add `NOTIFY_EMAIL` in Script Properties (e.g. your shop email) and new request emails go there instead of the Google account. When the buyer left an email address, hitting **Reply** answers them directly.
- **Checkout placeholder in the cart:** a greyed-out "🔒 Checkout · Coming soon" button with a note that safe, secure checkout is coming and that PayPal person-to-person payment is available for now, plus an **Email us** link. Set your email in `CONTACT_EMAIL` near the top of `index.html` (leave it blank to hide the link).
- **Tidy up the sheet:** a new **🏒 Cards** menu in your Google Sheet (it appears after you reload the sheet) with **Tidy up sheet** and **Fill in missing teams (AI)**. Tidy up sorts cards by bin, team and player, styles and freezes the header, sets column widths, adds light row stripes and filter buttons, and colours every Team cell in that team's colours (all 32 NHL teams plus a few old ones). New cards get their team colour automatically. Safe to run any time.
- **Batch price for all:** a **Price for all** box next to the bin. It goes on every card in the batch that doesn't have its own price; type a price on any card to override it. Each card's Price box shows the price for all in grey, e.g. "$4 (all)".
- **Batch duplicates:** cards in a batch that match (same player, year, set and card #, ignoring capitals, spaces and `#`) are saved once with a higher Qty, instead of as separate rows. Duplicates show a dashed border and "Duplicate of …"; tap **Not a duplicate** if they're really different. Parallels and numbered cards (Gold, Refractor, /99, auto, patch… in the notes) are kept separate. Cards already in the bin are matched the same way, so their Qty goes up even if the AI spelled the set slightly differently.
- **Teams:** add a **Team** column (the AI now fills it in when it reads a card, on the Add and Batch tabs; the script creates the column for you). Bin pages group cards under team headings, with a row of team buttons at the top: tap one or more teams to show **only** those (tap again to remove one, or **All teams** to clear); cards with no team go under "Other". Team shows in ⓘ Info, and search finds it (`leafs`, `habs rc`). Scanning a card that's already there fills in its team if it was blank. **Needs the new `apps-script.gs` and a new deployment version.**
- **Fill in teams for cards you already have:** in Apps Script, pick `fillTeams` in the function menu and click **Run**. Claude works out each card's team from its year, set and player, 40 cards per request, no photos or rescanning needed. It skips MISC and eBay bins and leaves a team blank when unsure. If it pauses (Google's 6-minute limit), click Run again.
- Fixed: checkboxes on the Requests tab were taller than they should be.

## v5.2 — December 11, 2026

- **Name in the header:** the underscore in your name is now two crossed hockey sticks, like a "no" X, instead of one stick.
- **Select several requests at once** on the Requests tab: tick the box next to each buyer's name, or **Select all** in the bar at the top, then tap **Sold ✓** or **Cancel** (tap twice to confirm). Only `addAI.html` changed; no Apps Script update needed.
- **Smarter search** on the site: every word you type just has to appear somewhere on the card, in any order. `hutson 133`, `133 hutson` and `ice rc` all work, in the all-bins search and inside a bin. `#` is ignored.
- **Search results link to the card:** tap a result and it opens that bin, scrolls to the card and highlights it. The bin name next to it still opens the bin.
- **Cleaner bin lists:** each row shows just the player, year and price. **ⓘ Info** is on every card now and shows the rest: set, card number, year, bin, price, stock, any extra columns, and the AI notes when there are some.
- **MISC bin labels** get a bulleted list next to the QR code (Baseball, Wrestling, Cartoons, Non-sport, & more). Change the list in `MISC_LIST` near the top of `index.html`.
- **eBay bin:** name a bin `EBAY` and add a **Link** column to your sheet with each card's eBay listing address. That bin gets its own picture, and each card shows its photo, player, year, price and a **View on eBay ↗** button instead of Add. eBay cards can't go in the cart, and the eBay bin gets no QR label. The photo viewer shows the View button too. Photos can be your own scans or eBay picture links (`i.ebayimg.com`).

## v5.1 — December 10, 2026

- **Camera or Gallery switch** at the top of the Add tab. **Camera** opens the camera straight away; **Gallery** opens your photo library. The app remembers your choice, and the Sold tab's **📷 Find** follows it too. **📁 Upload photos** still picks up to 4 at once.
- **MISC bins get their own pictures:** a bin whose name includes *MISC*, *mixed*, *other*, *assorted* or *non-sport* shows general card-collecting drawings (a fan of cards, a card box, a magnifying glass) instead of hockey ones.
- **Your logo:** set `BRAND` in `index.html` (e.g. `Your_Handle`) to show a puck badge with your initials and your handle at the top of every page, in the browser tab and on every printed QR label. Underscores are drawn as a little hockey stick.
- **ⓘ Info button** on each card that has notes: opens a panel with the notes as bullet points, labelled *"These are AI notes"*, with a reminder that they can be wrong.
- **Logo images:** add `logo-badge.png` (round badge, used in the header and browser tab) and `logo-full.png` (badge plus name, used on QR labels) next to `index.html`. If either is missing, the built-in puck badge is used.
- **Custom domain** instructions added to the README (optional).

## v5.0 — December 10, 2026

**For buyers (public site)**
- Browse a whole bin in the photo viewer: swiping past a card's last photo moves to the next card. Name, price and **Add to cart** are shown under each photo.
- Closing the viewer returns to the list, scrolled to the card you ended on.
- **Previous / Next bin** buttons at the bottom of every bin page (and swipe left/right on phones).
- Up to **4 photos per card**, with a count badge on the thumbnail.
- **Cart and card requests:** buyers add cards and send their name and phone or email. Nothing is charged online.
- Held cards show **On hold** and can't be requested by anyone else.
- Photos open inside the page, so phones no longer hand them to the Google Drive app.
- New look: rounded fonts (Fredoka and Nunito), an arena header picture (`header.jpg`, with a built-in pixel-art backup), and faded random hockey drawings on the bin tiles.

**For you (scanner app)**
- **Requests tab** with a red badge for new requests, plus an email for each one.
- Enter **shipping** on a request, and the total updates. **Text buyer** or **Email buyer** opens a ready-to-send message with the cards, subtotal, shipping, total and a **PayPal link** for the exact amount. Sending it puts the cards **on hold** automatically.
- **Hold** really reserves cards (new **Held** column). **Cancel** releases them, and **Sold** sells them and logs the sale.
- Four photo slots: **Front**, **Back** (both used to identify the card) and two extra close-ups.
- **Choose photos or take them:** photo boxes no longer force the camera, so you can use your phone's camera app, your photo library or scanned images. **📁 Upload photos** picks up to 4 at once and fills Front, Back, Photo 3 and Photo 4 in order.
- **Sharper photos:** saved at 1600 px (was 600 px), so buyers can zoom in on corners and centering. The AI still gets a smaller 1200 px copy, so it stays fast and cheap.
- **Price** field, filled from the eBay lookup in priced-per-card bins (lookup needs an eBay developer account).
- **eBay sold ↗** button opens real sold listings for the identified card.
- **Sold** tab: search or photograph a card to find it, mark it sold, and see today's cards and total.
- **Auto-add when sure:** saves automatically after a 3-second countdown when the AI is confident.

**Under the hood**
- Bin price rule: only a name with a single `$` amount and no range sets a price (`A1 - $5` yes; `$20+`, `H2 - $100 & Up`, `H1 - $20 - $100` no).
- Requests re-check prices and stock against your sheet, store typed text safely, trap simple bots and are rate-limited.
- Password, API keys, and the IDs of the photo folder and sales sheet live in Script Properties, never in the files.
- PayPal: pay links are sent by you after shipping is known (`PAY_RIGHT_AWAY = false`). Set it to `true` for an instant pay button with no shipping.

## Earlier versions
- Bins as plain text lists → one row per card with Year / Set / Player / Card # / Qty / Notes → AI scanner (Claude) → photos, Sold tab and private sales log → GitHub Pages hosting and a template.
