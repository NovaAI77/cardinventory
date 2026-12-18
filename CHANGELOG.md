# Card Bin Inventory — changelog

## Next up (planned)

- PayPal Checkout in the cart (pay instantly, cards marked sold automatically).
- Move hosting to Cloudflare Pages and make the GitHub repo private.
- Other Stuff ideas (he likes all of them): sell the stickers ($1–3, or a free sticker with every order),
  mystery bags of singles, gift cards/store credit, pick-your-own lots ("any 10 from the $3 bin for $20"),
  show schedule + table photos, pull/new-adds videos (YouTube Shorts), a want-list service, supplies
  (sleeves/toploaders/team bags), a graded-cards section. Separate merch shipping for jerseys/big prints (asked, not decided).

## v8.18 (in dev, not live yet): December 17, 2026

- **Animated under construction page:** a Zamboni (drawn in the page, no files) drives across a scratched-up rink, fresh glossy ice behind it, and the message rises in as it passes. It does a small lap along the boards every 20 seconds. Turned off for people who've asked their device for less motion. Title is now "Resurfacing the ice" (`UC_TITLE`).

## v8.17: December 17, 2026

- **Under construction page** (`UNDER_CONSTRUCTION = true`): visitors see a "Restocking the bins / Back soon" page with your email. You still see the real site at `?letmein` (remembered on that device, with a small 🚧 badge); `?letmein=off` shows you what visitors see. Text in `UC_TITLE`, `UC_TEXT`, `UC_BACK` (optional date). Google still reads the card list in the page, so your search spots stay.

## v8.16: December 17, 2026

- **Fresh Rips** (`?rips`, one page per box at `?rip=ID`): box recaps with the big hit up top (photos, or gold 1/1 card art in the team's colours until photos are added), the story, an optional pull video and **Singles from this box** with Add buttons. First one: the 2023-24 Upper Deck Allure hobby box with the Matt Boldy Golden Treasures Auto 1/1.
  - Edit the `RIPS` list near the top of the page. Photos go in a `rips/` folder (or Google Drive links).
  - A box's singles: add a **Rip** column to the sheet and put the rip's id on each card from that box (or set `cards` to search words).
  - **Just pulled** banner on the home page for the newest rip (30 days), a Fresh Rips tile, top-bar and footer links, page titles and descriptions for Google, and the rip pages in `sitemap.xml` and the pre-rendered list.
- **Cheaper cards toned down:** **Just added** shows cards at $5 and up (`FEATURE_MIN`). The home page lists price bins highest first, and **All cards** opens sorted high to low (`BEST_FIRST`).
- `make_dev.py` points `rips/` pictures at the top folder.
- Also promoted from the dev copy: the new shipping and returns text (About page and FAQ), and **Rink Match** with numbered pictures (`match/1.jpg`…`18.jpg`, 6 picked at random each game) and your own sounds (`match/sounds/`).
- The shipping picture (`shipping.png`) hides itself on the live site until you upload it; the dev copy still shows the "picture goes here" box.
- **Tidier grid + card panel** (`CARD_PANEL`): in the grid view every picture is the same card shape (a 5×7 frame, slabs trimmed at the bottom). Clicking a card (or its picture) opens a panel on the side (a sheet from the bottom on phones) with the front and back side by side, price and Add, the details, AI notes and highlight video. Click a photo in the panel to expand it. ‹ › or the arrow keys go to the next card; Esc closes. The grid makes room for the panel on wide screens. The Rip column is no longer shown in card details.
- **Scanner app: From a rip.** Pick a box from your Fresh Rips list (on the Add tab or Batch tab) and every card you add is tagged with it in the sheet's **Rip** column, so it shows on that box's page. The pick stays on, with a gold "📦 Tagging cards" note, until you clear it.

## v8.15 — December 17, 2026

- **Ice rink background** on every page (dark ice in dark mode); showcase pages keep their jersey.
- **Sizzle Reels page** (`?reels`): Now playing, rows by play type, watch by team, "Watch free" with the card price shown separately. Your logo and the site fonts.
- **Rink Match** card matching game (`match/`), linked from Other Stuff, with sound and a best score. Pictures are tested in `dev/match/` first.
- README: dev copy and promote, developer tools and the hourly pre-render job, automatic sitemap, and the new pages.

## v8.14 — December 16, 2026

- Smaller bin names (20px on a computer, 16px on a phone) and tier tile names.
- "Why No Breakers?" box lines up with the bin tiles (no max width).

## v8.13 — December 15, 2026

- **MVP Battles** (`?battle`): a phone-first card battle game with your Upper Deck MVP cards. Three rounds of pick-your-stat (points, goals, assists, overall), ties go to the player, and a share score. Tile on the Other Stuff page.
- **Show giveaway** (Show mode on): everyone wins.
  - **0–2 wins:** pick any card from the prize box at the table (prize code, no card flip).
  - **3-0 sweep:** pick one of three face-down cards: a **hit** (parallel or insert) at the Hit odds, otherwise a **good** card.
  - The script picks the prize. The prize screen has a code, a live clock and today's word.
  - The seller redeems with a PIN, which logs the claim in the Giveaways tab and takes 1 off a sweep prize's Qty.
  - One prize per phone per day. Free to play, no purchase necessary.
- **Game tabs:** **Battle Deck** (game cards) and **Prizes** (good/hit cards, Pile dropdown) live on their own tabs, not in your inventory. Battle Deck players get NHL stats in the hourly update.
- **Scan straight to the game:** the scanner app's bin list has Battle Deck, Prizes · good and Prizes · hit, which save to those tabs. Battle Deck scans use the front only, with an optional **Crop to the player's face** headshot (Face column) that the game shows.
- **Holiday look** (`BATTLE_HOLIDAY`, auto Dec 1 to Jan 6): falling snow, red and green colours, wrapped presents for the face-down cards, holiday headlines and table sign.
- **Bigger on phones:** the game fills the screen with larger cards, stats and buttons, and the game page skips the search box and cart note.
- **Clean game cards:** just the player, team and stats (no year/set line under the stats).
- A printable table sign at `?battle&sign`.
- **Testing:** `dev/?battle&reset` clears today's prize on your phone (dev copy only).
- **Script:**
  - New public actions `battlePrize` and `battleRedeem`.
  - 🏒 Cards menu: **MVP Battles: set up**, **check my bins**, **Show mode ON / OFF**, **set redeem PIN**.
  - Needs a **redeploy** (New version).

## v8.12 — December 15, 2026

- **Search engines and AI search can read the site without JavaScript.**
  - **Title and heading:** the title is "No Breakers – Hockey Card Singles, No Breaks" and the home heading is "No Breakers". There's a new `SITE_NAME` setting for page titles (the logo still says No_Breakers).
  - **"Why No Breakers?" section** on the home page: what group breaks are, getting skunked, why singles, an About paragraph (Michigan, shipping) and a FAQ, with matching Store and FAQ data for Google.
  - **Hourly pre-render:** a GitHub Action writes the whole inventory into index.html as plain HTML and rebuilds sitemap.xml automatically.
  - **Loading splash:** visitors see a "Loading inventory…" splash with a sliding puck instead of a flash of the plain list. The list stays in the page code for search engines.

## v8.11 — December 15, 2026

- **Rink Report tabs:** Report · 🏆 Ultimate Team · 🔮 Matchup Predictor.
- **Ultimate Team:** draft a starting six from the cards in stock within a budget, rated by live NHL stats.
  - It has Auto-draft, Add team to cart and Share, and the lineup is remembered in the visitor's browser.
- **Matchup Predictor:** win odds, a predicted score and a side-by-side breakdown for any two teams, with quick picks for upcoming games.
- **Script:** the hourly update adds a **Teams** tab with each team's top scorers, goalies, who dressed in its last game, and its next game.

## v8.10 — December 15, 2026

- **Reports in the scanner app:** Sell / Edit → 📊 Reports, downloadable for Excel / Google Sheets or printable / saveable as a PDF.
  - **Full inventory:** every card, with value totals.
  - **Player stats + my cards:** league, season and last-5 stats next to your card count and value, hottest players first.
  - **Card show sheet:** cards by bin with prices and sold boxes.

## v8.9 — December 15, 2026

- **Current league on player stat boxes:** a pill next to the season label.
  - It shows **NHL**, the league and team for players in the minors, juniors or Europe (e.g. "AHL · Rockford IceHogs"), or **🏁 Retired**.
  - The script adds a `League` column to the Stats tab.
  - Before the script is updated, NHL still shows, worked out from the Team column.
  - **Fix:** players who left for the KHL or Europe were shown as Retired, because NHL.com marks them "not active". The latest season now decides:
    - Playing somewhere this season: that league and team.
    - Last season only: "Last: league · team (season)".
    - Nothing for more than a season: Retired.

## v8.8 — December 15, 2026

- **Hockey Trivia:** a new page with a tile at the top of the Other Stuff page.
  - **Daily 5:** a new 5-question quiz every day, built from your Stats and Standings tabs.
  - **Guess the player:** a daily mystery player from your bins. Each miss reveals another clue, and there's a practice round for more.
  - Each answer links to your cards of that player. Visitors get a "days in a row" count and a Share score button.
  - The page name is the new `TRIVIA` setting; `""` hides it.
- **Desktop / mobile switch:** a link in the banner corner and in the footer.
  - Phones can switch to the full desktop layout and back.
  - Computers can preview the site in a phone-sized frame.
  - The choice is remembered in that browser.

## v8.7 — December 14, 2026

- **Visitor stats:** Cloudflare Web Analytics added to the shop site (see README 6f7).
  - It's a free visit counter with no cookies, and it counts the shop pages only.
- **Jersey background on showcase pages:** the page behind the cards looks like a hockey jersey in the player's team colours.
  - Two fabric halves are split diagonally by a stitched seam.
  - The fabric has a mesh weave and big rolled folds with deep shadows.
  - Colours come from the team automatically. The background stays put while you scroll.
  - It's made entirely in code, with no image files.
  - The new `SHOWCASE_JERSEY` setting turns it off.

## v8.6 — December 14, 2026

- **One SuperStars tile:** bins named `SuperStars › Player` no longer make a second "SuperStars" tile.
  - The SuperStars page covers them, and every player in those bins counts as a showcase star.
  - "‹ SuperStars" on those bin pages, and old `?tier=SuperStars` links, go to the SuperStars page.
- **Cart note:** `CART_OFF_TEXT` now supports `\n` for new lines and `[words](link)` for links.
- **Bin names are tidied:** extra spaces are ignored, so "SuperStars > Connor Bedard " (trailing space) and "SuperStars > Connor Bedard" are now one bin instead of two.

## v8.5 — December 14, 2026

- **Cart switch:** turn the cart off and on from the sheet with **🏒 Cards > Turn cart OFF (browse only)** and **Turn cart ON**.
  - While it's off, the site is browse-only: prices still show, but Add, Make offer and the cart are hidden.
  - A note at the top of every page says the cart is off; its text is the `CART_OFF_TEXT` setting.
  - The script also refuses cart requests and offers while it's off.
  - The switch lives in a new `Settings` tab. The site checks it on every visit, so no upload is needed to flip it.

## v8.4 — December 14, 2026

- **SuperStars page:** a new tile, first on the home page, opens a list of your showcase stars.
  - Each row shows the star's header picture, number, position and team, season stats, last 5 games, and card count with lowest price.
  - Clicking a row opens that player's showcase.
  - Showcase pages now link back with "← SuperStars".
  - The name is set with the new `STARS_PAGE` setting; `""` hides it.
- Only stars with cards in stock are listed, in your `STARS` order.

## v8.3 — December 14, 2026

- **Showcase headers:** each star's showcase page gets its own header picture.
  - **Automatic:** their priciest card photo, zoomed, blurred and tinted in team colours. The second colour is swapped for a dark tone when it's too light, so the title stays readable.
  - **Custom:** set your own image per star with the new `STAR_HEADERS` setting.
  - All other pages keep the rink.

## v8.2 — December 14, 2026

- Rink Report: "Last updated today at 12:05 PM · Refreshes about once an hour" under the scores, and friendly times in the footer note too.

## v8.1 — December 14, 2026

- Sitemap tool now includes the **tier pages** (`?tier=`) and counts them.

## v8.0 — December 14, 2026

- **Price tiers:** bins named "Tier › Category" (› > or |) group under one tile per tier on the home page.
  - New tier page (`?tier=`) shows the tier's bins, plus all its cards on computers.
  - Bin pages show the category name and link back to their tier. The tier page also gets its own Google title and description.
- **Bin prices** now come only from the part after › ("$3-$5 › Sizzle Reels $5" = $5; "$3-$5 › Inserts" = each card's Price). This is the same in the site, the scanner app and the script's request totals.
- Show edition v1.1: same bin-price rule.

## v7.9 — December 14, 2026

- New 🏒 Cards menu item: **Set up a blank inventory sheet (headers)**, for starting a new sheet.
- Scanner app settings: `REQUESTS_TAB` (false hides the Requests tab), and `SITE_URL = ""` hides the sitemap tool.
- **Show edition v1.0** (a separate package, `card-inventory-show-edition-v1.0.zip`): a fast, offline-capable lookup list for card shows, plus the scanner app, on its own sheet and GitHub Pages address.

## v7.8 — December 14, 2026

- **Search engines (SEO steps 1–4):**
  - Every page sets its own title, description, canonical address and share tags, built from what's in stock (player, team, bin, All cards, Rink Report, Other Stuff, home).
  - Product data (schema.org ItemList of Products with photo, price and In stock) on card pages, and a Store description on the home page.
  - New **🗺️ Make a sitemap for Google** in the scanner app (Sell / Edit), which downloads sitemap.xml with every player, team and bin page. New `SITE_URL` setting in addAI.html.
  - New **robots.txt**: keeps the scanner app out of search results and points to the sitemap.
  - README has step-by-step Google Search Console setup (a GoDaddy TXT record).

## v7.7 — December 14, 2026

- Grade check **Details** (from Grade check all) shows "✓ Already saved" instead of a greyed-out "Save to card", since those results are saved automatically.

## v7.6 — December 14, 2026

- **Showcase pages:** a graded card shows a **🔎 AI grade: PSA 8–9** button under its price, with "AI estimate, not a professional grade" next to it. Tapping it opens the Info-style popup with the grade details. It only appears in showcases (his choice), and only on cards that have a grade check.

## v7.5 — December 14, 2026

- **Grade checks shown on the site:** each card's ⓘ Info popup shows the AI guess grade (always labelled "an AI estimate from photos, not a professional grade"), its centering, corners, and "Graded with" (the AI model, code-measured centering and the date). Before, it showed the raw saved text.
- Grade checks now record which AI model did them (e.g. "by Claude Sonnet 5.5"). Older results without a model name still show.

## v7.4 — December 14, 2026

- **Fixed: Grade check failed with "tool_choice … not supported for this model".**
  - The grade model won't be forced into a set answer format, so the script now asks normally and also accepts a JSON answer.
  - It remembers this for 6 hours, so later checks don't repeat the refused first try.

## v7.3 — December 14, 2026

- **🔎 Grade check all** (scanner app, Sell / Edit):
  - It checks existing cards with photos at or above a price you set ($25 default), skipping cards already checked unless you tick the box.
  - It shows the count and the rough AI cost first, and only runs when you confirm. Most expensive cards go first.
  - Each result is saved to the Grade check column. At the end you get a ranked list (worth grading first) with a Details button for each card. You can stop at any time.

## v7.2 — December 14, 2026

- **🔎 Grade check** in the scanner app (Add tab and card editor):
  - **Centering measured by code** from the borders, with the measured lines drawn on the photo. It refuses to guess on full-bleed cards, busy backgrounds or toploaders.
  - **AI read of corners, edges and surface**, using the photos plus 4 corner close-ups per side, and a PSA estimate range capped by the measured centering.
  - **"Worth grading?"** from eBay raw / PSA 9 / PSA 10 asking prices against your grading cost.
  - It saves a summary to a private **Grade check** column.
- New Apps Script action `gradeCheck` (optional `GRADE_MODEL` property). `addCard` and `updateCard` handle the Grade check column.

## v7.1 — December 14, 2026

- **Make offer** on cards priced $25 and up:
  - The offer form checks the 70% floor in the browser, and the script checks it again against the real price.
  - Offers arrive as requests marked [OFFER $X], with an "Offer from …" email. The request total is the offer, and the sales log records the offer price.
- **Bundle deal: 5+ cards = 10% off**, applied automatically in the cart (with an "add 1 more" nudge), in request emails and in totals. Shipping uses the discounted total.
- New settings in both files: `OFFER_MIN`, `OFFER_FLOOR`, `BUNDLE_QTY`, `BUNDLE_OFF`.

## v7.0 — December 13, 2026

- **Shipping prices updated and saved in the master files**, so new versions stop resetting them:
  - PWE (no tracking): **$2**.
  - Orders over $10: **$9, tracked & insured**.
- The cart note now says how tracked orders are packed: penny sleeve, toploader and team bag, secured in a bubble mailer or box. It's set with the new `SHIP_HOW` setting.
- Request emails and the scanner app say "Tracked & insured".

## v6.9 — December 13, 2026

- **Other Stuff page** (`?other`; in the top bar and footer, plus a 🎁 tile after the bins):
  - **Merch for sale:** prints, jerseys and the like, from inventory bins named "Merch - …". Shown as product cards with photos, descriptions, prices and Add to cart (cart, holds and requests work as usual). Merch is kept out of the card bins, All cards, labels and Just added.
  - **Find me:** link buttons from a new **Links** tab in the sheet, with icons for the common sites, plus your email.
  - **Videos:** YouTube links play on the page.
  - **Photos:** a gallery that opens in the zoom viewer.
- New 🏒 Cards menu item: **Set up the Other Stuff page (Links tab)**.
- New setting: `OTHER_PAGE`.

## v6.8 — December 13, 2026

- Top bar logo: if the logo image fails to load, it falls back to the built-in puck badge, like the header already did, instead of showing a broken-image icon.

## v6.7 — December 13, 2026

- **Fixed: QR codes not read from sharp flatbed scans.**
  - The card's printed dot pattern confused the QR reader, and a slight blur fixes it.
  - The reader now tries the photo sharp and softened, then overlapping windows that don't cut through the code, then extra contrast.
  - Tested on a real Series 2 Sizzle Reel scan (Dustin Wolf SR-51): it reads as scanned, upright, shrunk and compressed.
- This affects the Add tab, Batch, and Find missing highlight videos.

## v6.6 — December 13, 2026

- **Find missing highlight videos now explains itself:**
  - Before it starts, it checks that the script can send photos. If the deployment is older than v6.3, it says to paste the newest script and redeploy, instead of quietly finding nothing.
  - Each card it couldn't do says why: "No QR code readable in 2 photos" or "Couldn't open the photos: …".
  - If no cards qualify, it says how many it looked at.
- Sizzle Reels are also recognised by card # (SR-79) when the Set doesn't say "Sizzle".
- **Apps Script:** an unknown action now returns a clear "redeploy" error, instead of being treated as adding a card.

## v6.5 — December 13, 2026

- **▶ Find missing highlight videos** (scanner app, Sell / Edit tab):
  - Reads the QR codes on photos you've already uploaded (backs first) and saves the video link to each card.
  - Checks Sizzle Reel / highlight cards by default, or every card without a video.
  - Shows progress and can be stopped. At the end it lists what was added, and puts an Edit button on cards it couldn't read.
  - No AI credits used. It uses the existing `photoData` and `updateCard` script actions, so no script change since v6.4.

## v6.4 — December 13, 2026

- **Fixed: "Just added" stuck on the same cards.**
  - Cards only had the date they were added, so a day's cards tied and showed in sheet order. That order is alphabetical after Tidy up sheet.
  - New cards now save the date and time ("2026-12-13 17:42"). The site sorts newest first, with later sheet rows first on ties, and also reads dates Sheets has reformatted.
  - Tidy up sheet now turns any real date cells in Added back into plain text, so the site's feed doesn't drop them.
- **Highlight video QR codes read more reliably:**
  - The app also checks each quarter of the photo enlarged, and tries a high-contrast pass for glare and toploaders.
  - If `jsqr.min.js` wasn't uploaded, it loads a public copy of the same reader.
  - Video links starting with http:// are now accepted too.
  - On the Add tab, if the AI says it's a Sizzle Reel or highlight card but no QR code was found, you get a message telling you what to try.

## v6.3 — December 13, 2026

- **Rotate photos** in the card editor:
  - ↻ turns a photo 90°. For photos already saved, the script sends the original so the phone can rotate it.
  - The rotated copy is saved when you tap Save changes.
- **Delete a card** from the editor (🗑, tap twice):
  - It removes the row.
  - It's refused while the card is on hold for a buyer request.
- New Apps Script actions: `deleteCard`, and `photoData` (only for photos in your card photo folder).

## v6.2 — December 13, 2026

- **Edit cards from the scanner app:** the Sold tab is now **Sell / Edit**. Tap a card, then **✏️ Edit**.
  - **Photos:** replace, remove, add (up to 4) or choose the cover photo.
  - **Details:** change any of them, including bin, price, qty, team, notes and video link.
  - Saves straight to the sheet.
- New Apps Script action `updateCard`:
  - It finds the card by Bin/Year/Set/Player/Card #, only writes columns that changed, and adds Team/Video/Price/Notes/Photo columns if needed.
  - It only keeps photo links that were already on that card.
  - If a new photo fails to upload, the app tells you.

## v6.1 — December 13, 2026

- **Player bio card** on player pages, next to the stats (below them on phones):
  - Styled like a card back in the team's colours: jersey number, name, position and team.
  - Shows height, weight, shoots/catches, age, birth date and birthplace, and draft year/team/round/overall pick.
- The **Stats tab** gets new columns: Number, Height, Weight, Birth date, Birthplace, Shoots, Draft and Team name. They fill in on the next hourly run, or with 🏒 Cards → Refresh NHL stats now.

## v6.0 — December 13, 2026

- **Shipping in the cart:**
  - The cart now shows Cards, Shipping and Total.
  - Orders over $10 ship tracked for a flat $7. Orders $10 and under ship PWE (plain white envelope, no tracking) for $1.
  - A shipping note under the total explains this, and says buyers picking up at a show can mention it in their message.
  - Change the amounts with `SHIP_PWE`, `SHIP_TRACKED` and `SHIP_TRACKED_OVER` (in both `index.html` and `apps-script.gs`).
- **Request emails** list Cards, Shipping (with the method) and Total.
- **Requests tab** in the scanner app fills in the Shipping box for you. The payment message says which shipping method, and the PayPal link includes it.
- The Requests sheet gets a **Shipping** column.
- With `PAY_RIGHT_AWAY` on, the Pay with PayPal button includes shipping.

## v5.9 — December 13, 2026

- **Rink Report** (`?stats`, in the top bar and footer):
  - News: your own updates from a new News tab in the sheet.
  - 🔥 Heating up: your players who are hot, with links to their cards.
  - My players this season: a sortable stats table, with card counts and "from $" prices.
  - My goalies, plus yesterday's and today's scores and division standings.
  - Teams you have cards for link to their team pages.
- **Player pages** get a stat box with this season's numbers, the last 5 games and career totals, plus an NHL.com link. Retired players show career numbers.
- The **Info** panel shows a "This season" line.
- **"Desktop site" on phones now gets the full computer layout**, with the top bar and the Rink Report link. The switch point moved from 1000 to 960 pixels wide (phones in desktop mode report 980). Between 960 and 1180 pixels, the card table drops the Set, # and Qty columns so the Add buttons always fit.
- The **home page** (computers) shows a 🔥 Heating up strip under Just added.
- **Apps Script** adds 🏒 Cards menu items to turn on hourly NHL stats, refresh now, or turn them off. Every hour it fetches the NHL's free public feed into Stats, Standings and Scores tabs:
  - Player IDs are found by name. It handles nicknames (Sam/Samuel) and same-name players (it picks by team).
  - Any ID can be overridden in the sheet.
  - If the feed is down, the last good numbers are kept.

## v5.8 — December 13, 2026

- **Slate neutral theme** (replaces the orange): slate top bar and footer, cool light-gray background, dark slate **Add** buttons, a white **Cart** pill, and your name in off-white racing lettering with a dark shadow. Info buttons and links match. Dark mode gets matching dark slate colours.
- **Header photo fades softly** into the page at the bottom, and its tint is now slate instead of navy.
- Team pages still switch Add buttons and the title shadow to team colours.

## v5.7 — December 13, 2026

- **Orange "buy" theme:** one action colour, used only for buying. **Add** is now a solid orange button (was an outline), the top-bar **Cart** is orange, and prices are dark and bold instead of blue (blue looked like a link).
- **Your name** (top bar, phone header, footer) is now orange racing lettering with a dark red shadow; **Bin Diving** and other page titles get an orange shadow.
- **Team pages use team colours:** Add buttons and the title shadow switch to the team's colours (Habs red, Bruins gold, Leafs navy…), along with the colour stripe under the header. The top-bar Cart stays orange everywhere.
- **Fixed: Add buttons hidden behind the docked cart** on laptop-size screens. With the cart open on the right, the table drops the Set, # and Qty columns and shows team pucks without the name; below 1280px wide the filters move above the table.

## v5.6 — December 13, 2026

- **New retro look:** your name (top bar, phone header, footer) is in **Faster One**, a 60s–70s racing-decal font, in yellow with a red shadow and white crossed sticks. Headings, prices and buttons use **Alfa Slab One** (jersey/pennant slab lettering, red shadow on page titles), and lists and details use **Barlow**. Phones get the new fonts too; their layout is unchanged.
- **Team pucks:** each team gets an original puck drawing with its short code (MTL, TOR, EDM…) on a label in the team's colours. A big one sits next to the name on team pages (wide screens), and mini pucks appear in the table's Team column, the Teams filter and the Team line on star showcases. No league logos are used. All 32 NHL teams plus a few old ones (Nordiques, Whalers, North Stars, Thrashers, Coyotes) have codes.
- Bin names in tables no longer wrap onto two lines.
- **"Bin Diving"**: on wide screens the home page heading is **Bin Diving**, with **"Hockey singles from $3 and up."** underneath. The price is your lowest price, worked out from your bins and cards, so it updates by itself. The browser tab and share previews use the new name too. Phones keep "Card inventory". Change it with `HOME_TITLE` and `HOME_SUB` near the top of `index.html`.

## v5.5 — December 13, 2026

- **README:** new "Settings in one place" and "Plans and limits" sections, and more troubleshooting.
- **Highlight videos (Sizzle Reel cards and others):** when you scan a card with a QR code that links to a highlight clip (NHL.com video, YouTube or Vimeo), the scanner reads the code from the photo and fills in a new **Video** box, on the Add tab and in Batch. No typing. The script adds a **Video** column the first time. Needs the new `apps-script.gs` (new deployment version) and the new file `jsqr.min.js` next to `addAI.html` (the QR reader, used when the phone doesn't have one built in).
- **Flatbed mode (Batch tab):** scan several cards at once on a flatbed, on a dark background (lid open or black paper over them). Pick the **fronts scan** and, after flipping each card over where it lies, the **backs scan**, then tap **Cut out the cards**. The app finds each card, crops it, and pairs each back with its front by position (it also handles the whole group being flipped left↔right). The cards land in the Batch list, ready for Read all with AI. Highlight-video QR codes on the backs are picked up too.
- **Flatbed: 🤖 Let AI find and match the cards** (on by default): Claude looks at the fronts and backs scans, finds every card (sleeves and toploaders included) and matches each back to its front by what's printed on it (name, number) as well as position. On a dark background the app then tightens each box to the card's real edges; on a light background it uses the AI's box. If the AI step fails, it falls back to the quick finder. Uses 1 AI read per pair of scans. **Needs the new `apps-script.gs` and a new deployment version.**
- **Flatbed: Pick both scans:** select the fronts and backs scans together in one go. The older file is used as the fronts, the newer as the backs (by the time they were saved); **⇅ Swap** flips them if needed. The separate Fronts only / Backs only buttons are still there.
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
