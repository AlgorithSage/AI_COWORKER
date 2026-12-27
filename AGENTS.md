# AI Coworker

Read `Master_prompt.md` and follow it when the user types `initialize`, describes something to build, or names an agent such as `@PM` or `@DESIGN`. Open each agent's file in `agents/`, and the `SKILL.md` it names, before acting as that agent.

If the user is editing AI Coworker itself, treat these files as the project and do not run the pipeline. Afterwards run `python tools/build.py`, which rebuilds `dist/` and `.claude/skills/`.

This repository is AI Coworker's own source, so its files are committed here. In every other project, `Master_prompt.md` rule 13 applies: never commit AI Coworker.
