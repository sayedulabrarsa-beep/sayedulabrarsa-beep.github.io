# Duplicate and Search-Intent Review — 60-Topic Programme

**Date:** 19 December 2026  
**Scope:** Preliminary repository search on the live `main` branch, focusing on exact topic names and closely related existing Health Tips pages. This is a first-pass cannibalisation review, not a full semantic crawl or Google Search Console query analysis.

## Confirmed related coverage and required differentiation

| New draft | Existing live coverage found | How the new article should remain distinct |
|---|---|---|
| Allergic rhinitis | [Montelukast: Uses, Side Effects and the Mood Warning](/health-tips/montelukast-uses-side-effects-warning/) | New article is the condition overview: symptoms, triggers, assessment and general care. Link to montelukast only for medicine-specific detail. |
| Anaemia | [Iron Deficiency vs Anaemia: What Is the Difference?](/health-tips/iron-deficiency-vs-anemia/) and Bangla equivalent | New article covers anaemia broadly, including causes beyond iron deficiency, symptoms and tests. Existing article remains the focused comparison. |
| Diabetes foot care | [Early Signs of Diabetes](/health-tips/early-signs-of-diabetes/) | Existing page briefly mentions daily foot checks. New article is the detailed foot-care guide, including inspection, footwear, wound warning signs and care. |
| Food safety | [Food Poisoning: What to Do at Home](/health-tips/food-poisoning-what-to-do-at-home/) and Bangla equivalent | New article focuses on prevention, handling, storage, cooking and cross-contamination. Existing page covers what to do after illness starts. |
| Stroke warning signs | [High Blood Pressure in Simple Words](/health-tips/high-blood-pressure-in-simple-words/) | Existing page briefly names stroke red flags. New article is the dedicated emergency recognition and bystander-action guide. |
| COPD | [Dust and Air Pollution: Protect Your Lungs](/health-tips/air-pollution-protect-your-lungs/) | New article focuses on COPD symptoms, spirometry, diagnosis and long-term care. Existing page covers environmental exposure reduction. |
| Atopic eczema | [Winter Dry Skin, Cracked Lips and Scabies](/health-tips/winter-dry-skin-cracked-lips-scabies/) | Related skin-health content, not a direct duplicate. New article focuses on atopic eczema; use the existing page only to distinguish other itchy-skin conditions. |

The seven new drafts now include contextual internal-link recommendations and explicit scope boundaries in their editorial/SEO notes.

## Search results with no direct exact-match article found

The initial repository keyword searches did not surface a dedicated live Health Tips page for these sampled topics:
- Lactose intolerance
- Malaria
- Blood donation
- Cataracts
- Fatty liver / MASLD
- Gout
- Hearing loss
- Chronic kidney disease
- PCOS
- Menopause
- Colorectal cancer
- Breast cancer
- UTI
- Kidney stones
- COPD (a related air-pollution article exists, but not a COPD overview)
- Anaphylaxis (no exact-match page surfaced)

A search result not appearing is not proof that no related content exists. The final check must compare the full live sitemap and article index, then review Search Console impressions/queries and canonical URLs before publishing.

## Other partial overlaps to review during HTML conversion

- Asthma/inhaler content should link to, but not repeat, general air-pollution and respiratory content.
- AMR content should distinguish national surveillance and stewardship from patient-level antibiotic-use guidance.
- Medication reconciliation and medication adherence are separate search intents: transitions-of-care accuracy versus taking a prescribed regimen correctly.
- Menstrual health and menopause should be cross-linked where useful but retain distinct life-stage intent.
- CKD, kidney stones and NSAID kidney safety must remain separate: chronic kidney function, stone disease and medicine-related renal risk respectively.

## Actions taken

- Added contextual internal-link notes to the seven drafts listed above.
- Kept new article topics rather than deleting them where existing pages only mention a related symptom or one small subtopic.
- No live page, navigation, URL, metadata, DNS, hosting or publishing workflow was changed.

## Before publication

- [ ] Full sitemap and Health Tips index duplicate review.
- [ ] Google Search Console query/page overlap review.
- [ ] Confirm existing target URLs and anchors still resolve.
- [ ] Add the recommended contextual links during page-data implementation.
- [ ] Verify each page has a distinct title, H1, meta description, canonical and primary search intent.
