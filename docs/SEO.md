# SEO and release notes

The December 2026 redesign focuses on high-volume AI token procurement. It retains the existing domain, GitHub Pages workflow and Google Search Console HTML verification file.

## December 7 model and resource update

The supported list is now Claude, Gemini, DeepSeek, Kimi and Seedance throughout Token Supply, support, homepage, inquiry selections, metadata and structured data. The business positioning supplied by the company emphasizes stable, high-purity API key resources. It does not add purity percentages, dedicated-key claims, source certifications, a fixed uptime SLA or guaranteed immunity from provider restrictions.

Seedance is described as video generation rather than text-only token access. Inquiry copy asks for video count, duration, resolution and the specific billing unit separately from text input/output tokens. Official product reference: https://www.byteplus.com/en/product/seedance (reviewed December 7, 2026). Article publication dates remain December 6; updated content uses the new editorial date.

## What changed

Sixteen indexable English pages have unique titles, descriptions, canonical URLs, Open Graph and Twitter metadata. They include the homepage, model supply, audience hub, four workload-specific landing pages, three practical guides, insights hub, FAQ, contact, company and legal pages.

JSON-LD includes Organization and WebSite entities, page types, breadcrumbs, a token procurement Service, BlogPosting entities and a FAQPage whose answers match visible content. FAQ markup does not imply eligibility for Google FAQ rich results; those are restricted to certain authoritative health and government sites. No aggregate ratings, fake pricing, unsupported provider affiliations or fabricated social profiles are included.

The social image is a real local JPEG with declared dimensions 1200 × 675. Assets and fonts are self-hosted in production, and images below the fold are lazy-loaded with explicit dimensions. Visible content is static HTML and does not require JavaScript for indexing.

The sitemap lists only canonical, indexable pages and uses the significant rewrite date as lastmod. Old GPU service and H100/A100 comparison URLs are removed and return the GitHub Pages custom 404. They are not redirected to unrelated Token pages. The existing cost-reduction guide URL is retained and rewritten around AI token costs.

## Checks after deployment

1. Verify the GitHub Actions Pages run and deployment commit.
2. Confirm the website’s custom-domain DNS and valid TLS certificate. At the pre-release check, GitHub Pages reported custom domain `greatvision.net` and HTTPS enforcement off, while the repository CNAME and existing SEO canonical base were `www.greatvision.net`. Both HTTPS hosts failed hostname certificate validation. The code redesign does not alter DNS or GitHub Pages domain settings; reconcile the domain/certificate configuration before relying on canonical HTTPS URLs or Google crawlability.
3. In Search Console, test the homepage, token-supply page and four audience pages with URL Inspection. Request indexing after the domain serves valid HTTPS.
4. Check the existing sitemap submission at `/sitemap.xml` and resubmit if necessary. The verification file remains unchanged.
5. Review query and page performance after Google recrawls. A sitemap and structured data do not guarantee indexing or rankings.

## Maintenance

Change the copy/templates in `scripts/build_site.py`, then run `python3 scripts/build_site.py`. Generated output is committed as plain HTML. The generator’s `DATE` is an explicit editorial release date, not the rebuild clock. Update it only for a substantive content release, not as a ranking tactic. The original backup repository is independent and has not been changed.

The inquiry form prepares an email draft locally. There is no backend delivery, payment, live balance dashboard or analytics integration. Do not describe an inquiry as sent until the user sends the email.

Official social URLs are not yet supplied. Social buttons show a clear request-for-link notice; no guessed URLs appear in Organization.sameAs.

## Official references

- https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
- https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes
- https://developers.google.com/search/docs/appearance/structured-data/faqpage

Self-hosted fonts are licensed under the SIL Open Font License; license texts are in `assets/fonts/`.
