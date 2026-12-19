# Content Quality Audit — 60-Topic Bilingual Programme

**Audit date:** 19 December 2026  
**Branch:** `editorial-drafts/60-article-programme`  
**Scope:** 59 newly prepared English–Bangla Markdown draft pairs plus the one existing bilingual wastewater-surveillance article carried forward from `main`.  
**Status:** Preliminary structural and source-quality audit. This is not a qualified clinical sign-off, professional Bangla copy-edit certificate, or publication approval.

## What was checked

- Confirmed the PR contains 59 newly drafted bilingual Markdown files.
- Inspected article headings, English/Bangla structure, SEO metadata, FAQ and safety sections, source lists, local-context notes and stale repository references.
- Reviewed the current site article template and its actual Health Tips generator.
- Rechecked selected high-risk and Bangladesh-specific claims against current authoritative and local sources.
- Searched for common stock AI-writing phrases. This is only a style check; no detector can reliably certify that text is or is not AI-generated.

## Corrections already made

### 1. Antimicrobial resistance in Bangladesh

File: `amr-surveillance-bangladesh-iedcr-2025/en-bn-draft.md`

- Updated the title and opening so the 2025 report is no longer incorrectly presented as the latest available surveillance period.
- Added the November 2026 surveillance summary for July 2025–June 2026: 99,867 samples, 85,520 culture-positive isolates, about 78% Gram-negative organisms, *E. coli* 33%, *K. pneumoniae* 21%, and 795/1,118 bacteria–antibiotic result combinations with susceptibility of 60% or lower.
- Clearly explained that laboratory combinations are not patient treatment-failure rates and cannot be used to choose an individual antibiotic.
- Kept the 2025 primary report's detailed data in a separate section.
- Removed a stale reference to a deleted image-prompt file.
- Avoided quoting facility counts as interchangeable because the report summary and IEDCR programme page describe active/contributing sites differently.
- Added BSS and *The Daily Star* references for the newer update. The complete 2026 primary report and its detailed MDR denominators still need direct verification before more detailed 2026 statistics are added.

### 2. Malaria in Bangladesh

File: `malaria-bangladesh-symptoms-testing-prevention/en-bn-draft.md`

- Added DGHS-reported 2025 data: 10,162 cases and 16 deaths.
- Added the district breakdown reported for Bandarban, Rangamati, Cox's Bazar and Khagrachhari.
- Added the December 2026 government programme context that direct interventions continue in 13 districts.
- Clarified that concentration in high-burden districts does not mean malaria occurs only there.
- Added dated Bangladesh sources alongside WHO and the national strategic plan.

### 3. Stronger authoritative source coverage

Added further authoritative references to:
- Osteomyelitis: PIDS/IDSA paediatric guideline and IDSA adult vertebral osteomyelitis guideline.
- Rheumatic heart disease: WHO 2024 prevention and diagnosis guideline.
- Colorectal cancer: NHS symptoms and referral guidance.
- Hypothyroidism: NHS diagnosis and treatment guidance.
- Peripheral artery disease: NHLBI symptoms and CDC overview.
- Anaemia: NHS iron-deficiency anaemia guidance.

These sources strengthen the research base; they do not replace local clinical review.

## Design and implementation findings

The existing site should remain visually unchanged. The established Health Tips article system is:

- `_src/health_articles.py` builds paired English and Bangla pages.
- `_src/health_content_*.py` contains article data.
- The existing `how-do-medicines-work-in-the-body` pages are the generator's layout template.
- `_src/data/health_tips.json` controls Health Tips listing membership.
- `_src/health_tips.py` refreshes the Health Tips list and removes those entries from the Pharma Blog list.
- The generator preserves the established article structure, shared navigation, metadata, canonical/hreflang relationships, structured data, quick answer, story, doctor box, key takeaways, FAQ, references, author card and related links.

**Documentation discrepancy to resolve before implementation:** `_src/README.md` describes blog source files under `_src/content/blog/<slug>.json`, but that directory currently contains only `.gitkeep`. Health Tips pages are actually built by `health_articles.py` from `health_content_*.py`. Do not assume the JSON convention applies to this 60-topic Health Tips programme. The existing generator and template should be followed.

## Programme-wide issues to resolve before HTML build

1. **Claim-level citations:** most drafts currently have source lists, but not every medical claim is mapped to a precise source. Add source notes to the relevant paragraphs/claims during the content-data conversion; do not invent references.
2. **Bangladesh-specific guidance:** several articles still contain explicit local-review requirements. Confirm local testing access, treatment availability, referral pathways, emergency contacts and national programme guidance before publication.
3. **Clinical safety:** verify red flags, children/pregnancy advice, medicine warnings, test interpretation and all numerical thresholds with a qualified reviewer.
4. **Bangla language quality:** a professional Bangla editor should review terminology, natural phrasing, reading level and regional clarity. Avoid translating English sentence structures word-for-word.
5. **Structure normalisation:** some source files use inconsistent Markdown heading levels or combined-language H1s. The final English and Bangla pages must each have one clear H1 and a logical H2/H3 hierarchy.
6. **Local examples:** use familiar Bangladeshi food, work, family and healthcare examples only where they improve understanding and are medically appropriate. Avoid invented patient stories presented as real.
7. **Originality and overlap:** check each topic against existing live URLs immediately before build. Related topics such as anaemia/iron deficiency, eczema/psoriasis, IBD/IBS, thyroid disease, hypertension and kidney disease need clear search intent and distinct value.
8. **Media assets:** no image prompts or image briefs are stored in this repository. Article-specific cover and takeaway assets remain a separate task. Do not ship broken image paths or reuse an unrelated image just to fill a slot.

## Structural consistency findings

- All 59 draft files were found in PR #128.
- A further full-file pass normalised the heading hierarchy: all 59 new drafts now have exactly one H1 for the article title, plus separate English and Bangla section labels. All 59 were rechecked for paired-language content, FAQ sections and source references. Some source-section labels still vary (for example, “References”, “Sources” and “Sources for fact-checking”), but the references are present.
- Some files use a formal SEO brief; others use a shorter set of metadata fields and implementation notes. Normalise these fields in the final page data without forcing keywords into the reader-facing copy.
- Some shorter drafts should be expanded only where a genuine Bangladesh-specific explanation, practical example, safety clarification or source-backed detail is missing. Do not add filler to reach a word count.
- The draft programme is not yet HTML, is not yet visually previewed, and has not been deployed.

## Required gates before any article is marked ready

- [ ] Claim-by-claim source verification for English and Bangla.
- [ ] Independent clinical/pharmaceutical review by a suitably qualified professional.
- [ ] Bangladesh-specific pathway and service verification.
- [ ] Professional Bangla copy-edit.
- [ ] Live-site duplicate/cannibalisation review.
- [ ] Convert to the established article data structure and generator.
- [ ] Supply approved, article-specific media assets; verify all paths and alt text.
- [ ] Build on the draft branch using the active workflow only; never run retired `_src/build.py`.
- [ ] Check mobile, dark mode, accessibility, links, schema, canonical, hreflang and page speed.
- [ ] Author approval before merge/deploy.
- [ ] Verify both English and Bangla live URLs after deployment.

## Current publication status

**60/60 topics have draft material. 59/60 have new Markdown pairs; topic 1 is an existing bilingual article carried forward. No topic has independent clinical approval from this audit. No draft-branch article has been merged or published.**


## Second editorial pass — readability and Bangladesh context (19 December 2026)

Additional edits after the initial audit:

- Added Bangladesh-focused practical sections to 10 topic drafts: allergic rhinitis, constipation, lactose intolerance, atopic eczema, inhaler technique, menopause, Parkinson's disease, rheumatoid arthritis, systemic lupus erythematosus and urinary tract infection. The AMR and malaria articles also received separate Bangladesh-specific surveillance updates.
- Expanded the three shortest initial drafts (allergic rhinitis, constipation and lactose intolerance) with practical, non-filler guidance.
- Added further cholesterol fact-checking sources from MedlinePlus and NHLBI.
- Rechecked the article drafts for common stock AI-writing phrases such as “in this comprehensive guide”, “delve into”, “in today's fast-paced world” and “in conclusion”; none were found in the scan. This is not proof of human authorship or a reliable AI-detection result. The editorial goal is original, clear, useful writing rather than trying to evade detectors.
- Verified that the UTI article now includes a Bangladesh-specific antibiotic-safety section.

The new local sections avoid claiming that a particular test, specialist or medicine is available at every Bangladesh facility. They advise readers to seek qualified assessment and to confirm local service availability.

## Remaining editorial limits

This pass improves readability and local usefulness, but it does not constitute a full paragraph-by-paragraph clinical validation of all 59 drafts. All numerical thresholds, medication instructions, pregnancy/paediatric recommendations, national programme details and emergency/referral statements still require qualified review. Professional Bangla copy-edit remains outstanding.


## Full-file structure verification and heading repair (19 December 2026)

A second pass fetched the complete contents of all 59 new Markdown drafts (rather than relying on pull-request patch excerpts). The complete-file check confirmed:

- 59/59 have exactly one H1 article title.
- 59/59 have clearly labelled English and Bangla sections.
- 59/59 contain FAQ content in both language sections.
- 59/59 include source references/URLs; source heading labels vary by article and can be normalised during HTML conversion.
- Heading labels that had been authored as additional H1s were converted to H2s, preserving the title as the sole H1.
- LASA medicines and medication reconciliation now have explicit English/Bangla section labels.
- Healthy sleep heading hierarchy was corrected.
- Six articles received explicit bilingual safety or educational notes: AMR, diabetes foot care, inhaler technique, missed doses, NSAID/kidney safety and stroke.

**Correction to the earlier patch-only scan:** It had incorrectly suggested that the TB and UTI drafts lacked FAQs/source lists. Fetching their full files confirmed that both already contain four FAQs in English and Bangla plus three source references each. Those articles did not need FAQ/source repair.

This is a structural and editorial check only. It does not certify clinical accuracy, source validity at every claim, professional Bangla quality or publication readiness.
