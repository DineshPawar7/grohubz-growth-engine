# Workflow: GSC Analysis

**Trigger:** "Analyze my latest GSC data." **Output:** report from `templates/gsc-report.md` saved to `memory/reports/gsc-YYYY-MM-DD.md`; snapshot copied to `memory/gsc-history/`.

## Steps
1. Locate exports. Run: `python scripts/gsc_analyze.py <exports-dir> --out memory/reports/gsc-<date>.md [--prev memory/gsc-history/<older-dir>]`
   It produces totals, monthly trend, opportunity buckets, intent classification, cannibalization candidates, URL anomalies, indexing summary.
2. **Do not stop at the script.** Interpret with the codebase: for each top finding open the page, check title/H1/intent/links.
3. Required analyses:
   - Totals: clicks, impressions, CTR, avg position; trend by month/week; compare to previous snapshot.
   - **High impressions, low CTR** (≥100 impressions, CTR <1% ⇒ investigate): snippet match, intent mismatch, AI Overview/SERP-feature suspicion (position 1–5 with ~0 clicks usually means the query is answered on the SERP or the result isn't what users want).
   - **Position 5–20** with commercial or product-adjacent intent = near-term wins.
   - Declining pages/queries (needs ≥2 periods; with one export say "trend within window only").
   - Query→page mapping; **cannibalization** (same intent across multiple URLs — needs the page+query export or Search Console API data; the standard separate Queries/Pages CSVs can only hint at it. State this limitation.)
   - Irrelevant traffic (brand-confusion queries, pasted prompts, unrelated topics).
   - Countries/devices: CTR gaps (e.g., US high impressions/low CTR vs India) → check which queries drive them before concluding.
   - Free-tool pages with impressions → candidate contextual journeys.
   - Indexing: map each issue type to affected URLs (request the page-level export from GSC if only counts exist).
   - Conversions: only if analytics/signup data supplied; otherwise "cannot verify".
4. **Classify queries** into: Brand · Competitor/alternative · Core product · Educational · Free tool · Off-intent · Junk. Report share of impressions and clicks per class. Track the *commercial share of impressions* as a headline KPI.
5. **Prioritize** with the scoring system. Max 10 actions; mark which are existing-page edits.
6. Do not recommend a keyword purely on volume; do not retarget a page to an off-intent query.
7. Save report + update memory. Record the baseline metrics so later runs can compare.

## Follow-up verification (after changes)
Compare the same pages/queries ≥14 days after deployment vs the equivalent prior period; note seasonality (e.g., Diwali content). Log result in `memory/optimization-log.md` as "Outcome (verified)". Don't claim success from <14 days or tiny samples (<30 impressions).

## Known limitation: sampling & anonymized queries
GSC omits rare queries; totals ≠ sum of rows. Say so when relevant.
