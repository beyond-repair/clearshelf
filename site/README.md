# ClearShelf — curated directory of free & freemium tools for freelancers and creators
Live: https://adl-clearshelf.vercel.app/ (Vercel project adl-clearshelf, prj_iF8CwK7x25z2sSJiAOSn0Gb0yqKJ, production deployment dpl_273X6Fs1MwcWKaZ6vDpvvCKjvGrr, Dec 22, 2026 ~11:40 PM ET)
Type: curated directory (different from Dec 21 Q4 Tax Kit, a digital product).

## What it is
53 hand-listed online tools in 7 categories (Writing & editing, Design & images, PDF & files, Money & admin, Time & productivity, SEO & web, Email & newsletters), with in-browser search and category filters (also via #category hash). Pages: / (directory), /about.html (about, disclosure, privacy). Static site; vercel.json at root, files under public/ (same layout as adl-q4taxkit).

## Why this type / niche (research notes, Dec 22, 2026)
- Type rotation: Dec 21 was a digital product. Existing types: affiliate comparison sites, paid micro-tool, digital products, Apify actor, marketplace (RelicMarket), DeFi scanner. A curated directory is not yet covered.
- Demand: web search for "free tools for freelancers / writers" returns many listicles and tool directories (e.g. toolradar.com, becomeawritertoday.com, toolsprobe.com, myfreelancekit.com), which shows ongoing search interest; competition is moderate-to-high, so traffic will depend on SEO and promotion.
- How directories earn (sources: tangiblewp.com/blog/make-money-directory-website, directory-launch.com/blog/monetizing-a-directory): featured/sponsored placements, affiliate links, cross-promotion of own products.
- Risk-free fit: no accounts, no inventory, no spend; static hosting on the existing Vercel hobby team.

## Monetization (honest)
- Live at launch: the approved Moosend affiliate link (https://trymoo.moosend.com/bl9omheijnct, 302 -> moosend.com with ps_partner_key), labelled "Affiliate link" on the card and in the top disclosure. Payout setup for Moosend/PartnerStack is still pending on William's side (see streams.json).
- Cross-promotion of own products: Q4 Tax Kit (labelled "Our network", plus a panel pointing to the free calculator and $9 workbook ahead of Jan 15, 2027) and ShipSmoke (labelled "Our network").
- Future: clearly labelled sponsored placements. Not sold now; the page says placement is free and not for sale.
- No checkout on this site (it is not a digital product).

## Build / deploy
- Edit src/tools.json, then run: python3 src/build.py (writes public/).
- Deploy: Vercel connector createDeployment, team team_4aDQrUagdcT5IAYmdRTxQPOd, name/project adl-clearshelf, target production, files = vercel.json + public/*, projectSettings.framework null.

## Indexing
- IndexNow ping Dec 22, 2026 ~11:40 PM ET: HTTP 202 (accepted). Payload: indexnow_payload.json. Key file served at /80e6015e7e054c031c714fa7933d1a00.txt.
- Google Search Console: not submitted.

## Listing
- Not listed anywhere yet. Every launch/web directory checked earlier (promo-kits/directories.md) needs either an account (needs William's approval) or a public form submission (external posting, needs approval). Candidates needing no account but a form submission: Launching Next, Curlie, Viesearch, SoMuch. Listing copy below.

Listing copy:
- Name: ClearShelf
- URL: https://adl-clearshelf.vercel.app/
- Tagline: Free tools directory for freelancers and creators
- Short description: ClearShelf is a hand-picked directory of 53 free and freemium online tools for freelancers, writers and solo creators, grouped into writing, design, PDF and files, money and admin, time tracking, SEO and email. Search and filter in the browser; no signup. Affiliate and ownership disclosures are shown on the page.
- Category: Business / Freelancing / Tools directory
