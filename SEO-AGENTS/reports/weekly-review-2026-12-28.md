# Weekly SEO Backlog Review — 28 December 2026

**Property:** https://sayedulabrar.site/  
**Search Console window:** 23–25 December 2026 (latest finalized three-day window)  
**Country:** Bangladesh  
**Devices:** All  
**Access:** Free recent-three-day view; no comparison period and no URL Inspection action.

## Executive summary

The strongest verified opportunities are the Malifa product page (341 impressions, average position 3.50), the Bangla expiry-date guide (77 impressions, average position 5.00), and the Bangla iron-tablet guide (52 impressions, average position 9.50). All three show zero clicks in this three-day window. These samples justify monitoring and SERP review, not immediate aggressive metadata changes.

The iron migration cleanup is prepared in PR #179. Its validation workflow passed, but GitHub now reports the PR as not mergeable; it remains open, unmerged and undeployed. The older noindex proposal in PR #77 is not mergeable and should not be merged as-is.

## Evidence

### Malifa
- URL: https://sayedulabrar.site/brands/malifa/
- 341 impressions, 0 clicks, 0% CTR, average position 3.50.
- Query “malifa 30” contributed 301 impressions at average position 3.60; “malifa” contributed 24 impressions at position 2.88.
- Current metadata already identifies Malifa 30, ferric maltol, uses, dose, food/PPI interactions and side effects.
- Recommendation: retain current title/description pending a longer sample and live SERP inspection. Confirm all product information against the official Navana insert; do not add unsupported claims.

### Bangla iron-tablet guide
- URL: https://sayedulabrar.site/health-tips/how-to-take-iron-tablets-properly-bangla/
- 52 impressions, 0 clicks, 0% CTR, average position 9.50.
- “আয়রন ট্যাবলেট খাওয়ার নিয়ম” contributed 34 impressions at position 9.88.
- Existing title/description already address timing, food, tea/coffee/dairy, vitamin C, interactions and missed doses.
- Recommendation: complete the direct internal-link migration in PR #179, then monitor. Do not add dosage recommendations without a clinical/source review.

### Bangla expiry-date guide
- URL: https://sayedulabrar.site/health-tips/expiry-date-vs-manufacturing-date-medicine-bangla/
- 77 impressions, 0 clicks, 0% CTR, average position 5.00.
- “মেয়াদ শেষ হওয়ার তারিখ” contributed 67 impressions at position 4.51.
- Current title closely matches the query; description explains EXP/MFG, month-year expiry, batch number and DGDA context.
- Recommendation: preserve current snippet for now. Inspect the live SERP and collect a longer observation window before changing metadata.

## GitHub implementation status

### PR #179 — direct canonical iron links
- URL: https://github.com/sayedulabrarsa-beep/sayedulabrarsa-beep.github.io/pull/179
- State: open; GitHub currently reports not mergeable; not merged; not deployed. Re-check and resolve the branch conflict before attempting a merge.
- Validation: Pull request validation workflow completed successfully.
- Changes: PPI article generator, supplement content generator and brand FAQ links now target the canonical English/Bangla Health Tips URLs; Bangla legacy fragment link replaced by the dedicated Bangla canonical URL.
- Next: normal review/approval, merge, deploy, then test canonical and legacy paths in production.

### PR #77 — noindex redirect stubs
- State: open; GitHub reports not mergeable.
- Recommendation: do not merge as-is. A noindex directive is not a server-side 301 and may not be the best migration signal. Validate Google-selected canonical and the redirect strategy first.

### PR #83 — SEO agent framework
- Merged on 16 December 2026 (merge commit `f1ba66d2d429e0d117b39aab1372836a13865189`).
- The prior `SEO-AGENTS/OPERATIONS.md` incorrectly stated it was unmerged; this review corrects that status.

## Additional migration signal from the latest GSC opportunity feed

The 23–25 December opportunity feed also flags the query “আয়রন ট্যাবলেট কখন খেতে হয়” against the legacy `/blog/how-to-take-iron-tablets-properly-bangla/` route and the canonical `/health-tips/` route. It returned 7 impressions and two page URLs (5 impressions for the legacy URL and 2 for the canonical URL in the related-page breakdown). Treat this as a migration/canonical consolidation signal, not proof of duplicate article content. PR #179's direct-link changes remain relevant, but the old route's live response and Google's selected canonical need validation before deciding whether to add `noindex` or change redirect behaviour.

## Remaining blockers

1. Google URL Inspection: unavailable through the connected GSC actions. Need declared canonical vs Google-selected canonical, indexing verdict and last crawl for the iron and expiry old/canonical URLs.
2. CDN edge redirects: a genuine HTTP 301 cannot be configured through ordinary GitHub Pages HTML. Edge/CDN access must be available and explicitly approved.
3. Full analytics: current GSC access is limited to three days; no 28-day comparison, GA4, backlink index or field Core Web Vitals data was verified.
4. Medical review: any substantive clinical or dosage change requires a source-level review.
5. Internal-link audit: a 75-article link matrix was not found in the repository; it remains a separate audit deliverable.

## Next actions

1. Complete PR #179 review/approval and deployment through the normal release process.
2. Verify legacy and canonical URLs in production; request URL Inspection through a supported connection.
3. Keep Malifa and expiry metadata unchanged until longer-window data and SERP review justify a test.
4. Prepare the 75-article internal-link matrix with validated destinations, language pairing and descriptive anchors.
5. Reassess onset/peak/duration, bioequivalence and Drug vs Medicine only with current query/page evidence.
6. Review off-page prospects manually; no outreach has been sent.

## Guardrails

No production article was edited or published in this review. No PR was merged, no deployment was triggered, no outreach was sent and no clinical claims were changed.
