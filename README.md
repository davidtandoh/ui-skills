# ui-skills

Umbrella repository consolidating pinned, MIT-licensed third-party UI & design-engineering agent skills under one roof instead of maintaining separate per-author forks.

## Included Collections

| Pack | Upstream | Pinned Commit | License | Skills |
| --- | --- | --- | --- | --- |
| **`ibelick`** | `https://github.com/ibelick/skills` | `aa3806d9` | MIT | `extract-taste`, `baseline-ui`, `improve-ui`, `fixing-motion-performance`, `fixing-accessibility`, `create-design-md`, `component-canvas`, `create-canvas`, `device-frames`, `filming-software`, `photographing-software`, `session-reels`, `fixing-metadata`, `ui-skills-root` |
| **`benjitaylor/stageshow`** | `https://github.com/benjitaylor/skills` | `299140fa` | MIT | `stageshow` (`SKILL.md`, `references/`, `examples/`, `kit/`, `scripts/`, `teaching/`, `assets/`, `LICENSE`, `NOTICE.md`) |

Exact upstream provenance lives in [`UPSTREAM.json`](UPSTREAM.json). Upstream `LICENSE` and `NOTICE.md` files are preserved verbatim inside each subdirectory.

## Install Locally Across Harnesses

Preview first:

```bash
python3 scripts/install.py --dry-run
```

Install into `~/.agents/skills`, `~/.claude/skills`, `~/.codex/skills`, and `~/.gemini/config/skills` (existing directories only unless `--create-dirs` is passed):

```bash
python3 scripts/install.py --apply
```

Install only a subset:

```bash
python3 scripts/install.py --apply --only extract-taste baseline-ui improve-ui fixing-motion-performance stageshow
```
