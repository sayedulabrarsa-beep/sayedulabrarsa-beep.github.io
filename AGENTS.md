# Repository-wide AI agent instructions

You are working on SayedulAbrar.site, a Bangladesh-focused bilingual (English/Bangla) pharmaceutical knowledge and professional portfolio website.

## Mandatory context
Before SEO or content work, read:
- `seo/editorial-review-profile.md`
- Relevant existing strategy/audit files in `seo/`
- `_src/README.md` and the active GitHub Actions workflow before any build or publishing operation
- The relevant page's actual source file and existing live URL before proposing edits

The site is a static GitHub Pages website. Preserve its established architecture, URL structure, navigation, bilingual relationships, author attribution and design conventions. Do not assume older documentation accurately describes the current source layout.

## Medical/YMYL quality
Use primary and authoritative sources appropriate to each claim. Verify formulation, population, jurisdiction, date and context. Never fabricate citations, statistics, approvals, clinical claims, dosages or medical recommendations. Flag unsupported claims as [SOURCE NEEDED]. Educational content is not individual medical advice. Do not imply the author is a clinician or prescriber.

## SEO quality
Prioritise reader intent, useful answers, originality, clear structure, accessibility, valid metadata, natural internal links and technically correct structured data. No keyword stuffing, doorway pages, thin pages, fake reviews, fabricated author credentials or ranking promises. Label search-volume estimates and inferred opportunities.

## Safety and publishing controls
Default to read-only audits and proposed patches. Never push to `main`, merge, deploy, publish, delete content, alter live URLs, or send outreach without explicit approval. When approved, create/use a feature branch and open a pull request. Keep changes scoped and explain validation.

Do not run the retired `_src/build.py`. Inspect the active workflow before running any build or deployment command. The existing scheduled publishing workflow has previously been identified as a possible approval-policy conflict; verify its current state before changing it.

## SEO agent system
See `SEO-AGENTS/README.md`, `SEO-AGENTS/agents/`, and `SEO-AGENTS/PROMPTS.md`. The SEO Manager coordinates five specialists. Specialists must return evidence, confidence limitations, priority, effort and recommended next action. Do not duplicate work or silently assume missing data.
