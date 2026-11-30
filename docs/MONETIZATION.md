# How Medhaneeka Games earns money (all games)

Updated 30 Nov 2026. Publisher: **Medhaneeka Healthcare Private Limited**, brand **Medhaneeka Games**.
Support email for every game: **support@medhaneekahealthcare.in** · Website: **https://games.medhaneekahealthcare.in**
Privacy policy per game: **https://games.medhaneekahealthcare.in/privacy-<slug>.html** (built by `games-site/build.py`, hosted on Hostinger)

This is a business plan, not legal or tax advice. Check GST, TDS and foreign-income rules with your CA
before the first rupee comes in. (It started as `docs/MONETIZATION.md` in medh-eng/rooftop-snipper.)

---

## 1. The model: free to download, three ways to earn

| Stream | What the player sees | Why it matters |
|---|---|---|
| **Rewarded ads** | A "Watch an ad for a reward" button. Always the player's choice. | Biggest earner early on in India. Players like them and they pay the most per view. |
| **Interstitial ads** | A full-screen ad at a natural break, between levels. | Steady income from every player. Too many make players leave, so they are capped (section 3). |
| **In-app purchases** | Skins, special items, "Remove ads", content packs, season pass. | Only 1–3% of players usually pay, but each payer is worth a lot. "Remove ads" sells best in India. |

Ads earn from **every** player; purchases earn from the **few** who love the game. You need both.
Moatwise is the exception: it is a paid app (Level 1 free, then a paid unlock), with no ads.

## 2. What to sell: cosmetics first, never pay-to-win

Rule: **paying players look different, not stronger.** Pay-to-win kills reviews, and in card and
strategy games (most of our list) it makes the game feel unfair.

### In every game
* **Remove ads**: one-time, about ₹199–₹299. Removes interstitials; rewarded ads stay available (optional).
* **Starter pack**: about ₹49–₹99, offered once after level 3. Some skins plus soft currency.
* **Skins and cosmetic items**: ₹29–₹149 each, or in packs.
* **Content packs** (new chapters, campaigns, worlds): ₹79–₹199.
* **Season pass** (later, once there are regular players): free track plus paid track ₹99–₹149 per 4–6 weeks.
* **One soft currency** earned by playing; at most one paid currency per game, with rupee prices shown.

### Ideas per game

| Game | Sell (cosmetic / content) | Rewarded-ad rewards | Notes |
|---|---|---|---|
| **Red Signal** | Scope and lens skins, tag effects, agent gloves; city packs (Vesper City, Solara) | Extra intel line, second Echo, Continue +20 s (max 2 stars), weekly streak shield | Rewards and ad pacing already built (29 Nov); needs AdMob plugged in |
| **YUDDH: Rise of the Rajyas** | Card backs, empire banners, animated hero frames, battlefield themes; Itihasa campaign packs | Extra campaign retry, bonus Kirti after a win, daily chest | Phase 4 Kirti crafting must stay earnable without paying |
| **YUDDH: Swarajya** | Fort skins, Maratha-art card frames, shahir voice packs; later chapters as packs | Second attempt at a chapter, History panel bonus cards | Keep the first chapters (Torna, Pratapgad) free |
| **Battle Master** | Wagon-fort skins, commander portraits, card frames; extra roads as packs | Second chance in a march, extra gold at camp, re-roll a reward | Version 1 store kit says no ads, no purchases; decide whether to launch like that or add earning first |
| **Battle Master 2** | Forge effects, knight armour skins, fort themes | Re-forge once, extra Mark after a duel | Plan earning into the economy now (Phase 2) |
| **VYUHA** | Army skins in Indian art styles (already has Classic and Painted cloth), board themes, a new formation pack | Daily Chakravyuha streak shield, hint in the lesson | Web version is free with no tracking; earning comes with the Android app |
| **Indistock** | Board themes, tycoon portraits, dice and token skins; Tycoon Pack and new regions | Second Innings without restart, extra Kismat card | **Play money only, no cash-out ever**, or it becomes a real-money game with different laws |
| **BLACK SWAN // 2049** | Syndicate themes, director portraits, Action Card art; campaign packs | Extra Intel peek, undo one move vs AI | |
| **Tile Rush** | Ball skins, trails, runway themes; new genre packs | Continue once per run (already has one), unlock a track early | Currently "no ads, no purchases" in the README; add when going to Android |
| **Iron Doctrine** | Ship paint schemes, figureheads, faction flags; new theatre packs | Free repair, extra supply drop | Part designs that change stats stay earnable, not sold |
| **Corebound** | Suit and machine skins, Guardian companions; later chapters | — | Headed for Steam: there it is usually a **paid game** (one price), not ads |
| **Bella** | Outfits, collars, beds, toys, home décor | None for children | **Kids' rules (section 5).** Purchases only behind a parent gate; no personalised ads. Current plan is ad-free and purchase-free for v1 |
| **Moatwise** | Paid unlock after free Level 1 (founding price ₹499 a year) | — | No ads. It has sign-in and AI, so its privacy section must be written in full before release |

## 3. Ad rules (what Google allows, and what keeps players)

Google's AdMob guidance says interstitials belong at natural breaks such as **between levels**, should
appear **before** the "Next" button rather than after it, and must not appear when the app opens or
closes, after every action, or straight after another interstitial. Breaking these can get ads switched
off for the app.

Our house rules for "an ad between each level":

1. **No ads in the first 3 levels** (the first session). Let players fall in love first.
2. After that, an interstitial **at most every 2 levels, and never within 2–3 minutes of the last one**.
   Set this as a frequency cap in AdMob and in code. Start here, then test changes.
3. Show it on the results screen, **before** the Next button, after the score is shown.
4. **Never** during play, on app open or exit, right after a purchase, or right after a rewarded ad.
5. Rewarded ads: a clear button that names the reward; optional; reward given only after the ad finishes.
6. No banner ads during play. Menus only, maybe later.
7. "Remove ads" buyers never see interstitials again.
8. Daily modes (Daily Case, Daily Chakravyuha, Daily March, Daily Challenge) stay ad-free mid-run.

### Ad network setup
* **Google AdMob** as the main network (works with Unity and web-wrapped Capacitor apps, pays in India).
* **Mediation** later (more networks bidding per slot), for example Unity LevelPlay.
* **Google UMP consent form**, required for players in Europe, the UK and Switzerland.
* **app-ads.txt**: put the AdMob publisher ID in `games-site/games.json` (`admob_publisher_id`), rebuild, and upload
  `app-ads.txt` to both games.medhaneekahealthcare.in and medhaneekahealthcare.in (see `games-site/README.md`).
  The website in each Play listing must be games.medhaneekahealthcare.in, or advertisers pay less.

## 4. What Google keeps

* **Purchases today:** Google Play's 15% tier applies to the first US$1M a developer earns each year
  (enrol in Play Console). Play Billing supports UPI and cards in India. Money goes to the company bank
  account through the Google Payments merchant profile.
* **Coming change:** Google has announced a new fee structure with **10% on the first US$1M** a year,
  20% standard on one-time purchases from new installs, and a separate billing fee. It is rolling out
  region by region. Google's page does not yet name India's date; reports place "rest of world" at
  30 Sep 2027. **Check Play Console → Settings → Service fee** before setting prices.
* **Ads:** AdMob pays the company account monthly once earnings pass the payout threshold.
* **Tax:** GST, TDS and export-of-services treatment are for your CA. Keep every payout statement and Google invoice.

## 5. Rules you must not break

* **Organization account:** an organization Play Console account needs the company's **D-U-N-S number**.
  Getting one from Dun & Bradstreet is free (beware agents charging fees) and can take up to 30 days.
  Use: organization website **https://games.medhaneekahealthcare.in**, developer email
  **support@medhaneekahealthcare.in**. The contact email and phone are verified by one-time password and
  must keep working. Company name and address must match the D-U-N-S record exactly.
* **Privacy policy URL** in each listing: https://games.medhaneekahealthcare.in/privacy-<slug>.html . Before the
  version with ads or purchases goes out, set `"ads": true` / `"purchases": true` for that game in
  `games-site/games.json`, rebuild and upload; the policy then gains the AdMob and Play Billing sections.
* **Website rule (Pon, 16 Nov 2026):** until a game is on Google Play the site shows only its name, logo and
  "Coming soon". Earning details go on the game's page after launch.
* **Data safety form** must match the policy (ads = advertising ID collected and shared with Google).
* **Kids (Bella):** Google's Families Policy applies if children are a target audience: only
  Families-certified ad SDKs, no personalised ads, no advertising ID for children, a neutral age screen if
  for kids and adults, and a parent gate before purchases. India's DPDP Act treats under-18s as children:
  verifiable parental consent, and no tracking or targeted ads aimed at them.
* **Loot boxes:** avoid paid random boxes. If ever added, show the odds.
* **No fake buttons, no ads disguised as game buttons, no rewards for clicking ads.**
* **Indistock and BLACK SWAN:** play money only. No cash prizes, no withdrawals, no "win real money".
* **India DPDP Rules 2025:** notified 14 Nov 2025, phased over 18 months (dates 14 Nov 2025,
  14 Nov 2026, 14 May 2027). Grievances must be answered within 90 days. The privacy policy follows them;
  add a named Grievance Officer before launch.

## 6. Other ways to earn

1. **Paid PC versions**: Corebound (and later Iron Doctrine, BLACK SWAN) on Steam and itch.io at one price.
2. **Web ad revenue**: browser versions (Vyuha, YUDDH, Tile Rush) on portals such as CrazyGames and Poki, which share ad revenue.
3. **Brand placements**: sponsors in Indistock (fictional-company slots), billboards in Red Signal's harbour.
4. **Grants and programmes**: Startup India / DPIIT recognition (tax benefits), MeitY schemes, Google Play's
   Indie Games Festival and accelerator, IGDC showcases.
5. **Devlogs** on YouTube and Instagram: build an audience before launch; the channel can earn too.
6. **Board-game licensing**: Vyuha, YUDDH, Indistock as physical games (fits the board-game venture).
7. **Merchandise** later, if a character (Bella) becomes popular.

## 7. Company setup checklist (once)

- [ ] D-U-N-S number received for Medhaneeka Healthcare Private Limited
- [ ] Play Console **organization** account created (US$25 one-time)
- [ ] Google Payments merchant profile linked to the company bank account
- [ ] 15% service fee tier enrolled
- [ ] AdMob account (company) created; publisher ID in `games-site/games.json`, `app-ads.txt` uploaded
- [ ] games.medhaneekahealthcare.in uploaded to Hostinger (see `games-site/README.md`)
- [ ] support@medhaneekahealthcare.in receives mail
- [ ] Registered office address and a named Grievance Officer added to the privacy pages

## 8. Per-game launch checklist

- [ ] Earning decided; `ads` / `purchases` flags set in `games-site/games.json`, site rebuilt and uploaded
- [ ] AdMob app and ad units (1 interstitial, 1 rewarded); test ads only during development
- [ ] UMP consent form and frequency caps in code
- [ ] Google Play Billing with a "Restore purchases" button
- [ ] Settings screen: support email, privacy, terms and delete-data links
- [ ] Data safety form, content rating (IARC), target audience
- [ ] Internal test → closed test → production (organization accounts skip the 12-tester rule for new personal accounts)
