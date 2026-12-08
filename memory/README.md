# Project memory

Persistent state for the Grohubz Growth Engine. The agent reads this at start and updates it after work. **Never delete or overwrite history; append or add dated files.**

| File | Purpose |
|---|---|
| `optimization-log.md` | Append-only log of every change (date, page, problem, change, reason, expected outcome, validation, verification) |
| `page-inventory.md` | One row per route; refreshed by audits |
| `internal-link-map.md` | Hubs, inbound/outbound links, orphans, changes |
| `known-technical-issues.md` | Stack profile + open technical problems |
| `outstanding-tasks.md` | Prioritized backlog (scored) |
| `open-questions.md` | Facts only the user can confirm (blocks claims) |
| `audit-history.md` | Index of audit/GSC reports |
| `reports/` | Dated reports (never overwritten) |
| `gsc-history/` | Dated raw GSC export snapshots (for `--prev` comparisons) |

> ⚠️ `gsc-history/` contains your Search Console data. Keep this repository **private**, or add `memory/gsc-history/` to `.gitignore` before pushing to a public repo.
