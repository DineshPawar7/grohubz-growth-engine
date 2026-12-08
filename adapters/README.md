# Agent adapters

The portable core is `SKILL.md` + the folders beside it. Agents differ in how they discover skills; use the matching install route. Always check your agent's current docs — formats change.

## Claude Code (native Agent Skills)
Put the folder at `~/.claude/skills/grohubz-growth-engine/` (all projects) or `<project>/.claude/skills/grohubz-growth-engine/` (this project, shareable via git). Claude Code loads `SKILL.md` frontmatter automatically and invokes it when your request matches the description. Because the skill writes to `memory/`, prefer the **project-level** install (or a git submodule) so memory travels with the repo — or point `memory/` at a folder inside your project.

## Claude.ai / Claude Desktop
Zip the folder (`grohubz-growth-engine.zip`, folder at zip root) and upload under Settings → Capabilities → Skills. Note: there is no filesystem access to your VS Code project in chat, so use Claude Code for execution.

## Cursor
Copy `cursor-rule.mdc` to `<project>/.cursor/rules/grohubz-growth.mdc`, and place the skill folder at `<project>/.grohubz-growth-engine/` (or a git submodule).

## GitHub Copilot (VS Code)
Copy `copilot-instructions.md` content into `<project>/.github/copilot-instructions.md` and keep the skill folder in the repo (e.g., `.grohubz-growth-engine/`).

## Codex / generic agents (AGENTS.md)
Append `AGENTS-snippet.md` to `<project>/AGENTS.md`.

## Windsurf / Cline / others
Use the same snippet as a workspace rule; the agent must be able to read files from the skill folder.

### Recommended repo layout in your Grohubz project
```
grohubz/                 (your app)
├── .claude/skills/grohubz-growth-engine/   ← this repo as a git submodule
├── gsc/                                    ← drop new GSC exports here (dated subfolders)
└── ...
```
Submodule: `git submodule add <your-github-url>/grohubz-growth-engine .claude/skills/grohubz-growth-engine`
Memory updates are then commits inside the submodule — commit them only when you approve.
