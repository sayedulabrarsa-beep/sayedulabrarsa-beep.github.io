# SEO Agent Operations Plan

## Status — 16 December 2026
- Portable agent definitions exist for Claude Code, Codex and Cursor.
- GitHub PR #83 contains the initial framework and remains unmerged.
- SMEPost Search Console access for https://sayedulabrar.site/ is limited to finalized recent-three-day data, with no comparison period.
- SEOcrawl AI requests currently return insufficient_credits; GA4 property access could not be verified.
- Existing weekly SEO review and daily pharma blog publishing automations are already configured. Do not create duplicate schedules.

## Verified GSC opportunities
Window: 11–13 December 2026 only. This three-day sample is directional, not a 28-day trend.
1. Bangla expiry-date vs manufacturing-date article: 200 impressions, 1 click, 0.5% CTR, average position 7.07. Test a clearer, intent-matched title and meta description.
2. Bangla iron-tablet guide: 135 impressions, 0 clicks, average position 8.88. Inspect query mix and revise snippet without unsafe dosage claims.
3. Drug-action onset/peak/duration article: 51 impressions, 0 clicks, average position 15.96. Lower priority; inspect query mix before changes.
4. Bioequivalence Bangla article: “bioequivalent meaning in bengali”, 5 impressions, average position 8.8. Very small sample; improve answer coverage only after review.
5. “sayedul abrar” appears across About, homepage, Achievements and Education. Review entity targeting and internal links; do not merge distinct pages blindly.
6. “drugs vs medicine” appears across /health-tips/drug-vs-medicine/ and /blog/drug-vs-medicine/. Inspect canonical/redirect and language/content relationship before any consolidation.

## Limitations
- Three days cannot establish a sustained traffic decline or seasonality.
- CTR benchmarks are estimates, not guaranteed outcomes.
- Backlink totals, field Core Web Vitals and AI citation performance were not verified.
- GA4 access was unavailable through the connected data tools in this run.

## Weekly operating loop
1. Run the weekly technical smoke audit and inspect its artifact.
2. Review latest finalized GSC opportunities; compare 28-day periods when full access is restored.
3. SEO Manager delegates to relevant specialists.
4. Produce a ranked action list with URL, query, evidence, effort, risk and validation.
5. Prepare proposed changes on a feature branch; obtain approval before merge/deploy.
6. Verify off-page prospects manually; draft outreach only.
7. Measure outcomes after an appropriate observation window.

## Technical smoke audit
The workflow .github/workflows/seo-health-check.yml fetches the public XML sitemap and checks up to 150 pages for HTTP status, title, meta description, H1, canonical, noindex, HTML language, image alt text and JSON-LD parse validity. It uploads Markdown and JSON reports as GitHub Actions artifacts. It is read-only and does not commit to the site or submit URLs to search engines.

It is not a replacement for Google URL Inspection, a full crawler, field Core Web Vitals, backlink index or medical fact-checking.
