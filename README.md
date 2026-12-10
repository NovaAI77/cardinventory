# Card Bin Inventory — Put Your Card Bins Online

Dec 9, 2026 · @Vinnie a

## What it is

It's a free, simple website that shows what cards are in each of your bins, plus a phone app that adds cards to it from a photo.

You tape a QR code on each bin. Anyone at your table scans it with their phone camera and sees exactly what's inside: player, set, card number, year, price and photos. No app to download, no account needed.

Behind the scenes, your whole inventory is just a Google Sheet. If you can use a spreadsheet, you can run this. No coding needed once it's set up.

## What it does for you

| You want to… | What happens |
| --- | --- |
| Show buyers what's in a bin | They scan the bin's QR code and see the full list, with prices and photos |
| Add cards fast | Snap a photo of the card on your phone. The AI fills in the player, set, number and year. You check it and tap **Add** |
| Show off better cards | Up to 4 photos per card (front, back, close-ups). Buyers swipe through them |
| Price your better cards | Give a card its own price, or let a whole bin have one price like "$5 bin" |
| Ring up a sale | Find the card in the app, tap **Sold**. It's removed from the list and added to your private sales log with today's total |
| Take requests | Buyers add cards to a cart on your site and send you their name and number. You get an email. Nothing is charged online |
| Hold a card for someone | Tap **Hold** and it shows "On hold" so nobody else can request it |
| Check eBay | One tap opens eBay's real sold listings for that card |
| Label your bins | Print a page of QR labels, one per bin. They never need reprinting when cards change |

## What it costs

Everything is free except the optional AI card reader, which costs well under a penny per card.

| Part | Cost |
| --- | --- |
| Website, QR codes, cart, sales log | Free |
| Google Sheet and Google Drive (for photos) | Free with a Google account |
| GitHub (hosts the website) | Free |
| AI card reader (Claude) | Prepaid credit, $5 minimum. About $0.0003 per card, so $5 covers thousands of cards |
| eBay price lookup | Free (needs a free eBay developer account) |

The AI credit is separate from any Claude subscription. Turn off auto-reload and you can never be charged more than what you put in.

## What you need before you start

Plan on about an hour at a computer for the one-time setup. After that, everything happens on your phone.

- A **Google account** (Gmail works)
- A free **GitHub account** at github.com, which is what puts your site on the internet
- A **computer** for setup, and a **phone** for scanning and selling
- The **project files** (a small zip; see "Getting the files" at the end)
- Optional: a **Claude API account** at console.anthropic.com for the AI card reader, with $5 of credit
- Optional: a **printer** for the QR labels

## How the pieces fit together

Think of it as a shop: the Google Sheet is your stock room, the website is the shop window, and the phone app is your cash register.

&#91;embedded content: how the pieces fit together · 6 parts\]

The helper script is the go-between that lets only your phone write to the sheet. Buyers can look, and can send requests, but can't change anything.

## Setting it up

You do this once. Take it slow, and do the steps in order. The included README has more detail on every step.

1. **Make your spreadsheet.** Create a Google Sheet. In the top row, type these headings: `Bin`, `Year`, `Set`, `Player`, `Card #`, `Qty`, `Price`, `Notes`. Bin must be the first column. Select everything, then go to **Format → Number → Plain text** so card numbers like `US285` stay exactly as typed.
2. **Add your bins.** Under the headings, type one row per bin with just its name, like `A1 - $5` or `$100 & Up`. Put a single price in the name only if every card in that bin costs the same.
3. **Share the sheet as view-only.** Click **Share**, then set **Anyone with the link** to **Viewer**. Never Editor. Then turn off copying: **Share → ⚙ gear →** untick "Viewers can download, print and copy."
4. **Point the website at your sheet.** Open `index.html` and `addAI.html` in a plain text editor like Notepad. Near the top, paste your sheet's link where it says `SHEET_CSV_URL`. The README shows the exact format.
5. **Put the website online.** On GitHub, create a new **public** repository, then **Add file → Upload files** and drop in the website files. Then go to **Settings → Pages**, choose **Deploy from a branch**, **main**, **/ (root)**, and Save. A minute later your site is live at `yourname.github.io/yourrepo`.
6. **Install the helper script.** In your Google Sheet, open **Extensions → Apps Script**. Paste in `apps-script.gs` and save. Under **⚙ Project Settings → Script Properties**, add a password (`APP_PASSWORD`) and, for the AI, your Claude key (`ANTHROPIC_API_KEY`). Then run **setup** once and allow every permission Google asks for.
7. **Publish the script.** Click **Deploy → New deployment → Web app**. Set Execute as **Me** and Who has access **Anyone**. Copy the web address it gives you, ending in `/exec`.
8. **Turn on the cart (optional).** Paste that `/exec` address into `index.html` where it says `REQUEST_URL`, then upload `index.html` to GitHub again. Never put your password in this file.
9. **Set up your phone.** Open `yourname.github.io/yourrepo/addAI.html` on your phone. Enter the `/exec` address and your password. Then add it to your home screen so it opens like an app.
10. **Print your labels.** Once your bins have cards, open your site with `?labels` on the end, print, and tape a label on each bin.

Golden rule: any time you paste new code into Apps Script, go to **Deploy → Manage deployments → ✏️ → New version → Deploy**. Saving alone doesn't change what's live.

## Everyday use

Once it's set up, you run everything from the phone app's three tabs: **Add**, **Sold** and **Requests**.

**Adding cards (Add tab)**

1. Pick the bin at the top. It stays picked until you change it.
2. Photograph the card front. Add the back if you want; it helps with the year and number.
3. Check what the AI filled in, fix anything that's off, and set a price if it's a better card.
4. Tap **Add to sheet**. Scanning the same card again just raises its quantity.

Tip: switch on **Auto-add when sure** and the app saves cards on its own when the AI is confident, so you can fly through a stack.

**Selling at a show (Sold tab)**

Search for the card, or tap **📷 Find** and photograph it. Tap it, check the price, and tap **Mark sold**. It drops off your public list, and the top of the screen shows how many cards and how much you've sold today.

**Handling buyer requests (Requests tab)**

A red badge shows new requests, and you also get an email. Contact the buyer, then tap:

- **Hold** to reserve the cards while you arrange payment
- **Sold ✓** once they've paid (tap twice to confirm)
- **Cancel** if it falls through, which releases any held cards

**Fixing anything by hand**

The Google Sheet is your master list. You can always open it and change a price, quantity or bin directly. The website catches up within a few minutes.

## Is it safe?

Yes for what it does: the public can look and send requests, but only you can change anything.

| The public can… | Only you can… |
| --- | --- |
| See your card list, prices and photos | Add, edit or sell cards |
| Send a request with their name and number | Hold, sell or cancel requests |
|  | See your sales log and buyer requests (private sheet) |
|  | See your password and AI key (stored only inside your Google account) |

A few habits keep it that way:

- Keep the sheet shared as **Viewer**, never Editor, with copying turned off.
- Never put anything private in the inventory sheet, like what you paid or buyer names. Anyone with the link can read it.
- Use a long password, and change it in Script Properties if you lose your phone.
- Turn on 2-step verification for your Google account.
- Keep auto-reload **off** on your Claude credit.

## When something looks wrong

Nine times out of ten, the fix is to wait a few minutes and reopen the page.

| What you see | What to do |
| --- | --- |
| A change you made doesn't show up | Wait up to 5 minutes, then close the tab or app completely and reopen it. Phones hold on to old copies of pages |
| The site shows computer code instead of the page | You're on the github.com address. Use the github.io address |
| "Wrong password" in the app | Check the `APP_PASSWORD` in Script Properties, with no extra spaces. Then deploy a new version |
| A new feature doesn't work after updating the script | You saved but didn't deploy. Go to **Deploy → Manage deployments → ✏️ → New version → Deploy** |
| "Permission" or "authorization" errors | Run **setup** again in Apps Script and tick every box Google shows |
| "Credit balance too low" | Add funds in the Claude Console |
| A card number is missing or wrong | Set the whole sheet to **Plain text** (Format → Number → Plain text) |
| The cart doesn't appear on the site | The `REQUEST_URL` line in `index.html` is empty |

## Getting the files

Ask me for the template zip. It has everything above with no one's personal links in it, so it's ready for your own sheet.

| File | Where it goes |
| --- | --- |
| `index.html` | GitHub: the public website and QR labels |
| `addAI.html` + its icons and `manifest-ai.webmanifest` | GitHub: the phone app |
| `sw.js` | GitHub: lets phones install the app |
| `header.jpg` (optional) | GitHub: a picture for the top of the site |
| `apps-script.gs` | Google Sheet → Extensions → Apps Script. **Never upload this to GitHub** |
| `README.md`, `ANDROID.md` | Read these: full setup details and phone install options |

If you get stuck, Claude can walk you through any step. Paste the exact error message or a screenshot and it can tell you what's wrong.

## Ideas for later

Jot ideas here as they come. Build one only when someone actually asks for it, or when you hit the same problem twice.

- [ ] **A version for other collectibles** (comics, records, LEGO): wait until a friend wants it
- [ ] **Shipment tracking in the Requests tab:** for now, text the tracking number to the buyer
- [ ] **Automatic eBay prices:** already built in and switched off; needs an eBay developer account
- [ ] **A paid price guide** (such as SportsCardsPro) for sold-based prices: only if pricing cards becomes a chore
