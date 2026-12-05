# SkillSprint NSCT

Free, independent, static NSCT preparation site built with HTML, CSS and vanilla JavaScript. No build dependencies, backend, login, analytics or ad scripts.

## Run locally

Serve the folder over HTTP for the interactive site and offline caching; browsers restrict `fetch` and service workers on `file://`. For example, run `python -m http.server 8000`, then open `http://localhost:8000`.

## Deploy

Upload the folder to GitHub Pages, Cloudflare Pages or Netlify. Files use paths relative to the project root and work under a GitHub Pages project subpath. Before public launch, set `SITE_URL` near the top of `scripts/build_site.py` to the deployed site's canonical base URL and rerun the generator so canonical links, social metadata, `sitemap.xml` and `robots.txt` use the real site. For GitHub Pages project sites, include the repository path, for example `https://username.github.io/repository`. To activate ads after publisher approval, fill your publisher ID and top/content ad slot IDs in `assets/js/ads-config.js`, set `enabled: true`, then review the privacy/consent requirements and publish your exact ads.txt record. This local ad-choice UI is not a certified CMP; use a Google-certified TCF CMP when required for your audience. Also re-check official exam details. The Contact page creates a local feedback-note download; connect a monitored contact channel if one is available. Do not activate analytics without separately reviewing consent and privacy disclosures.

## Content

`scripts/build_site.py` generates the pages, course catalog and one JSON question file per unique course. Each Phase 2 file contains five sample questions only. Course topics are suggested study aids, not an official syllabus. Run `python scripts/build_site.py` after editing generator content.

## Phase 2 scope

There are 10 core and 29 unique domain sets (Computer Architecture is shared by CS and CE), 39 JSON files and 195 original sample records. Future 100-question banks are not included.

## Advertising setup

Ads are disabled until publisher approval and consent requirements are ready. Configure your own publisher ID and approved header/content slot IDs in `assets/js/ads-config.js`; never invent these values. The client-side ad choice is not a certified CMP. For personalized Google ads to EEA, UK or Switzerland users, implement a Google-certified CMP integrated with TCF as required by Google policy. Add only the exact publisher `ads.txt` record issued to your account. No traffic, approval or revenue is guaranteed.
