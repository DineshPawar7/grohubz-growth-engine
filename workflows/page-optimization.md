# Workflow: Optimize a Specific Page

**Trigger:** "Optimize the <X> page."

1. Startup protocol. Resolve the page: map the name to a route using the repo + `memory/page-inventory.md`. If multiple candidates, show them and ask — don't guess for high-traffic pages.
2. **Snapshot "before":** title, meta, canonical, H1/H2, word count, links in/out, schema, GSC clicks/impressions/position and top queries (if available). Save into the log entry draft.
3. **Purpose & intent:** what searcher need does this URL serve? Check `config/keyword-map.md`. If it overlaps another URL, resolve the overlap decision first (differentiate / consolidate with approval).
4. **Weakness analysis** against `config/quality-standards.md` acceptance criteria. Score issues.
5. **Product truth check:** list each feature claim on the page and confirm in code/app. Remove or flag unverified ones.
6. **Implement (existing architecture, existing components):**
   - Title/meta/H1; answer-first intro
   - Rewrite weak/duplicate sections with unique examples (`content-rewriting.md`)
   - Internal links in/out (`internal-linking.md`), including adding links *to* this page from relevant pages
   - Schema (accurate; only types that fit)
   - Images/alt; CTA placement matched to intent; trust signals (verified only)
   - UI: mobile layout, tables, spacing, accessibility (`ui-optimization.md`)
7. **Validate:** lint/typecheck/tests/build; `scripts/seo_validate.py --path <route>`; JSON-LD parse; links; mobile check; diff review.
8. **Report** using `templates/page-optimization-report.md`; append log; update inventory and link map; schedule GSC re-check date.

## Guardrails
Keep URL stable. Keep the keywords the page legitimately ranks for. Don't add the ManyChat keyword unless this is the comparison page. Don't pad word count.
