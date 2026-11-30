# games.medhaneekahealthcare.in

The Medhaneeka Games website: a page listing every game, a privacy policy for each game, plus support, terms and data-deletion pages. Hosted on Hostinger. This folder replaces the earlier site files in `Bella-cute-puppy/docs/`.

- Support email: **support@medhaneekahealthcare.in** (create this mailbox in Hostinger → Emails before uploading)
- Website: **https://games.medhaneekahealthcare.in/**

## The rule (Pon, 16 Nov 2026)

Before a game is on Google Play, the site shows only its **name, logo and "Coming soon"**: no descriptions or screenshots. A game's privacy policy is public from the start, because Play Console asks for its address before launch.

## Build

```
python3 games-site/build.py
```

This writes `games-site/out/` and `games-site/site-upload.zip` (both git-ignored). Every page is one self-contained file with its images built in.

## Upload (Hostinger File Manager)

1. Open the folder for `games.medhaneekahealthcare.in` (usually `public_html` of that subdomain).
2. Delete the old files: `index.html`, `privacy.html`, `privacy-bella.html` (and `bella.html` or `assets/` if present).
3. Upload everything from `site-upload.zip` and extract it there.
4. Open the site, refresh, and check the 13 cards and the footer links.

## Addresses for Play Console

| Field | Address |
|---|---|
| Website | `https://games.medhaneekahealthcare.in/` |
| Email | `support@medhaneekahealthcare.in` |
| Privacy policy | `https://games.medhaneekahealthcare.in/privacy-<slug>.html` |
| Delete data (Data safety form) | `https://games.medhaneekahealthcare.in/delete-data.html` |

Slugs: bella, vyuha, black-swan, corebound, indistock, yuddh, swarajya, battle-master, battle-master-2, iron-doctrine, red-signal, tile-rush. Moatwise gets its own full policy (accounts, AI, analytics) before its release.

## When a game adds ads or purchases

In `games.json`, set that game's `"ads": true` and/or `"purchases": true`, rebuild and upload **before** the version with ads or purchases goes out. Its privacy page then gains the AdMob and Google Play Billing sections, and the table on `privacy.html` updates. Update the Data safety form in Play Console at the same time.

## app-ads.txt (needed once any game shows AdMob ads)

1. In AdMob, copy your publisher ID (`pub-XXXXXXXXXXXXXXXX`).
2. Put it in `games.json` → `"admob_publisher_id"`, rebuild; `app-ads.txt` appears in the upload.
3. Upload it to the root of **both** `games.medhaneekahealthcare.in` and `medhaneekahealthcare.in`. AdMob looks for the file from the developer website's address and may check the main domain too, so having it on both is safest.

## When a game launches

Set `"released": true` (and check `play_id`). The card's "Coming soon" becomes a Google Play link. Its full page (description, screenshots) can be added then.
