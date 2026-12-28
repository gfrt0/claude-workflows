---
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(ls:*), Bash(du:*), Bash(sha256sum:*), Bash(gh repo view:*), Bash(gh auth status:*), Bash(git status:*), Bash(git log:*)
description: "Give a research idea its own repository and a handoff, so the work moves out of the workbench. Trigger on 'set up a repo for this', 'new research project', 'make this a project', 'write a handoff for this idea', 'let's pursue this one'."
---

# Setup Research Project

From an idea being explored in a shared folder to a project with its own repository, ready for a new session to pick up.

**Input:** `$ARGUMENTS` — a short name, and optionally the report or folder the idea lives in. Default: the idea under discussion.

| Flag | Purpose |
|---|---|
| `--handoff-only` | The repository exists already. Do Steps 1, 4 and 5 |
| `help` | Print this table and stop |

Chain: `/find-setting` or `/research-ideation` → `/idea-validate` → **`/setup-research-project`** → `/start` in the new folder.

**When.** The user has said they want to pursue the idea, and the next step is real work: getting data, writing estimation code, building the model. Before that, a report in the workbench is enough. If `/idea-validate` has not been run on the idea, say so and offer it first; the user may skip it.

## Steps

**1. Gather, then confirm in one message.** Find everything the idea has produced: reports, scripts, figures, downloads, memory notes, and scratch files from this session that are worth keeping. Then show:

- the name: short, lower case, about the subject and not the method. Check that neither `/mnt/d/dropbox (personal)/git/<name>` nor `gfrt0/<name>` on GitHub is taken
- the repository: private, always. If the user wants it public, they change it themselves
- the files to bring, with sizes: **move** (belongs to this idea alone), **copy** (shared with other ideas), or **leave and link** (large or licensed data, anything outside the workbench)

Wait for a yes. That yes covers this list and the repository, nothing more.

**2. Create the folder.** Nothing speculative: a directory appears when it has something in it.

```
CLAUDE.md      at most 10 lines: what to read first, the environment, units and definitions that trip people up, what is still open
README.md      the question in two lines, then a table of paths and contents
.gitignore     data/* except data/README.md; session_logs/; literature/*.pdf; Python, LaTeX and Dropbox litter
code/          scripts brought over, with their paths fixed
docs/idea.md   Step 4
data/README.md each source: link, date fetched, licence or access terms, where the files are if not here
session_logs/  Step 4; local, not in git
```

Copy conventions from the user's most recently started research repository. No LaTeX skeleton until there is a paper to write. A Python environment, once needed, goes in `~/venvs/<name>`.

Link the project memory. `<slug>` is the full folder path with every character other than a letter or digit replaced by `-`:

```bash
mkdir -p "/mnt/d/dropbox (personal)/Claude/Memories/<slug>" ~/.claude/projects/<slug>
ln -s "/mnt/d/dropbox (personal)/Claude/Memories/<slug>" ~/.claude/projects/<slug>/memory
```

If a `memory` folder is already there, look inside before touching it.

**3. Bring the files over.** Copy first, compare checksums, and only then remove the originals marked **move**. Leave `MOVED.md` in the old place with the new path. Copy memory notes about the idea into the new project's memory and shorten the old index line to a pointer. Run each script that finishes in about a minute from its new place; list the rest as not run.

**4. Write the handoff.** The next session has none of this conversation. It gets two files:

*`docs/idea.md`, what lasts:*

1. **Question**, in one sentence a non-economist follows, and who cares.
2. **What we know.** Each fact with its number, its source (script, or link opened) and its limits. Results that went against the idea come first.
3. **Closest papers**, what each leaves open, and whether it was read in full, in part, or not opened.
4. **The design so far**, and the main thing it rests on.
5. **Who decided what.** The user's own choices and words, then Claude's suggestions the user has not taken up. Never merge the two.
6. **Dropped**, with the reason, so that it does not come back.

*`session_logs/<YYYY-MM-DD>_handoff.md`, what comes next.* `/start` reads the newest log, so use its headings:

- `## Follow-ups`: the first test, with the data it needs, **the result that would end the project**, and the steps after it
- `## Open questions`: blockers, who or what clears each, and choices waiting for the user
- `## Context`: three or four sentences, and the files to read in order

Include job sections only if jobs are running. An email or data request that would clear a blocker is listed as a draft to write, never sent.

**Check it cold.** Reread both files as someone who knows nothing else. Every path must exist, every number must match its source, and every abbreviation must be spelled out once.

**5. Commit and push.** Before staging, look at `git status` for data, licensed files, credentials and names of contacts. Then commit, and create the remote:

```bash
gh repo create gfrt0/<name> --private --source "/mnt/d/dropbox (personal)/git/<name>" --remote origin --push
gh repo view gfrt0/<name> --json visibility -q .visibility    # must say PRIVATE
```

**6. Hand over.** Give the path, the repository link, what moved, anything not run, and the two lines to type:

```
cd "/mnt/d/dropbox (personal)/git/<name>" && claude
/start
```

Then stop. The project's work happens in the new session, not this one.

## Rules

- Never overwrite: if a file exists, report it and leave it.
- Unpublished ideas are not named in any public repository, including `claude-workflows`.
- If a step fails halfway, say what exists and what does not. Do not delete a half-made repository without asking.
