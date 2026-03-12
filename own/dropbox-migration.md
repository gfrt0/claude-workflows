# Dropbox migration

## Prompted by

Before importing pieces from Sant'Anna's workflow, we wanted all existing config properly synced across machines. Having some config in `~/.claude/` and some in Dropbox was fragile — adding new rules, commands, and hooks would make it worse.

## What changed

Moved all Claude Code configuration from `~/.claude/` to `Dropbox (Personal)/Claude/Settings/` with symlinks back:

- `settings.json` — symlinked to `~/.claude/settings.json`
- `commands/` — directory symlinked to `~/.claude/commands/`
- `rules/` — directory symlinked to `~/.claude/rules/`
- Hook scripts (`cc-notify`, `cc-notify-hook`, `notify.ps1`, `session-cost-logger.sh`, `statusline.sh`, `pre-compact.sh`, `post-compact-restore.sh`, `statusline-command.sh`) — individual files symlinked into `~/.claude/`
- `.mcp.json` — symlinked to `~/.mcp.json`

**Not synced:** `settings.local.json` stays machine-local (contains machine-specific overrides).

## Updated

Consolidated the new-machine setup instructions in `CLAUDE.md` into a single script that:

1. Symlinks `settings.json` and `.mcp.json`
2. Symlinks `commands/` and `rules/` directories
3. Symlinks each hook script individually
4. Links project memory directories from `Dropbox (Personal)/Claude/Memories/`

This means a new machine gets the full setup with one copy-paste, and any config changes propagate automatically via Dropbox.
