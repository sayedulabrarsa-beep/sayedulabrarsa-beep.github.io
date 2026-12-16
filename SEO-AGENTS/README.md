# Sayedul Abrar — AI SEO Agent Team

A portable, approval-first SEO operating system for SayedulAbrar.site. It provides one coordinating SEO Manager and five specialist agents for Claude Code, Codex and Cursor.

## Agents
- SEO Manager: triage, delegate, reconcile findings and maintain the prioritised roadmap.
- SEO Analyst: Search Console/GA4 performance, CTR, query-page opportunities and traffic diagnosis.
- Keyword Research: intent-led research, clustering, cannibalisation checks and editorial planning.
- On-page SEO: page briefs, titles, descriptions, headings, internal links, structured data and medical-content quality.
- Off-page SEO: ethical authority building, relevant citations/directories, community participation and outreach drafts.
- Technical SEO: crawl/indexation, sitemap, robots, canonicals, redirects, performance, accessibility and AI crawler discoverability.

## Install/use
1. Review `AGENTS.md` at the repository root.
2. Claude Code: agent definitions are in `.claude/agents/`. Ask Claude to use `seo-manager` or a named specialist.
3. Codex: agent profiles are in `.codex/agents/`. The root `AGENTS.md` supplies shared instructions. Start Codex in this repository and ask it to use the relevant specialist.
4. Cursor: `.cursor/rules/seo-agents.mdc` supplies shared project rules. Ask Cursor to follow the specialist prompt files in `SEO-AGENTS/agents/`.
5. For any AI coding agent, use the copy/paste prompts in `SEO-AGENTS/PROMPTS.md`.

## Data access
- Use the connected Google Search Console integration when available and authorised. Select the exact property `https://sayedulabrar.site/` or the verified domain property, as applicable.
- Use GA4 only when a connected property is available and its data coverage is confirmed.
- Otherwise request a Search Console export (Queries, Pages, Devices, Countries, Search appearance) and/or GA4 export. Never pretend data was accessed.
- Google Trends, autocomplete and public SERP checks are research signals, not verified search-volume data. Label estimates clearly.
- No paid SEO subscription or paid backlink purchase is required. Some optional integrations may have their own limits.

## Operating rules
- Audit and recommend by default; do not publish, merge, deploy, change live pages, or send outreach without explicit approval.
- Work on a separate branch and open a pull request for approved code changes.
- Preserve URLs, language variants, source content, existing site conventions and the existing build pipeline.
- Never run retired `_src/build.py`; inspect current build instructions and workflow first.
- The repository has a known publishing-control concern: inspect the current scheduled publishing workflow before changing automation.
- Treat health/pharmaceutical content as YMYL: primary/authoritative sources, claim-level citations, no invented references or medical advice.
- Do not invent metrics, keyword volumes, rankings, backlinks, indexation or tool access.
- Do not use link farms, automated comment links, paid links, reciprocal-link schemes or mass directory submissions.
- Separate facts, estimates, hypotheses and recommendations in every report.

## First command
"SEO Manager: run a baseline audit for SayedulAbrar.site. Inspect the repository and current live site, use available Search Console/GA4 data if connected, delegate relevant checks to the five specialists, and return a ranked action plan. Read-only; do not modify or publish anything."

## Folder map
- `agents/`: portable specialist role prompts.
- `PROMPTS.md`: reusable workflows.
- `../.claude/agents/`: Claude Code subagents.
- `../.codex/agents/`: Codex agent profiles.
- `../.cursor/rules/`: Cursor project rules.
