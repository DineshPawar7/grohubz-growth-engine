# Workflow: Internal Linking

1. Build the link graph from source (grep anchors, nav/footer components, MDX/CMS content). Save summary to `memory/internal-link-map.md`.
2. Find: orphans (0 inbound), weakly linked commercial pages (<3 inbound), dead/redirected/noindex targets, mixed-case/duplicate targets, over-linked pages (>~1 link per 150 words or >100 total), irrelevant links, repeated exact-match anchors.
3. Apply `config/internal-linking-rules.md`. For each commercial hub list recommended inbound sources (relevant articles/tools/use-case pages) and anchor suggestions (varied, natural).
4. Implement edits within existing content; prefer shared components (Related content, footer sets) for systematic links, body links for contextual ones.
5. Verify links resolve to canonical 200 pages; update the map and log.
6. Re-check indexing of previously "discovered/crawled – not indexed" pages after 2–4 weeks.
