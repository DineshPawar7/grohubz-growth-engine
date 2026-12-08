# Known Technical Issues

## Stack profile
_Not yet detected. Fill during first run (framework, router, rendering, metadata API, sitemap, robots, analytics, build/lint/test commands)._

## From GSC indexing export (2026-12; counts only — page lists not yet exported)
| Issue | Pages | Validation | Next step |
|---|---|---|---|
| Excluded by noindex | 7 | **Failed** | Export URLs; confirm each is intentional |
| Not found (404) | 15 | Started | Find linking sources; fix internal links |
| Alternate page w/ proper canonical | 8 | Started | Usually fine; confirm canonicals |
| Duplicate without user-selected canonical | 3 | Started | Add canonicals |
| Redirect error | 1 | Started | Find & fix |
| Page with redirect | 1 | Started | Update links/sitemap to final URL |
| Crawled – currently not indexed | 17 | Started | Quality/duplication/linking review |
| Discovered – currently not indexed | 6 | Passed | Monitor |

Indexed pages 108 → 180 and not-indexed 98 → 58 between 2026-09-14 and 2026-12-04.

## Suspected (from GSC URLs; verify in code)
- Mixed-case URL `/manychat-vs-groHubz-which-is-better-for-creators` (and a lowercase `/grohubz-vs-manychat`): duplicate/case-sensitivity risk.
- Several near-duplicate blog posts per topic (comparison + listicle clusters).
- Multiple overlapping core landing pages (`/instagram-dm-automation`, `/instagram-auto-dm`, `/instagram-dm-bot`, `/instagram-auto-reply-tool`, `/instagram-marketing-automation`, `/social-media-automation`).
