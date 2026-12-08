# SEO Quality Checklist (run per changed page)

**Intent & content**
- [ ] Primary intent defined; no sibling overlap
- [ ] Direct answer in first 60 words
- [ ] Unique examples/FAQ; no synonym-swapped duplication
- [ ] Claims verified; no banned phrases; no fake proof
**Metadata**
- [ ] Title 50–60 chars, unique; meta 120–155 chars, accurate
- [ ] One H1; heading order valid
- [ ] Canonical self-referencing absolute URL; indexable; in sitemap
**Links**
- [ ] ≥3 inbound, ≥2 outbound relevant; anchors varied; none broken/redirected
**Schema**
- [ ] JSON-LD valid and matches visible content
**UX**
- [ ] 360px no horizontal scroll; tables usable; tap targets ≥44px
- [ ] Images: alt, width/height, lazy below fold, LCP image prioritized
- [ ] CTA relevant, non-intrusive; no CLS
**Process**
- [ ] lint · typecheck · tests · build pass (or limitation noted)
- [ ] `seo_validate.py` run on affected routes
- [ ] Log + inventory + link map updated; GSC re-check date set
