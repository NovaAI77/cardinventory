# Card Bin Inventory — changelog

## v5.1 — December 10, 2026

- **Camera or Gallery switch** at the top of the Add tab. **Camera** opens the camera straight away; **Gallery** opens your photo library. The app remembers your choice, and the Sold tab's **📷 Find** follows it too. **📁 Upload photos** still picks up to 4 at once.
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
