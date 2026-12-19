# SayedulAbrar.site — Editorial Draft Standards

**Status:** Working drafts only. Nothing in this folder is published or indexed.  
**Programme:** 30 days / 60 topic pairs. Each topic includes English and Bangla versions.  
**Scope:** Article research, source verification, full bilingual drafting, medical/scientific safety review, editorial review, on-page SEO planning, technical implementation readiness and publication QA.

## Important workflow preference

Do not create, store, or include image prompts, image briefs, or image-generation instructions in this repository. Image work is deferred. The user will request image prompts or images separately when needed.

## Draft quality gates

A topic must not be marked READY_TO_PUBLISH until all applicable checks are complete:

1. Primary-source research and source-level fact verification.
2. English editorial and scientific review.
3. Natural Bangla translation and local-language review.
4. Clinical/pharmaceutical safety review by an appropriately qualified reviewer.
5. Duplicate and cannibalisation check against the live website.
6. Search intent, title, description, headings, internal links and structured-data plan.
7. HTML implementation, mobile/accessibility checks, broken-link checks and canonical/hreflang validation.
8. Final live URL verification after approved deployment.

## Status meanings

- **IDEA:** topic selected, research not complete.
- **DRAFT:** bilingual draft exists; review and implementation remain.
- **IN_REVIEW:** research, scientific, editorial or local-language review is underway.
- **READY_TO_PUBLISH:** all required review and technical gates passed.
- **PUBLISHED:** deliberately merged/deployed and both language URLs verified.

Never imply that a Markdown draft is already a finished website article. Never claim publication without checking the live URLs.

## Publication safety

Keep the draft branch separate from `main`. Do not alter DNS, hosting or the live website as part of drafting. Merge or deploy only under the user's applicable publication approval.
