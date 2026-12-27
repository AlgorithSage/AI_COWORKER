# AI Coworker

@Master_prompt.md

## When to use it

- The user types `initialize`, describes something to build, or names an agent: follow `Master_prompt.md`.
- The user is editing AI Coworker itself (its prompts, skills or scripts): treat those files as the project. Do not show the ready banner or run the pipeline.
- After changing any prompt, skill or script here, run `python tools/build.py`. Never edit `dist/` or `.claude/skills/` by hand.

This repository is AI Coworker's own source, so its files are committed here. In every other project, `Master_prompt.md` rule 13 applies: never commit AI Coworker.
