# Infrastructure commands

Five commands for maintaining the Claude Code configuration itself.

## context-status

Shows session health: context usage estimate, preservation hook status, and cost tracking.

**Adaptation:**
- Changed from Sant'Anna's `context-monitor-cache.json` (Python-based) to our `pre-compact-state.json` (shell-based)
- Added checks for our hooks: `pre-compact.sh`, `post-compact-restore.sh`, `statusline.sh`
- Added monthly cost check (`~/.claude/monthly-cost.json`)
- Removed plan file checks (`quality_reports/plans/`) — we use Claude Code's built-in plan mode
- Removed session log checks — we don't maintain session logs
- Simplified output format (removed emoji, kept plain text)

## learn

Extracts reusable knowledge from the current session into a persistent command file.

**Adaptation:**
- Output to `~/.claude/commands/[name].md` (our flat file format) instead of `.claude/skills/[name]/SKILL.md` (Sant'Anna's subdirectory format)
- Changed YAML frontmatter format to match our commands: `allowed-tools` + `description` (not `name` + `description` + `version` + `author`)
- Changed Phase 2 to search `~/.claude/commands/` instead of `.claude/skills/`
- Removed `version` field and `author: Claude Code Academic Workflow` boilerplate
- Added note about Dropbox sync: "The file is created in `~/.claude/commands/` which is symlinked to Dropbox, so it automatically syncs across machines."

## deep-audit

Launches 4 parallel agents to audit the Claude Code configuration for consistency.

**Adaptation:** Substantially rewritten. Sant'Anna's version audits his specific repo structure (guide/, docs/, README.md, hook Python scripts, CLAUDE.md skills table). Ours audits our structure:

- **Agent 1:** Agents consistency — valid YAML, no Quarto/R references, valid tool/model values
- **Agent 2:** Commands consistency — valid frontmatter, valid cross-references between commands, no Quarto/R references
- **Agent 3:** Rules and hooks — rule paths reference plausible directories, hook scripts have correct shebangs and paths
- **Agent 4:** Cross-configuration — settings.json matches actual hooks, CLAUDE.md setup instructions match actual directories

Removed: guide rendering (no Quarto guide), docs/ sync, README count verification, Python-specific checks (future annotations, exit codes, hash length)

## validate-bib

Cross-references citations in `.tex` files against the bibliography.

**Adaptation:**
- Changed to scan `tex/slides/**/*.tex` and `tex/**/*.tex` (our layout) instead of `Slides/*.tex` and `Quarto/*.qmd`
- Removed all `.qmd` citation scanning (`@key`, `[@key]` format)
- Added note that `.bib` is Zotero-managed — unused entries are expected and should not be flagged
- Added note to use apacite citation commands (`\citet`, `\citep`)
- Removed "check entry quality" for unused entries (Zotero manages the full library)

## session-log

Lightweight session logging — invoke `/session-log` at the end of a session to capture what was done and why.

**Adaptation:** Sant'Anna has an always-on rule (`session-logging.md`) with three proactive triggers (post-plan, incremental, end-of-session) and a heavyweight template (per-file quality scores, verification tables, timestamped work log). We replaced all of that with a simple on-demand command:

- **Command, not rule** — zero context overhead when you don't want logging. Invoke `/session-log` when you do.
- **Minimal template** — just three sections: what was done (bullets), key decisions (with reasoning), open questions. No quality scores, no verification tables.
- **Focus on *why*** — the diff shows what changed; the log captures reasoning that git history doesn't preserve.
- **Logs to `session_logs/`** in the project root (not `quality_reports/session_logs/` like Sant'Anna)
