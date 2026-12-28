# SEO Agent Operations Plan

## Status — 28 December 2026
- The portable SEO agent framework and weekly read-only technical smoke-audit workflow were merged in PR #83 (merge commit `f1ba66d2d429e0d117b39aab1372836a13865189`). The previous statement that PR #83 was unmerged was stale.
- PR #179, “Fix internal links to the canonical iron-tablet guide”, is open but GitHub currently reports it as not mergeable. Its pull-request validation workflow completed successfully; no review submissions or inline review threads were returned. Re-check and resolve the merge conflict before any merge. It remains unmerged and undeployed.
- PR #77, “Prevent old Health Tips redirect stubs from being indexed”, remains open but GitHub reports it as not mergeable. Do not merge it as-is. The proposed `noindex,follow` on 64 client-side redirect stubs should not be applied blindly: first validate the migration/Google-selected canonical behaviour and consider the loss of consolidation signals.
- Connected Google Search Console property: `https://sayedulabrar.site/` (site owner). Current access is limited to the latest three finalized days; comparison data and URL Inspection are not exposed by this connector.
- SEOcrawl AI currently reports insufficient connector credits; GA4 access, backlink-index metrics, and field Core Web Vitals are not verified.
- Existing daily publishing and weekly SEO review automations are already configured. Do not create duplicate schedules. Publishing remains approval-controlled.

## Latest verified Search Console window
**23–25 December 2026; Bangladesh filter; all devices.** This is a three-day directional sample, not a trend or a reliable basis for causal claims.

| Page / query | Clicks | Impressions | CTR | Avg. position | Interpretation |
|---|---:|---:|---:|---:|---|
| `/brands/malifa/` | 0 | 341 | 0% | 3.50 | 301 impressions came from “malifa 30”; strong branded visibility, no clicks in this short window. |
| Bangla iron-tablet canonical page | 0 | 52 | 0% | 9.50 | Query “আয়রন ট্যাবলেট খাওয়ার নিয়ম” contributed 34 impressions at position 9.88. |
| Bangla expiry-date canonical page | 0 | 77 | 0% | 5.00 | “মেয়াদ শেষ হওয়ার তারিখ” contributed 67 impressions at position 4.51. This is now direct canonical-page evidence, distinct from the old redirect URL's earlier data. |

No prior-period comparison was available. Do not treat the connector's estimated CTR benchmark as a guaranteed outcome.

## Migration and canonical findings
- PR #179 updates stale English and Bangla iron-tablet links in the PPI generator, supplement content generator and brand FAQ data to point directly to the canonical `/health-tips/` pages. It also replaces the Bangla `#bn` fragment with the dedicated Bangla URL.
- Canonical English and Bangla iron pages already have self-referencing canonical URLs and reciprocal `en`, `bn` and `x-default` hreflang annotations.
- Old `/blog/` iron paths are compatibility stubs with canonical tags and client-side navigation. GitHub Pages ordinary HTML cannot issue a genuine HTTP 301; a true 301 requires an edge/CDN redirect rule.
- PR #77's noindex proposal is not approved for merge. Noindex is not a substitute for a server-side redirect and should be considered only after validating the migration strategy.
- Google-selected canonical, indexing verdict and last-crawl timestamps remain unverified because URL Inspection is not available through the connected Search Console actions.

## Prioritised backlog

### P1 — Complete the iron-tablet migration
1. Review and merge PR #179 only after the repository's normal approval process. Its PR validation workflow passed.
2. After deployment, directly test both canonical English/Bangla pages and both legacy paths, including query strings and fragments.
3. Request/perform Google URL Inspection for both legacy URLs and both canonical destinations when a suitable Search Console URL Inspection connection is available.
4. Continue improving the Bangla iron page only after a pharmacist/medical source review. Existing title and description already cover timing, food, tea/coffee/dairy, interactions and missed doses; do not add generic dose advice.

### P2 — Expiry-date page
- The canonical Bangla page now has 77 impressions at average position 5.00, with 67 impressions for “মেয়াদ শেষ হওয়ার তারিখ”. Its title already closely matches the query and the description explains EXP, MFG, month/year expiry and batch number.
- Keep the current snippet for now; inspect the live SERP and collect a longer data window before testing a rewrite.
- Check URL Inspection for the canonical destination and legacy route when available.

### P2 — Malifa product page
- The page received 341 impressions at average position 3.50; 301 were for “malifa 30”. Queries are predominantly navigational/brand-specific.
- Existing title and description already identify Malifa 30, ferric maltol, use, dose, interactions and side effects. Do not rewrite the snippet based on a three-day zero-click sample alone.
- Reassess after a longer window and compare the actual search result appearance with the official Navana insert. Avoid adding unapproved indications, price claims or unsupported efficacy claims.

### P3 — Other content and internal links
- Review query mix for the onset/peak/duration article and bioequivalence article before editing; the prior evidence was small and no new page-insights evidence is available in this run.
- Continue the 75-article internal-link audit as a separate deliverable: verify each destination against the live sitemap, preserve language pairing, use relevant contextual anchors and test links. No completed 75-article matrix was located in the repository during this review. Latest GSC opportunity output also flags the legacy Bangla iron redirect URL and the canonical destination for the same query (“আয়রন ট্যাবলেট কখন খেতে হয়”): 7 impressions in the three-day window, with the old `/blog/` route appearing as one of two pages. This is consistent with a migration/canonical consolidation issue, not proof of two competing article bodies; prioritize validating the old route's response and Google's selected canonical.
- Maintain distinct About, homepage, Achievements and Education pages for branded identity queries; improve consistency and relevant cross-linking without merging their separate intents.
- Recheck Drug vs Medicine after migration validation. The previous apparent overlap involved an old redirect stub and is not proof of true content cannibalisation.

### P4 — Off-page work
- Verify every prospect in `SEO-AGENTS/OFF-PAGE-PROSPECTS.md` before outreach. No outreach has been sent. Drafting or sending external outreach requires a separate explicit approval.

## Validation and approval rules
- The merged weekly smoke-audit workflow is read-only and checks up to 150 sitemap pages for HTTP status, title, meta description, H1, canonical, noindex, HTML language, image alt text and JSON-LD parse validity. Inspect its GitHub Actions artifact after each scheduled run.
- Do not claim Google indexing or selected-canonical status without URL Inspection evidence.
- Do not publish, merge, deploy, send outreach or purchase links without explicit approval.
- For health/pharmaceutical pages, require source-level medical review before changing clinical advice or dosage content.
