# Quality Standards & Prioritization

## Score fields (each finding)
`Impact 1–10 · Business relevance 1–10 · Confidence 1–10 · Difficulty 1–10 · Risk L/M/H`
**Priority index = (Impact × Relevance × Confidence) / Difficulty.** Report top 10; list the rest compressed.

Confidence guide: 9–10 verified in code/data; 6–8 strong evidence, partial verification; 3–5 plausible hypothesis; 1–2 guess (don't act).

## Risk guide
- Low: copy, alt text, headings, new links, additive schema.
- Medium: title/H1 changes on pages with traffic, template/component changes, internal-link restructuring, robots/sitemap edits.
- High: URL/slug, redirects, canonical/noindex flips, merging/deleting pages, pricing, auth/billing/env/DB. → **approval required**.

## Page-level acceptance criteria
- [ ] Single clear intent, in keyword map
- [ ] Unique title/meta/H1; matches content
- [ ] Direct answer above the fold
- [ ] Claims verified; no banned patterns
- [ ] Unique examples/FAQ vs sibling pages
- [ ] ≥3 inbound / ≥2 outbound meaningful links
- [ ] Valid JSON-LD matching visible content
- [ ] Images with alt, dimensions; no layout shift
- [ ] Mobile 360–390px: no horizontal scroll, tap targets ≥44px, readable tables
- [ ] CTA relevant, not aggressive
- [ ] Canonical self-referencing, indexable, in sitemap

## Not allowed to count as success
Word count growth, number of pages published, keyword density, "schema added" without eligibility, code merged without GSC follow-up.
