# How this site is built

The current website is maintained through its existing page sources, article generators and GitHub Actions workflows. **Do not run `_src/build.py`.** It is a retired generator and intentionally exits unless `ALLOW_OLD_GENERATOR=1` is set; enabling that flag can overwrite current homepage, navigation and article pages.

For article and discovery-data changes, follow the active workflow in `.github/workflows/featured-stacks.yml`. It restores Health Tips pages to the generator working directory, runs the specific generators, then moves Health Tips pages back to `/health-tips/` and leaves compatibility pages at the former `/blog/` URLs. Preserve this order. Do not run a partial sequence unless you understand its effects.

For scheduled article releases, use `.github/workflows/scheduled-articles.yml`. It is manual-dispatch only and requires the author-approval input to be explicitly checked. A scheduled date or ordinary repository push is not publishing approval.

Make changes on a feature branch and open a pull request. Run the relevant tests and inspect the generated diff before merging. Never push directly to `main` or manually trigger a publishing workflow without explicit author approval.

Folders that start with an underscore are not published by GitHub Pages.

Styles: `assets/style.css`. Scripts: `assets/site.js`. Images: `assets/img/`.

## Adding a blog post or vlog post

Create one JSON file per post:
- Blog: `_src/content/blog/<slug>.json`, images in `assets/img/blog/`
- Vlog: `_src/content/vlog/<slug>.json`, images in `assets/img/vlog/`

```json
{
  "slug": "my-first-post",
  "title": "Post title",
  "date": "2026-10-27",
  "summary": "One or two sentences shown on the list page and in search results.",
  "cover": "/assets/img/blog/my-first-post.jpg",
  "cover_alt": "Describe the picture",
  "tags": ["Pharmacy", "Medicine"],
  "youtube": "optional YouTube video id (vlog)",
  "body": [
    {"type": "p", "text": "A paragraph."},
    {"type": "h2", "text": "A heading"},
    {"type": "img", "src": "/assets/img/blog/figure-1.jpg", "alt": "What the picture shows", "caption": "Optional caption"},
    {"type": "ul", "items": ["Point one", "Point two"]},
    {"type": "quote", "text": "A highlighted line"}
  ]
}
```

The Blog and Daily Vlog list pages stay hidden from search engines until the first post exists.

## Home blog stacks
Home "Featured from the Pharma Blog" is generated: add an entry to _src/data/blog_stacks.json (newest date shows first), then run `python3 _src/blog_stacks.py`.


## Mandatory navigation standard for every new article

Every new English and Bangla article page must use the current site-wide navigation without redesigning or replacing its header. Keep the established header markup and load these shared stylesheets in addition to `assets/style.css`:

```html
<link rel="stylesheet" href="/assets/nav-pill.css?v=sa-20261219-nav-restore">
<link rel="stylesheet" href="/assets/site-polish.css?v=sa-20261219-nav-restore">
```

Also load `/assets/site.js?v=sa-20261219-nav-restore` so the shared search control, centered logo, animated navigation row, and menu overlay are initialized. Do not create an article-specific navigation bar or override the shared navigation CSS. Before publishing any new article, compare its header and navigation assets with the current homepage and an existing current article (for example, the GMP article). Preserve the current navigation exactly across all new pages.


## Legacy brand-page bootstrap

`_src/brand_pages.py` is a legacy one-time bootstrap generator. Current `/brands/*/` pages include later design and SEO enhancements that are not fully represented in its template. Do not run it during routine maintenance; it now requires the explicit `--legacy-rebuild` flag. Maintain the current brand-page HTML together with its source snapshot, use `_src/brand_faq_inject.py <slug>` for FAQ-block generation, and use `_src/portfolio_cabinet.py` for the active portfolio cabinet output.
