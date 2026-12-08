# Workflow: Monthly Growth Audit

Run once a month (or after major releases).
1. Startup protocol; read last monthly report.
2. GSC analysis (`gsc-analysis.md`) with `--prev` last snapshot; compute KPIs: clicks, impressions, **commercial-intent impression share**, positions for Cluster A/B queries, indexed pages, tool→product click-through (if tracked).
3. **Verify outcomes** of changes shipped ≥14 days ago (from the log): improved / no change / worse / too early. Write verified outcomes into the log. If a change hurt, propose rollback.
4. Technical re-check (indexation, sitemap, robots, 404s, CWV).
5. Duplicate/cannibalization re-scan; ManyChat hub status.
6. Free-tool funnel metrics and copy review.
7. GEO spot checks (5–10 prompts across engines; record qualitatively) and refresh llms.txt if present.
8. Competitor data refresh (pricing/features pages; update dates).
9. Trust/claims review: pricing consistency, outdated statements, new proof available.
10. Produce next-30-days plan (≤7 tasks, scored). Save new dated report; update memory files.
