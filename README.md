# Great Vision — AI Token Supply

English website for GREAT VISION TECHNOLOGY PTE. LTD, Singapore. The site focuses on quote-based AI model token procurement for Telegram/AI Bot teams, AI SaaS companies, AI Agent/RAG companies and large enterprises.

Supported models: Claude, Gemini, DeepSeek, Kimi and Seedance. The core business advantage is access to stable, high-purity API key resources. Exact variants, key allocation, delivery, region availability and commercial terms are confirmed in a written quote. Seedance is a video generation model; video usage and billing units are scoped separately from text tokens. No provider affiliation, numerical purity score, fixed uptime or unrestricted-access guarantee is implied.

## Architecture

Plain HTML, CSS and vanilla JavaScript. GitHub Pages deploys the checked-in files through the existing `.github/workflows/deploy.yml`; no Node build or backend is required in production. The warm ivory, gold and charcoal design uses self-hosted DM Sans and Fraunces fonts and optimized local artwork.

There are sixteen indexable English pages: homepage, model supply, audience hub, four customer-specific pages, insights hub, three guides, FAQ, contact, about, privacy and terms. `404.html` handles unavailable URLs. Retired service pages are no longer published. Core URLs, CNAME and the Search Console verification file are retained.

## Develop and maintain

```sh
python3 scripts/build_site.py
python3 scripts/site_check.py
python3 -m http.server 8080
```

Edit the shared templates and content in `scripts/build_site.py`, styles in `css/style.css` and interactions in `js/main.js`. The generator emits ordinary HTML and `sitemap.xml`. `scripts/page_manifest.json` lists canonical pages. Fonts are licensed under SIL OFL; license texts are included in `assets/fonts/`.

The contact form prepares an inquiry in the browser. The visitor must send it from an email app or copy it into an email. There is no automatic message submission, payment processing, live wallet, customer dashboard or production analytics script. Social URLs have not been supplied, so the icons display an explicit request-for-link notice instead of pointing to guessed profiles.

## SEO

Each indexed page has a unique title/description, canonical, Open Graph and Twitter card. JSON-LD covers the company, site, breadcrumbs, token procurement service, articles and visible FAQs. The sitemap includes only canonical indexable URLs. See `docs/SEO.md` for release checks and the existing custom-domain certificate issue.

## Company contact

GREAT VISION TECHNOLOGY PTE. LTD

112 Robinson Road #03-01

Singapore 068902

Email: greatvision01@hotmail.com
