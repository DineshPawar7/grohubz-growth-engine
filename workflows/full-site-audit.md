# Workflow: Full Site Audit (report only)

**Trigger:** "Run Grohubz full SEO audit." **Output:** a new dated report from `templates/audit-report.md` in `memory/reports/`. **Do not rewrite pages in this mode.**

## Steps
1. **Startup protocol** (SKILL.md §1). Read previous audits; mark which findings are resolved/open.
2. **Stack & routes.** Detect framework/router; enumerate every route (file-system routes, dynamic routes + their data source, CMS/MD blog content, redirects config, sitemap entries). Build/refresh `memory/page-inventory.md` with: URL, type (home/product/use-case/audience/comparison/tool/blog/trust/legal), main topic, primary + secondary keyword, title, meta description, H1/H2s, inbound/outbound internal links, content quality (1–5), duplicate risk, conversion opportunity, technical problems, GSC clicks/impressions/position if available.
3. **Metadata & rendering.** How are titles/descriptions/canonicals/OG produced? Are they in server-rendered HTML (`curl` or build output), or JS-only? Defaults leaking across pages? Missing/duplicate titles?
4. **Indexation.** Compare sitemap vs routes vs GSC indexing exports (`Critical_issues.csv`): noindex on pages that should rank, 404s still linked internally, redirect chains/errors, canonicals that point elsewhere, duplicate-without-canonical, mixed-case URLs (e.g., `/manychat-vs-groHubz-…`), trailing slash/www/http variants.
5. **Duplicate & cannibalization scan.** Cluster pages by intent (see `config/keyword-map.md`). Compare body text similarity (shingles/diff). Cross-check with GSC: same query surfacing multiple URLs.
6. **Internal links.** Build link graph; find orphans, dead links, redirected links, over-linked pages, weak anchors, missing links to hubs.
7. **Structured data.** Inventory JSON-LD per template; validate syntax and match with visible content. Eligibility notes per `references/structured-data-guidelines.md`.
8. **UI/responsiveness.** Inspect templates/CSS for mobile issues (tables overflow, tap targets, fixed widths, CLS). If a browser/screenshots tool is available, check 375px/768px/1280px; otherwise state "static inspection only".
9. **Trust/E-E-A-T.** About/founders, contact, pricing consistency, policies, proof, Meta claims (`references/meta-platform-guidelines.md`).
10. **GEO/AEO.** robots.txt/AI crawlers, answer-first structure, consistent entity facts, llms.txt presence/accuracy.
11. **Score & prioritize** every finding (SKILL.md §4). Top 10 + "quick wins" + "needs approval" + "not worth doing".
12. **Save report** (new dated file); update `memory/outstanding-tasks.md`, `memory/audit-history.md`, `memory/known-technical-issues.md`.

## Report must include
Executive summary (≤10 lines) · stack profile · what's verified vs not · scored findings table · duplicate clusters with recommended decision · orphan list · indexing issues mapped to pages · recommended 30-day plan (≤7 tasks) · approvals needed.
