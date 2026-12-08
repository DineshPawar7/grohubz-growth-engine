# Workflow: UI/UX & Responsiveness

1. Identify the design system (Tailwind/CSS modules/component library, tokens). Reuse it; don't redesign.
2. Review templates: marketing pages, blog/article layout, comparison tables, tool pages, pricing, nav/footer.
3. Check at 360, 390, 768, 1024, 1440 px (use a headless browser/screenshots if available; otherwise static CSS review + say so).
4. Fix common issues: horizontal overflow; tables → scroll container with `overflow-x:auto` and visible affordance (or stacked cards on mobile); tap targets ≥44px; line length 60–80ch; body ≥16px; heading scale; spacing rhythm; sticky CTA that doesn't cover content; image aspect ratios; CLS.
5. Long-form articles: table of contents on long posts, clear heading hierarchy, callouts, consistent CTA blocks (reusable component), author/date/updated metadata.
6. Accessibility: contrast ≥4.5:1, focus states, alt text, labels, landmark roles, reduced-motion.
7. Performance: no heavy animations/libraries for visual effects; optimize images.
8. Reusable components to consider (only if repeated): `Breadcrumbs`, `ArticleLayout`, `ComparisonTable`, `RelatedContent`, `ContextualCTA`, `ToolNextStep`, `SeoHead/metadata util`, `JsonLd`.
9. Validate: build, lint, visual check, a11y lint if configured. Log.
