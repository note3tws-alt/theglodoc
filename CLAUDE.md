# THEGLODOC (theglodoc.in) - project handoff for Claude Code

Personal website + brand media kit for **Dr. Athmika Prakash** (doctor, certified consultant medical cosmetologist, health educator, creator; Kannur, Kerala). Client contact/owner: Abhishek Prakash (Dubai). Brand name is written THEGLODOC.
Instagram @the.glodoc (https://www.instagram.com/the.glodoc/, 13.2K followers), YouTube @The.glodoc (https://www.youtube.com/@The.glodoc), email drathmika999@gmail.com, "4,000+ patient consultations", online + offline.

## Site goal (11 Dec 2026)
The website exists to win paid Instagram brand collaborations. Consultations were removed from the site on 11 Dec 2026 at the client's request (no /consultations/ page, no patient enquiry path; /consultations/ 301s to /). "4,000+ patient consultations" stays only as an experience credential. Do not add consultation offers back unless asked.

## Design rules (keep)
Theme v3 "editorial" (11 Dec 2026, replaces v2): warm ivory `--ivory:#f8f4ec` page, cream `--cream:#efe7da`, soft sage `--sage:#a7b59c`, muted mint `--mint:#e2ebe1`, deep forest `--forest:#1f3a2c` (the only CTA colour), warm charcoal `--charcoal:#2a2724`, white. Fonts (self-hosted in `fonts/`): Cormorant Garamond for headlines, with an italic forest `<em>` accent word in h1/h2; DM Sans for body and UI. Sticky header that turns ivory/blurred on scroll, full-screen mobile menu, pill buttons, arch-framed portrait, hairline lists instead of boxes, forest feature sections, dark forest footer. All CSS is `seo/design.css`, all JS is `seo/app.js` (no other CSS/JS). Only the name "Dr. Athmika" animates (per-letter, once); consultations count 1 -> 4,000+; the brand logo strip scrolls slowly (pauses on hover, static for reduced motion); scroll reveals are gentle and off for reduced motion. On phones the home hero shows the photo first. No phone/WhatsApp. No "Doctor · Creator · Vlogger" line. Hero H1: "Hi, I'm Dr. Athmika." (name stays inside `<em class="nm">` for the letter animation). Copy voice (11 Dec 2026 rewrite): first person ("I", "my"), warm and plain, mixed sentence lengths; avoid stock AI phrasing ("explained clearly", "doctor-explained", "whether you're", "trusted partner") and superlatives Instagram count is `13.2K+` (data/site.json, includes the +).
Photos: only real photos of Dr. Athmika. `photos/portrait.jpg` is the one portrait; `photos/stills/` are stills from her own Reels (see its README). Replace a still with a real photo of the same name to upgrade it.

## Layout
- `data/site.json` SINGLE SOURCE for every editable fact/statistic (followers, audience insights, languages, GA4 ID, collaborations, press). Empty values are hidden on the site and PDF, never shown as placeholders.
- `seo/build.py`  CURRENT generator. Run from project root: `python3 seo/build.py` -> writes `site-seo/` (pages, responsive WebP images, `config.js`, media kit PDF, share image) and `deploy-packages/glodoc-seo-deploy.zip`. Reads `data/site.json`, `photos/`, `thumbs/`, `icons/`, `fonts/`, `brand-logos/`, `brand-videos/`. Needs Pillow, node + playwright (PDF and OG image via `seo/pdf.js`). Home, about, health education + 4 topic pages, videos, contact and 404 are defined here.
- `seo/design.css` and `seo/app.js`: the design system and all behaviour (menu, reveals, FAQ accordion, YouTube/brand video lightbox, video filters, contact form picker, forms, GA4 events).
- `seo/pages_growth.py` (exec'd by build.py): /brand-partnerships/, /media-kit/ (+ 4-page PDF), /editorial-policy/, /medical-disclaimer/, /privacy-policy/, /terms/. Partnership copy follows the compliance findings in `reports/SEO-Growth-Report.md` section 9.
- `data/site.json` `instagramGallery`: the Instagram band on the homepage (image path, caption, optional Reel URL).
- `seo/keywords.py` regenerates `reports/keyword-research-v2.csv`, regional maps and `keyword-to-url-mapping-v2.csv`.
- `templates/ARTICLE-TEMPLATE.md` structure, schema and compliance checklist for health articles.
- `seo/test.js` Playwright test (serves `site-seo/` on :8099): links, one H1, JSON-LD, overflow at 1280/820/390/360px, all three forms, mobile menu, video lightbox, FAQ, filters, PDF. `node seo/test.js`. `node seo/shot.js <dir> [scale] [pages...]` takes full-page desktop and phone screenshots.
- `seo/docs.py` regenerates `reports/keyword-research.csv`, `keyword-to-url-mapping.csv`, `90-day-content-calendar.csv` (writes to `deliver/`; create that dir or edit the path).
- `site-seo/` built output (11 pages + 404, sitemap, robots, `_headers`, `_redirects`). `deploy-packages/glodoc-seo-deploy.zip` is the same, ready for Netlify.
- `site/` and `deploy-packages/glodoc-deploy.zip` = the single-page version live BEFORE the SEO work. `legacy/` holds the older generators (`gen/refine.py` makes the single page; `legacy/deploy.py`).
- `reports/SEO-Growth-Report.md` (26 Nov 2026) latest report: compliance findings, missing info, roadmap. Read it first. `reports/SEO-Report.md` is the earlier 22 Nov audit.
- `site/config.js` editable values (`window.SITE`): instagramFollowers, consultations, email, URLs.

## Hosting / infra (no credentials here)
LIVE HOSTING (since 6 Dec 2026): Hostinger serves theglodoc.in from the `hostinger` branch, which `.github/workflows` rebuilds from `site-seo/` + `hosting/hostinger/` on every push to main. So merging to main publishes the site. Forms post to "/", `.htaccess` routes POST to `hosting/hostinger/form.php`, which emails drathmika999@gmail.com. Forms: `partnership` (/brand-partnerships/), `partnership-quick` (brand tab on /contact/), `contact` (general tab on /contact/). The Netlify notes below are history.
GitHub auto-deploy: `netlify.toml` publishes the committed `site-seo/` folder with no build command, so after `python3 seo/build.py` commit `site-seo/` and push. Requires the Netlify project to be linked to note3tws-alt/theglodoc (Project configuration > Build & deploy > Link repository) and the production branch set.
Netlify drag-and-drop deploy (zip with `index.html` at top level; team "drathmikaprakash", project theglodoc, also theglodoc.netlify.app). Netlify Forms: `partnership` (full form on /brand-partnerships/), `partnership-quick` (homepage) and `contact` (honeypot `bot-field`; `window.GLODOC_LIVE=true` is set in the built pages so forms post to "/").
Domain theglodoc.in at Hostinger: A @ -> 75.2.60.5, CNAME www -> theglodoc.netlify.app, TXT google-site-verification (Search Console domain property `sc-domain:theglodoc.in`). Hostinger sent a domain email verification to theworldstoriez@gmail.com due 24 Nov 2026 - check it was completed.
Claude in Chrome cannot operate app.netlify.com in Dr. Athmika's profile ("Blocked"), so deploys are manual.

## State (26 Nov 2026)
- The 11-page SEO build is live (verified /about/ on 26 Nov). The growth pages (brand partnerships, media kit, trust pages) are built and tested but NOT deployed yet; deploy after the client reviews report section 9.
- After deploy: re-submit https://theglodoc.in/sitemap.xml in Search Console and request indexing for /, /about/, /brand-partnerships/, /media-kit/.
- GA4 not set up (needs Measurement ID).

## Hard rules for health/YMYL content
No invented credentials, registration numbers, testimonials, stats or medical facts; no guaranteed outcomes; no unreviewed medical articles (Dr. Athmika reviews, add WHO/ICMR/MoHFW references, author box, dates, disclaimer). No VideoObject schema until each video's upload date/title/description are known. No Physician/LocalBusiness schema without a verified registration and a real practice address. No location landing pages (no Dubai page unless real UAE audience data + permit route). She is BHMS (homoeopathy, regulated by NCH): never imply MBBS/specialist/UAE licence. Partnerships: no prescription medicine/medical device endorsement (OTC supplements allowed case by case since 5 Dec 2026, claims checked against label), no superlatives, paid content always disclosed. Keyword volumes were NOT available (Ahrefs free plan); never fabricate them - use Keyword Planner / Search Console.

## Open items
FMC = Fellowship in Medical Cosmetology (confirmed 26 Nov 2026); FMC issued by ILAMED (confirmed 30 Nov 2026); she is open to product posts (product education format stays, within compliance rules); still confirm BHMS wording; confirm Kannur wording and offline consultation details/fees; consider replacing "most viewed and favourite health influencer" with a measurable fact; Instagram follower auto-update would need the Instagram Login API (instagram_business_basic) + a server-side token (Netlify Function), refresh about every 60 days; Malayalam articles per the 37-row calendar.
