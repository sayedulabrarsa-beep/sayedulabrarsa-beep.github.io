# Weekly SEO Manager Review — 16 December 2026

**Property:** https://sayedulabrar.site/  
**GSC period:** 11–13 December 2026 (latest finalized three-day window returned)  
**Comparison:** Not available in current SMEPost GSC access tier  
**Filters:** All countries and devices  
**Status:** Evidence review completed; implementation recommendations only

## Executive summary

The most actionable opportunities are the Bangla iron-tablet guide and the Bangla expiry-date article, but the GSC opportunity feed points to legacy /blog/ redirect URLs for both. The current canonical destinations under /health-tips/ must be analysed and improved instead. The expiry page's canonical destination returned no page rows in the available period; the iron canonical page returned 53 impressions and no clicks.

A second URL-overlap signal for “drugs vs medicine” is also explained by an old /blog/ redirect stub pointing to the current /health-tips/ article. This is not confirmed content cannibalisation.

## Evidence

### GSC opportunities feed — 11–13 December
| Page/query | Observed metrics | Correct interpretation |
|---|---:|---|
| Legacy /blog/expiry-date-vs-manufacturing-date-medicine-bangla/ | 200 impressions, 1 click, 0.5% CTR, position 7.07 | Redirect stub; do not edit its snippet |
| Legacy /blog/how-to-take-iron-tablets-properly-bangla/ | 135 impressions, 0 clicks, position 8.88 | Redirect stub; use canonical target |
| /blog/onset-peak-duration-of-drug-action/ | 51 impressions, 0 clicks, position 15.96 | Existing title/meta are relevant; inspect query mix first |
| Bioequivalence Bangla article; query “bioequivalent meaning in bengali” | 5 impressions, position 8.8 | Very small sample |
| “sayedul abrar” | 4 pages reported: About, homepage, Achievements, Education | Distinct intent pages; do not merge |
| “drugs vs medicine” | 2 URLs reported by opportunity feed | One is an old redirect stub; migration signal, not proven cannibalisation |

### Canonical destination page insights
- /health-tips/how-to-take-iron-tablets-properly-bangla/: 53 impressions, 0 clicks, average position 9.42. Returned query examples: “iron tablet khawar niyom”; “আয়রন ট্যাবলেট কতদিন খেতে হয়”; “আয়রন ট্যাবলেট খেলে কি হয়”; “আয়রন ট্যাবলেট দিনে কয়টা খাওয়া যায়”; “আয়রন ট্যাবলেট দিনে কয়বার খেতে হয়”; “আয়রন ট্যাবলেট রাতে খাওয়া যায়”.
- /health-tips/expiry-date-vs-manufacturing-date-medicine-bangla/: no page rows in the current three-day page-insights response. Do not attribute the legacy redirect's 200 impressions to this canonical page.
- /health-tips/drug-vs-medicine/: 11 impressions, 0 clicks, average position 49.55 across page rows. Returned query “drugs vs medicine” had 3 impressions at position 6.33. This mixed query-level observation is not enough to infer a stable rank.

## Source-code inspection

The following legacy routes are redirect stubs and their canonical tags point to the corresponding /health-tips/ routes:
- /blog/expiry-date-vs-manufacturing-date-medicine-bangla/ → /health-tips/expiry-date-vs-manufacturing-date-medicine-bangla/
- /blog/how-to-take-iron-tablets-properly-bangla/ → /health-tips/how-to-take-iron-tablets-properly-bangla/
- /blog/drug-vs-medicine/ → /health-tips/drug-vs-medicine/

The current iron and expiry canonical pages already have descriptive Bangla titles and meta descriptions. Do not change metadata merely to chase a short-window CTR estimate. First validate URL Inspection, query mix, canonical selection and SERP appearance.

## Prioritised action plan

| Priority | Action | Why | Validation |
|---|---|---|---|
| P1 | Inspect GSC URL Inspection for both canonical /health-tips/ destinations and old redirect routes | Confirm Google-selected canonical and redirect/index status | URL Inspection: verdict, Google canonical, declared canonical, last crawl |
| P1 | Review iron-tablet article against its actual query mix | 53 canonical-page impressions, zero clicks, average position 9.42; queries span timing and usage questions | Re-check query/page performance after a meaningful window; medical-source review |
| P2 | Check expiry canonical indexing and page-query data | Redirect stub has 200 impressions, but canonical page-insights has no rows | Confirm sitemap inclusion and Google canonical; then measure destination URL |
| P2 | Review drug-vs-medicine redirect chain and sitemap/internal links | GSC overlap may reflect migration/redirect reporting | Confirm one canonical destination and no broken internal links |
| P3 | Inspect onset/peak/duration query mix and SERP | 51 impressions, position 15.96; metadata already present | Only revise title/description if actual query mismatch is established |
| P3 | Improve professional-identity page differentiation | Name query spans four distinct page intents | Review titles, internal links and entity consistency without merging pages |
| P4 | Improve bioequivalence article only if query demand persists | Five impressions only | Reassess after a longer window |

## Off-page research

A verified ethical prospect register and outreach drafts are in SEO-AGENTS/OFF-PAGE-PROSPECTS.md. Priority routes include DIU's Pharmacy Department/alumni channels, relevant peer-reviewed journals, and professional pharmacy bodies. None is a confirmed backlink placement. No outreach was sent.

## Data and execution limitations

- The SMEPost GSC connection currently exposes only three finalized days and no comparison window.
- SEOcrawl AI connector requests return insufficient_credits; its GSC, indexation and audit tools could not be used.
- GA4 property listing is also blocked by the connector credit error; no GA4 numbers are claimed.
- No backlink index or field Core Web Vitals evidence was available.
- The new weekly GitHub technical smoke-audit workflow is included in the draft PR, but it has not yet run.
- The existing article release workflow was inspected and is manual, with an explicit author-approval input. It was not changed.

## Approval status

No production content, metadata, URLs, sitemap, robots file or deployment workflow was changed. All proposed page edits and external outreach remain unexecuted pending approval.
