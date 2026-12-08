# Grohubz Growth Engine

A reusable AI-agent skill that turns SEO, GEO, AEO, content, technical and conversion work for **grohubz.com** (Instagram DM automation SaaS) into a safe, repeatable, memory-keeping workflow executed directly in your VS Code project.

**What makes it different:** it improves *existing* pages (no mass page creation), classifies GSC traffic by intent (to measure the "free tools vs SaaS" identity problem), validates every change, logs everything, and never commits/pushes without approval.

## Contents
```
SKILL.md          entry point (frontmatter + router + rules)
config/           brand, strategy, keyword map, competitors, content & linking rules, quality/scoring
workflows/        one playbook per mode (13)
references/       Google, structured data, Meta platform, AI crawlers, checklist
templates/        audit, page report, GSC report, content brief, change log
scripts/          gsc_analyze.py, seo_validate.py, log_change.py, check_skill.py (stdlib only)
memory/           persistent state: log, inventory, link map, tasks, questions, reports, GSC snapshots
adapters/         install snippets for Claude Code, Cursor, Copilot, AGENTS.md
```

## Install
1. Create a **private** GitHub repo and push this folder (keep private: `memory/` holds your GSC data).
2. Connect to your agent — see `adapters/README.md`. Claude Code (recommended): add as `.claude/skills/grohubz-growth-engine/` in your project (submodule or copy).
3. Put GSC exports in `gsc/<date>/` inside your project (the 9 CSVs from Search Console → Export).
4. Run `python scripts/check_skill.py` once (needs Python 3.9+).

## Before first use: fill the facts
Open `memory/open-questions.md` and `config/brand-profile.md`. The skill deliberately refuses to claim unverified features, pricing, Meta status, or proof. Answering those questions unlocks stronger copy.

## How to invoke
| Say | Mode |
|---|---|
| "Run Grohubz full SEO audit." | Full audit report, no rewrites |
| "Optimize the ManyChat alternative page." | Page optimization + comparison strategy |
| "Analyze my latest GSC data in gsc/2027-01-05." | GSC analysis |
| "Improve this article: /blog/…" | Content improvement / dedupe |
| "Optimize free tool conversion." | Free-tool funnel |
| "Fix Grohubz technical SEO." | Technical SEO |
| "Improve Grohubz AI visibility." | GEO + AEO |
| "Find today's best SEO opportunity." | ≤3 scored tasks |
| "Run the monthly growth audit." | Monthly cycle with outcome verification |
| "Fix internal links for the DM automation hub." | Internal linking |

Recommended first sequence: (1) Full audit → (2) answer open questions → (3) indexing/technical fixes → (4) canonical decisions for comparison/DM-automation clusters (approve) → (5) page-by-page optimization of commercial hubs → (6) free-tool funnel → (7) monthly audit loop.

## Safety model
Low-risk edits run autonomously; URL/redirect/canonical/noindex/pricing/new-page/dependency/auth/billing/env changes need approval. No commits or pushes. Everything validated (lint, types, tests, build, `seo_validate.py`) and logged.

## Keeping the skill current
Update `config/` when product, pricing or positioning changes; re-verify `references/` (Google, Meta, AI crawlers) quarterly; add entries to `CHANGELOG.md`; run `scripts/check_skill.py`.

## Honest limits
No ranking or AI-citation guarantees. The seeded keyword map and tasks come from GSC alone (≈310 clicks / 23k impressions over 3 months) and are hypotheses until verified against the codebase. Competitor data must be refreshed from official sources before publishing.
