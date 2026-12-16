# SEO Agent Operations Plan

## Status — 16 December 2026
- Portable agent definitions exist for Claude Code, Codex and Cursor.
- GitHub PR #83 contains the agent framework, weekly read-only technical smoke audit and off-page prospect register; it remains unmerged.
- SMEPost Search Console access for https://sayedulabrar.site/ is limited to finalized recent-three-day data, with no comparison period.
- SEOcrawl AI requests currently return insufficient_credits; GA4 property access could not be verified.
- Existing weekly SEO review and daily pharma blog publishing automations are already configured. Do not create duplicate schedules.

## Verified GSC opportunities
Window: 11–13 December 2026 only. This three-day sample is directional, not a 28-day trend.

### Important URL migration finding
The GSC opportunity feed identified the old /blog/ URLs for the expiry-date and iron-tablet Bangla articles. Repository inspection shows those old /blog/ paths are redirect stubs with canonical tags pointing to the current /health-tips/ URLs. Do not optimise metadata on the redirect stubs. Analyse and optimise the canonical destination pages instead, and check URL Inspection/canonical selection when full GSC access is available.

### Priority findings
1. **Iron-tablet Bangla canonical page:** /health-tips/how-to-take-iron-tablets-properly-bangla/ received 53 impressions, 0 clicks, average position 9.42 in the same three-day window. Page-insights returned query examples including “iron tablet khawar niyom”, “আয়রন ট্যাবলেট কতদিন খেতে হয়”, “আয়রন ট্যাবলেট দিনে কয়টা খাওয়া যায়” and “আয়রন ট্যাবলেট রাতে খাওয়া যায়”. The current title/description already cover timing, food, interactions and missed doses. Next: inspect SERP appearance and query-level relevance before changing snippet; medically review any dosage-related additions.
2. **Expiry-date Bangla article:** GSC's opportunity feed showed 200 impressions, 1 click, 0.5% CTR and average position 7.07 against the old /blog/ redirect URL. The canonical /health-tips/ page returned no page-insights rows in the available three-day view. Do not infer that the canonical page has 200 impressions or rewrite its metadata based on the redirect URL. Next: inspect URL Inspection, canonical/indexing status and query/page performance for the destination.
3. **Drug-action onset/peak/duration article:** 51 impressions, 0 clicks, average position 15.96. Existing title and description are present and relevant. Next: inspect query mix and SERP before testing a snippet; this is lower priority than pages nearer page one.
4. **Bioequivalence Bangla article:** query “bioequivalent meaning in bengali”, 5 impressions, average position 8.8. Very small sample; inspect answer coverage but do not create a duplicate article.
5. **“sayedul abrar” entity query:** GSC reports the query across About, homepage, Achievements and Education. These pages have distinct purposes; improve consistent identity signals and internal linking rather than consolidating them.
6. **“drugs vs medicine” URL overlap:** old /blog/drug-vs-medicine/ is a redirect stub pointing to /health-tips/drug-vs-medicine/. Current canonical page insights show 11 impressions and 0 clicks; the query “drugs vs medicine” had 3 impressions at average position 6.33 among returned query rows. Treat this as a URL migration/redirect signal, not confirmed cannibalisation, until URL Inspection and full query-page data verify otherwise.

## Limitations
- Three days cannot establish a sustained traffic decline or seasonality.
- CTR benchmarks are estimates, not guaranteed outcomes.
- Backlink totals, field Core Web Vitals and AI citation performance were not verified.
- GA4 property access was unavailable through the connected data tools in this run.
- SEOcrawl AI data access is blocked by insufficient connector credits.

## Weekly operating loop
1. Run the weekly technical smoke audit and inspect its Markdown/JSON artifact.
2. Review latest finalized GSC opportunities; compare 28-day periods when full access is restored.
3. SEO Manager delegates to relevant specialists.
4. Produce a ranked action list with URL, query, evidence, effort, risk and validation.
5. Prepare proposed changes on a feature branch; obtain approval before merge/deploy.
6. Verify off-page prospects manually; draft outreach only.
7. Measure outcomes after an appropriate observation window.

## Technical smoke audit
The workflow .github/workflows/seo-health-check.yml fetches the public XML sitemap and checks up to 150 pages for HTTP status, title, meta description, H1, canonical, noindex, HTML language, image alt text and JSON-LD parse validity. It uploads Markdown and JSON reports as GitHub Actions artifacts. It is read-only and does not commit to the site or submit URLs to search engines.

It is not a replacement for Google URL Inspection, a full crawler, field Core Web Vitals, backlink index or medical fact-checking.
