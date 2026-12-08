# Workflow: Technical SEO

**Trigger:** "Fix Grohubz technical SEO." Protect routes and functionality.

1. Stack profile (framework, router, rendering: SSR/SSG/CSR, metadata API, sitemap, robots, redirects, image pipeline, analytics).
2. **Indexation issues** (from GSC `Critical_issues.csv`, mapped to URLs): 
   - *noindex excluded (7, validation failed):* find each URL; intended? If a page that should rank is noindexed (via meta tag, header, or framework default), propose fix (approval for indexed-state flips).
   - *404 (15):* find source of links (internal/sitemap/external). Fix internal links; redirect only where a clear successor exists.
   - *Alternate with canonical (8), duplicate without canonical (3):* check canonical tags are absolute, self-referencing, consistent, host/protocol/trailing-slash normalized; mixed-case slugs.
   - *Redirect error / page with redirect (2):* fix chains/loops; sitemap must list final URLs only.
   - *Crawled/discovered – not indexed (23):* usually quality/duplication/low-internal-link signals; feed into dedupe and internal-linking workflows rather than technical hacks.
3. **Sitemap:** only canonical, indexable, 200 URLs; accurate `lastmod` (only when content truly changed); generated from route/content source; submitted in GSC.
4. **robots.txt:** allows crawling of content and CSS/JS; references sitemap; no accidental blocking; AI crawler policy per `references/ai-crawlers.md` (don't block search-oriented bots blindly; training-bot policy is a business decision → ask).
5. **Metadata:** one source of truth utility; unique title/description per route; canonical; OG/Twitter; `lang`; no meta keywords reliance.
6. **Rendering:** verify critical content/links/schema present in initial HTML (not only after JS). Soft-404 and client-only routing checks.
7. **Performance/CWV:** LCP image priority, dimensions, modern formats, lazy-load, font-display, bundle size on key templates, third-party scripts. Use Lighthouse/PageSpeed if available; else static review.
8. **404 page:** returns real 404 status, helpful links.
9. **Accessibility/semantics:** landmarks, heading order, labels, contrast, focus.
10. **Structured data:** per `references/structured-data-guidelines.md`.
11. Validate with build + `seo_validate.py`; run route smoke checks before/after to ensure no route disappeared.
12. Log each change; list items needing approval (redirects, noindex flips, robots rules).

**Never:** migrate frameworks, add SEO plugins unnecessarily, change URL structure without a map, remove traffic-earning pages.
