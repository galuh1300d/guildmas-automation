# 🎅 Guildmas Automation Chain — Stop D ('Twas the Night)

Two chained GitHub Actions automations that work while you sleep:

```
cron (nightly 02:17 UTC) ──▶ 1. Nightly Naughty-or-Nice TODO Check ──▶ 2. Morning Digest
                              scans repo for TODO/FIXME/XXX/HACK          reads the report + git log,
                              writes reports/naughty-nice.md,             writes reports/morning-digest.md,
                              commits it back                             commits it back
                              (workflow_run trigger ──────────────────────┘ hands off automatically)
```

1. **`nightly-todo-check.yml`** — scheduled sweep (`scripts/todo_scan.py`).
   Open markers go on the 😈 naughty list; markers tagged `@done` are on the
   😇 nice list. Commits `reports/naughty-nice.md` and uploads it as an artifact.
2. **`morning-digest.yml`** — chained via `workflow_run` when #1 completes
   successfully. Summarises naughty/nice counts + recent commits into
   `reports/morning-digest.md` ("today's game plan") and commits it.

Both can also be run manually (`workflow_dispatch`). Pure stdlib Python —
no dependencies to install.

## Try it locally

```bash
python3 scripts/todo_scan.py      # -> reports/naughty-nice.md
python3 scripts/morning_digest.py # -> reports/morning-digest.md
```

## Proof it ran

See the latest runs under **Actions** in this repo:
the nightly sweep run, and the Morning Digest run it kicked off
(`workflow_run` events show the triggering run in the GitHub UI).
