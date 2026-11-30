#!/usr/bin/env python3
"""Build games.medhaneekahealthcare.in from games.json.

    python3 games-site/build.py

Writes games-site/out/ (the pages, each self-contained with images inlined)
and games-site/site-upload.zip. Upload the zip's files to the folder for
games.medhaneekahealthcare.in in Hostinger's File Manager (see README.md).

The rule from 16 Nov 2026 still holds: before a game is on Google Play the
site shows only its name, logo and "Coming soon". A game's privacy policy is
public from the start, because Play Console asks for its address before launch.
"""
import base64, html, json, mimetypes, pathlib, shutil, zipfile
from datetime import date

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "out"
CFG = json.loads((HERE / "games.json").read_text(encoding="utf-8"))
GAMES = CFG["games"]
EMAIL, CO, CITY = CFG["email"], CFG["company"], CFG["city"]
TODAY = date.today().strftime("%-d %B %Y")
E = html.escape


def asset(name):
    f = HERE / "assets" / name
    mime = mimetypes.guess_type(f.name)[0]
    return f"data:{mime};base64," + base64.b64encode(f.read_bytes()).decode()


CSS = """
:root{--ink:#0e1a24;--panel:#15252f;--line:#2a3d49;--text:#e9e4d8;--muted:#9fb0b8;--gold:#dcae62;
--serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;--sans:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
*{box-sizing:border-box}body{margin:0;background:var(--ink);color:var(--text);font-family:var(--sans);line-height:1.6}
a{color:inherit;text-underline-offset:3px}a:focus-visible{outline:2px solid var(--gold);outline-offset:3px}
.wrap{max-width:1040px;margin:0 auto;padding:0 24px}
header{border-bottom:1px solid var(--line)}
header .wrap{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px 24px;padding-top:18px;padding-bottom:18px}
.brand{font-family:var(--serif);font-size:1.35rem;letter-spacing:.04em;text-decoration:none}.brand b{color:var(--gold);font-weight:600}
nav{display:flex;flex-wrap:wrap;gap:4px 22px;font-size:.95rem}nav a{text-decoration:none;color:var(--muted);padding:6px 0}
nav a:hover,nav a:focus-visible{color:var(--text)}
.eyebrow{font-size:.78rem;letter-spacing:.28em;text-transform:uppercase;color:var(--gold);margin:0 0 14px}
h1{font-family:var(--serif);font-weight:500;font-size:clamp(2.2rem,7vw,3.6rem);line-height:1.08;margin:0 0 18px;text-wrap:balance}
h2{font-family:var(--serif);font-weight:500;font-size:1.4rem;line-height:1.2;margin:0 0 12px}
footer{border-top:1px solid var(--line);color:var(--muted);font-size:.88rem;margin-top:64px}
footer .wrap{display:flex;flex-wrap:wrap;justify-content:space-between;gap:6px 24px;padding-top:22px;padding-bottom:28px}
footer a{color:var(--muted)}footer a:hover{color:var(--text)}
/* hub */
.intro{padding:64px 0 40px}.lead{max-width:58ch;color:var(--muted);font-size:1.08rem;margin:0}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:6px;overflow:hidden;display:flex;flex-direction:column}
.plate{aspect-ratio:16/10;display:grid;place-items:center;padding:18px;overflow:hidden}
.plate img{max-width:100%;max-height:100%;object-fit:contain;display:block;min-height:0}
.plate .mark{font-family:var(--serif);font-size:clamp(2.4rem,6vw,3.4rem);letter-spacing:.06em;color:#f3e6c8;text-align:center;line-height:1.1}
.card .body{padding:18px 20px 22px;display:flex;flex-direction:column;gap:10px;flex:1}
.card .row{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:auto}
.pill{display:inline-block;font-size:.72rem;letter-spacing:.16em;text-transform:uppercase;border:1px solid var(--line);color:var(--muted);padding:6px 12px;border-radius:999px;text-decoration:none}
a.pill:hover{color:var(--text);border-color:var(--muted)}
.pill.play{border-color:var(--gold);color:var(--gold)}
.contact{margin:64px 0 0;padding:40px 0 0;border-top:1px solid var(--line)}
.contact p{color:var(--muted);max-width:58ch;margin:0 0 10px}.contact a{color:var(--text)}
@media(max-width:900px){.grid{grid-template-columns:repeat(2,1fr)}}
@media(max-width:600px){.intro{padding:44px 0 30px}.grid{grid-template-columns:1fr}}
/* documents */
.doc{max-width:760px;margin:40px auto 0;background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:28px 32px}
.doc h1{font-size:clamp(1.7rem,5vw,2.2rem)}.doc h2{font-size:1.1rem;font-family:var(--sans);font-weight:600;color:var(--gold);margin-top:1.9em}
.doc p,.doc li{color:#c9d2d6}.doc .date{color:var(--muted);margin-top:-6px}
.doc table{border-collapse:collapse;width:100%;font-size:.93rem;margin:10px 0}
.doc th,.doc td{border-bottom:1px solid var(--line);padding:8px 6px;text-align:left;vertical-align:top}
.doc th{color:var(--text);font-weight:600}
@media(max-width:600px){.doc{padding:22px 18px;margin-top:20px}}
"""


def page(title, body, desc="Games from Medhaneeka.", nav=True):
    links = ('<nav aria-label="Main"><a href="./#games">Games</a><a href="support.html">Support</a>'
             '<a href="privacy.html">Privacy</a>'
             f'<a href="{CFG["company_site"]}/">Company home ↗</a></nav>') if nav else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<link rel="icon" href="{asset('favicon.png')}">
<style>{CSS}</style>
</head>
<body>
<header><div class="wrap"><a class="brand" href="./">MEDHANEEKA <b>GAMES</b></a>{links}</div></header>
<main class="wrap">
{body}
</main>
<footer><div class="wrap">
<span>© {date.today().year} {E(CO)} · {E(CITY)}</span>
<span><a href="support.html">Support</a> · <a href="privacy.html">Privacy</a> · <a href="terms.html">Terms</a> · <a href="delete-data.html">Delete your data</a></span>
</div></footer>
</body>
</html>
"""


def mail(subject=""):
    q = f"?subject={subject.replace(' ', '%20')}" if subject else ""
    return f'<a href="mailto:{EMAIL}{q}">{EMAIL}</a>'


# ---------- hub ----------
def card(g):
    if g.get("logo"):
        style = f"background:{g['plate']}" + (";padding:0" if g["slug"] == "black-swan" else "")
        rnd = ' style="border-radius:22%"' if g.get("round") else ""
        plate = f'<div class="plate" style="{style}"><img src="{asset(g["logo"])}" alt=""{rnd}></div>'
    else:
        ink = g.get("markInk", "#f3e6c8")
        plate = (f'<div class="plate" style="background:{g["plate"]}"><span class="mark" '
                 f'style="color:{ink}">{E(g["mark"])}</span></div>')
    pills = []
    if g.get("released") and g.get("play_id"):
        pills.append(f'<a class="pill play" href="https://play.google.com/store/apps/details?id={g["play_id"]}">Get it on Google Play</a>')
    else:
        pills.append('<span class="pill">Coming soon</span>')
    if g.get("kind"):
        pills.append(f'<span class="pill">{E(g["kind"])}</span>')
    return (f'<article class="card">{plate}<div class="body"><h2>{E(g["name"])}</h2>'
            f'<div class="row">{"".join(pills)}</div></div></article>')


def hub():
    n = sum(1 for g in GAMES if g.get("kind") != "App")
    body = f"""<section class="intro">
<p class="eyebrow">The games studio of Medhaneeka</p>
<h1>Games in the making.</h1>
<p class="lead">{n} games and one app are on their way to Google Play. Details and store links will appear here as each one launches.</p>
</section>
<section id="games" class="grid" aria-label="Games">
{''.join(card(g) for g in GAMES)}
</section>
<section class="contact" id="contact">
<p class="eyebrow">Get in touch</p>
<h2>Help, questions and business enquiries.</h2>
<p>Write to {mail()}. For help with a game, see the <a href="support.html">support page</a>.</p>
<p>{E(CFG['brand'])} is the games division of {E(CO)}, {E(CITY)}.</p>
</section>"""
    return page(CFG["brand"], body, "Games from Medhaneeka, coming soon to Google Play.")


# ---------- privacy ----------
AUD = {
    "children": "a game for young children",
    "general": "a game for a general audience. It is not designed for young children",
    "adults": "an app for adults aged 18 and over",
}


def game_policy(g):
    name = E(g["name"])
    collects_nothing = not (g["ads"] or g["purchases"] or g["online"])
    s = [f'<h1>Privacy Policy — {name}</h1><p class="date">Effective date: {TODAY}</p>',
         f'<p>{name} is published by <strong>{E(CO)}</strong>, {E(CITY)}, under the brand {E(CFG["brand"])} '
         f'("we", "us"). This policy covers the Android app and any web version of the game.</p>',
         f'<p>{name} is {AUD[g["audience"]]}.</p>',
         '<h2>What we collect</h2>']
    if collects_nothing:
        s.append('<p><strong>Nothing.</strong> The game has no accounts, no sign-in, no chat, no advertising, '
                 'no in-app purchases, no analytics and no tracking. It does not ask for your contacts, location, '
                 'camera, microphone, photos or files, and it does not read your advertising ID. We do not collect, '
                 'sell or share any personal data.</p>')
    else:
        s.append('<p>We collect only what the features below need. We never sell personal data.</p>')
    s.append('<h2>What stays on your device</h2><p>Your progress, saved games and settings are stored only on your own '
             'device, in the game\'s own storage. They are never sent to us. Uninstalling the game or clearing its '
             'data in your phone\'s settings deletes them.</p>')
    if g["ads"]:
        if g["audience"] == "children":
            s.append('<h2>Advertising</h2><p>The game shows ads only from ad services certified under Google Play\'s '
                     'Families policy. Ads are never personalised and are never based on a child\'s behaviour. '
                     'The game does not collect the advertising ID from children.</p>')
        else:
            s.append('<h2>Advertising</h2><p>The game is free and shows ads, served by <strong>Google AdMob</strong>. '
                     'Ads appear only at natural breaks, such as after a level ends, and can be closed. To show and '
                     'measure ads, AdMob may collect your device\'s advertising ID, an approximate location from your '
                     'IP address, device and app information, and how you interact with ads. How Google uses this '
                     'information is explained at <a href="https://policies.google.com/technologies/partner-sites">'
                     'policies.google.com/technologies/partner-sites</a>.</p>'
                     '<p>Where the law requires it (for example in the European Economic Area and the United Kingdom), '
                     'the game asks for your consent before any personalised ads are shown, and you can change your '
                     'choice later in the game\'s settings. Anywhere, you can reset or delete your advertising ID in '
                     'your phone\'s settings (Settings → Google → Ads), which stops ads from being personalised to you. '
                     'Players we know or believe to be under 18 are shown only non-personalised ads.</p>')
        s.append('<p>Watching an optional "rewarded" ad is always your choice; the reward is described before the ad starts.</p>')
    if g["purchases"]:
        s.append('<h2>In-app purchases</h2><p>Purchases are made through <strong>Google Play Billing</strong>. '
                 'Google handles the payment; we never see or store your card, UPI or bank details. We receive only '
                 'what is needed to deliver and restore what you bought: an order number, the item bought and its '
                 'purchase status. Purchases stay linked to your Google account and can be restored if you reinstall. '
                 'Refunds follow Google Play\'s refund policy; you can also write to us.</p>')
    if g["online"] and not g["purchases"]:
        s.append('<h2>Internet use</h2><p>The game connects to the internet only for the features described above.</p>')
    s.append('<h2>Children</h2>')
    if g["audience"] == "children":
        s.append('<p>The game is designed for children and is offered under the Google Play Families policy. '
                 + ('Because no personal information is collected, there is nothing for which parental consent is '
                    'required under laws such as COPPA (United States), the GDPR (European Union) or India\'s Digital '
                    'Personal Data Protection Act.' if collects_nothing else
                    'We collect no personal information from children beyond what is described above, and we follow '
                    'COPPA, the GDPR and India\'s Digital Personal Data Protection Act.') + '</p>')
    else:
        s.append('<p>The game is not directed at children under 13, and we do not knowingly collect personal data from '
                 'children. If you believe a child has given us personal data, write to us and we will delete it.</p>')
    s.append('<h2>Your rights</h2><p>Under India\'s Digital Personal Data Protection Act 2023 and other laws that apply '
             'to you, you can ask what personal data we hold about you, ask us to correct or delete it, and withdraw any '
             f'consent you gave. Write to {mail("Privacy request")}. We answer within 30 days. If you are not satisfied, '
             'you may complain to the Data Protection Board of India. See also <a href="delete-data.html">how to '
             'delete your data</a>.</p>')
    s.append('<h2>Changes to this policy</h2><p>If a future version of the game changes how it handles information, '
             'this page will be updated before that version is released, and the effective date above will change.</p>')
    s.append(f'<h2>Contact and grievance officer</h2><p>{mail("Privacy - " + g["name"])}<br>{E(CO)}, {E(CITY)}</p>')
    return page(f"Privacy Policy — {g['name']}", f'<article class="doc">{"".join(s)}</article>',
                f"Privacy policy for {g['name']} by {CFG['brand']}.")


def yes(b):
    return "Yes" if b else "No"


def site_policy():
    rows = []
    for g in GAMES:
        link = ("Published before release" if g.get("own_policy")
                else f'<a href="privacy-{g["slug"]}.html">Read</a>')
        rows.append(f'<tr><td>{E(g["name"])}</td><td>{yes(g["ads"])}</td><td>{yes(g["purchases"])}</td><td>{link}</td></tr>')
    body = f"""<article class="doc">
<h1>Privacy Policy</h1><p class="date">Effective date: {TODAY}</p>
<p>This page covers the website <strong>games.medhaneekahealthcare.in</strong>, run by {E(CO)}, {E(CITY)}
("we"). Each of our games has its own privacy policy, listed below.</p>
<h2>What this website collects</h2>
<p>Nothing that identifies you. The site has no accounts, no forms, no cookies, no advertising and no analytics or
tracking scripts. Every page is a plain file with no code loaded from other companies.</p>
<h2>Server logs</h2>
<p>Like almost every website, our hosting provider's servers automatically record basic technical details of each
visit, such as the IP address, the time, the page requested and the browser type. These logs keep the service secure
and working. We do not use them to identify visitors or build profiles.</p>
<h2>If you email us</h2>
<p>If you write to us, we receive your email address and whatever you choose to tell us. We use it only to reply and
to fix the problem you report, keep it no longer than needed, and do not pass it to anyone else.</p>
<h2>Our games and apps</h2>
<p>What each title does today. A policy is updated before any version with a new feature is released.</p>
<table><thead><tr><th>Title</th><th>Ads</th><th>In-app purchases</th><th>Privacy policy</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table>
<h2>Children</h2><p>This website does not ask children, or anyone else, for personal information.</p>
<h2>Links to other sites</h2><p>This site links to our company website and, once a game is released, to its page
on Google Play. Those sites have their own privacy policies.</p>
<h2>Changes to this policy</h2><p>If this website changes how it handles information, this page will be updated
first and the effective date above will change.</p>
<h2>Contact and grievance officer</h2><p>{mail("Privacy")}<br>{E(CO)}, {E(CITY)}</p>
</article>"""
    return page("Privacy Policy — Medhaneeka Games", body)


def support():
    opts = "".join(f"<li>{E(g['name'])}</li>" for g in GAMES)
    body = f"""<article class="doc">
<h1>Support</h1>
<p>Need help with one of our games? Write to <strong>{mail("Support")}</strong>. We reply within two working days
(Monday to Saturday, Indian Standard Time).</p>
<h2>Help us help you quickly</h2>
<ul><li>The game's name</li><li>Your phone model and Android version</li>
<li>What happened, and what you expected to happen</li><li>A screenshot, if you can</li>
<li>For a purchase problem: the order number from your Google Play receipt (it starts with GPA.)</li></ul>
<p>Never send us your password, card, UPI or bank details. We will never ask for them.</p>
<h2>Purchases and refunds</h2>
<p>Purchases are processed by Google Play. You can ask Google for a refund from
<a href="https://play.google.com/store/account/orderhistory">your Google Play order history</a>; Google's refund
policy is at <a href="https://support.google.com/googleplay/answer/2479637">support.google.com/googleplay/answer/2479637</a>.
If an item you paid for did not arrive, write to us with the order number and we will put it right.</p>
<h2>Lost progress</h2>
<p>Progress is saved on your phone. Uninstalling a game or clearing its data deletes it, so please check before you do.</p>
<h2>Our titles</h2><ul>{opts}</ul>
<h2>Business enquiries</h2><p>Partnerships, press and publishing: {mail("Business enquiry")}.</p>
<p>{E(CO)}, {E(CITY)}</p>
</article>"""
    return page("Support — Medhaneeka Games", body, "Help with Medhaneeka games.")


def delete_data():
    body = f"""<article class="doc">
<h1>Delete your data</h1>
<p>This page explains how to delete data from games and apps published by {E(CO)} ({E(CFG['brand'])}).</p>
<h2>Games without an account</h2>
<p>Our games do not create accounts and keep your progress only on your phone. To delete everything, uninstall the
game, or open your phone's <em>Settings → Apps → [game] → Storage → Clear data</em>. Nothing is kept by us.</p>
<h2>Advertising data</h2>
<p>If a game shows ads, data collected by the ad service is handled by Google. You can delete your advertising ID in
<em>Settings → Google → Ads → Delete advertising ID</em>.</p>
<h2>Purchases</h2>
<p>Records of purchases are kept by Google Play. We keep the order numbers we receive only as long as the law
requires for tax and accounting (in India, up to 8 years), and delete them after that.</p>
<h2>Apps with an account</h2>
<p>If you created an account in one of our apps, you can delete it inside the app, or write to
{mail("Delete my account")} from the email address you signed up with. We confirm and delete your account and its
data within 30 days, except records the law requires us to keep.</p>
<h2>Emails you sent us</h2><p>Ask us at {mail("Delete my emails")} and we will delete our copies.</p>
</article>"""
    return page("Delete your data — Medhaneeka Games", body)


def terms():
    body = f"""<article class="doc">
<h1>Terms of Use</h1><p class="date">Effective date: {TODAY}</p>
<p>These terms apply to the games and apps published by {E(CO)}, {E(CITY)}, under the brand {E(CFG['brand'])}.
By installing or playing, you agree to them. Google Play's own terms also apply to downloads and purchases.</p>
<h2>Licence</h2><p>We give you a personal, non-transferable licence to play our games on your own devices. The games,
their art, music, characters and code belong to {E(CO)} or its licensors.</p>
<h2>Virtual items</h2><p>Coins, skins, outfits and other virtual items have no real-money value, cannot be exchanged
for money and cannot be sold or transferred outside the game. Our games have no gambling, betting or real-money
prizes. Any random reward always shows its odds before you choose it.</p>
<h2>Purchases</h2><p>Prices are shown in the store before you buy, including taxes. Payment is handled by Google Play.
Refunds follow Google Play's refund policy; if a purchased item does not arrive, write to us and we will fix it.</p>
<h2>Fair play</h2><p>Do not cheat, hack, reverse-engineer or resell our games, or use them to break the law.</p>
<h2>Changes and availability</h2><p>We may update, change or retire a game. If a game with paid items is retired,
we will give notice in the game first.</p>
<h2>Liability</h2><p>The games are provided as they are. To the extent the law allows, we are not liable for indirect
loss. Nothing here limits your rights as a consumer under Indian law.</p>
<h2>Law</h2><p>These terms are governed by the laws of India, and the courts at Nagpur have jurisdiction.</p>
<h2>Contact</h2><p>{mail("Terms")}</p>
</article>"""
    return page("Terms of Use — Medhaneeka Games", body)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    pages = {"index.html": hub(), "privacy.html": site_policy(), "support.html": support(),
             "delete-data.html": delete_data(), "terms.html": terms()}
    for g in GAMES:
        if not g.get("own_policy"):
            pages[f"privacy-{g['slug']}.html"] = game_policy(g)
    for name, text in pages.items():
        assert "assets/" not in text, name
        (OUT / name).write_text(text, encoding="utf-8")
    pub = CFG.get("admob_publisher_id", "").strip()
    if pub:
        (OUT / "app-ads.txt").write_text(f"google.com, {pub}, DIRECT, f08c47fec0942fa0\n", encoding="utf-8")
    (OUT / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")
    with zipfile.ZipFile(HERE / "site-upload.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(OUT.iterdir()):
            z.write(f, f.name)
    for f in sorted(OUT.iterdir()):
        print(f"{f.name:32} {f.stat().st_size // 1024:>4} KB")
    print("wrote", OUT.relative_to(HERE.parent), "and games-site/site-upload.zip")


if __name__ == "__main__":
    main()
