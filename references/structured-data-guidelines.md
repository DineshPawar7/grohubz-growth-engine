# Structured Data Guidelines (verify eligibility on Google's current docs)

Rules: JSON-LD, matches visible content, no fabricated ratings/reviews, one source of truth utility, validate syntax (`seo_validate.py`) and with Google Rich Results Test/Schema validator when possible.

| Type | Where | Notes |
|---|---|---|
| Organization | home / About | name, url, logo, sameAs (only real profiles), contactPoint (real) |
| WebSite | home | name/url; SearchAction only if a real site search exists |
| SoftwareApplication (or WebApplication) | product/home/pricing | applicationCategory e.g. BusinessApplication; `offers` only with verified price; **no aggregateRating/review without real, visible, first-party-eligible reviews** |
| Article/BlogPosting | blog | headline, author (real person/org), datePublished/dateModified accurate, image |
| BreadcrumbList | most pages | mirrors visible breadcrumbs |
| FAQPage | optional | Rich results restricted for most sites since 2023; only if visible FAQ exists; low priority |
| HowTo | — | Google deprecated HowTo rich results; don't add for rich-result purposes |
| WebApplication | free tools | name, description, applicationCategory, free offer (price 0) only if true |
| Product/Review for comparisons | **avoid** | self-serving review markup is ineligible/misleading |

Keep dates real; update `dateModified` only on substantive edits. Remove schema that contradicts page content.
