# scripts/

Pure-stdlib Python 3.9+ (no installs).

| Script | Purpose |
|---|---|
| `gsc_analyze.py <dir> [--out f.md] [--prev dir]` | Parse GSC CSV exports → totals, trend, query-intent classes, commercial-impression share, opportunity buckets, cannibalization hints, URL anomalies, indexing summary, period comparison. Refuses to overwrite an existing report. |
| `seo_validate.py --dir out/` or `--base URL --paths …` / `--sitemap …` | Validate rendered HTML: title/meta, H1, headings, canonical, noindex, JSON-LD validity, alt, internal links. Exit 1 on errors. |
| `log_change.py --page … --problem … …` | Append a structured entry to `memory/optimization-log.md`. |
| `check_skill.py` | Lint this skill (frontmatter, references, links). Run after editing the skill. |

Typical flow: `gsc_analyze.py gsc/ --out memory/reports/gsc-2026-12-08.md` → edit pages → `npm run build` → `seo_validate.py --dir out/` (or run dev server and use `--base http://localhost:3000`) → `log_change.py`.
