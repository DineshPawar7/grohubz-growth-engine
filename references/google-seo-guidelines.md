# Google SEO Working Guidelines (condensed; re-verify on developers.google.com/search)

- **People-first content:** original, useful, demonstrates experience/expertise; created for users, not to manipulate rankings. Scaled low-value content and expired/"parasite"-style tactics violate spam policies.
- **Titles/snippets:** Google may rewrite titles and use page content instead of meta descriptions. Write accurate, unique ones; don't rely on `meta keywords` (ignored).
- **Canonicalization:** use `rel=canonical` (absolute, self-referencing by default); keep sitemap, internal links, and canonicals consistent. Canonical is a hint. Redirects (301/308) for permanent moves; avoid chains.
- **noindex** removes a page from results; don't combine with robots.txt disallow (Google can't see the tag). `robots.txt` controls crawling, not indexing.
- **Sitemaps:** list canonical indexable URLs; `lastmod` only if accurate.
- **JavaScript:** content/links should be in rendered HTML; links need `<a href>`.
- **Core Web Vitals:** LCP ≤2.5s, INP ≤200ms, CLS ≤0.1 (field data in CrUX/GSC is what counts).
- **Mobile-first indexing:** mobile version must contain the same primary content/links/structured data.
- **Duplicate content** isn't a penalty per se but dilutes/consolidates signals; "crawled – not indexed" often indicates low unique value.
- **Spam to avoid:** keyword stuffing, doorway pages, scaled content abuse, fake reviews, link schemes, hidden text.
- **AI features (AI Overviews/AI Mode):** no special markup required; standard SEO fundamentals and crawlable, helpful content apply. Eligibility and traffic impact are not guaranteed.
- **Search Console:** CTR/position are averages; position 1–5 with ~0 clicks can signal SERP features or intent mismatch.
