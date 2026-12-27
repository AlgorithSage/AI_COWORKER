---
name: rapid-randomizer
description: Enforces brand-coherent, non-repetitive UI design across new projects, pages, and components using a Locked/Variable token split, deterministic seeding, and a rolling design_history ledger. Use whenever starting a new project, page, section, or component under @DESIGN or @FE so outputs stay fresh without breaking the project's theme, palette, or tokens. Do not use for backend work, copy edits, or single-line bug fixes.
---

# Rapid Randomizer — Controlled Diversity Engine

Prevents "AI sameness" (the repeated hero + 3 equal cards + same font + same layout loop) using **deterministic, seed-driven controlled randomness** inside strict brand guardrails.

---

## 1. Locked vs. Variable Split

| Layer | Scope | Rule |
| :--- | :--- | :--- |
| **LOCKED** (Never randomize inside a project) | Same project | Brand palette (`60/30/10`), grey temperature, personality & corner radius family, font trio (`--font-display`/`--font-body`/`--font-mono`), spacing/type scales, WCAG AA contrast, touch targets (`24×24` min / `44×44` touch), `320px` floor, interactive control states. |
| **VARIABLE — Project** | New project | `@ADAPTIVE` style blend (11-style catalog, no clashing pairs), seed hue/temperature, `@TYPO` archetype & font trio (ban clichés, never reuse last display font). |
| **VARIABLE — Page** | New page | Hero composition, macro layout pattern, surface rhythm alternation (e.g., `page` ↔ `soft tint` ↔ `surface`), density (only when justified). |
| **VARIABLE — Section / Component** | Consecutive sections or components | **NEVER repeat the previous section's column structure or card layout.** Vary grid proportions, media aspect ratio/side, and `@MOTION` trigger/timing. |

---

## 2. Compositional Token Pools

- **Hero:** `split-screen`, `centered-minimal`, `asymmetric-offset`, `magazine-grid`, `editorial-lead-plus-strip`
- **Macro Layout:** `single-column`, `split-screen`, `card-grid`, `bento-grid`, `sidebar-content`, `z-pattern`, `f-pattern`
- **Section Structure:** `asymmetric-split (2fr/1fr)`, `editorial-list`, `accordion`, `timeline`, `horizontal-scroller`, `feature-tabs`, `comparison-table`, `bento-cluster`, `3-col-grid`
- **Card / Media Treatment:** `media-top`, `media-left-compact`, `media-right-wide`, `stat-callout`, `icon-inline-row`, `bordered-minimal`, `tinted-surface-no-border`
- **Motion Signature (`@MOTION`):** `crisp-spring`, `soft-settle`, `quick-fade-scale`, `staggered-slide-y`, `clip-reveal`

---

## 3. Hard Anti-Repetition Rules

1. **Consecutive rule:** No two adjacent sections on the same page may use the same `section_structure`. If section N uses `3-col-grid`, section N+1 MUST use a different structural rhythm (e.g., `asymmetric-split`, `editorial-list`, `timeline`, or `accordion`).
2. **Surface rhythm:** Alternate background surfaces cleanly (`--grey-100` / `white` / tinted section) so adjacent sections separate visually without border soup.
3. **Deterministic seed:** Anchor every roll to a reproducible seed (e.g., `project-name/page-name` or a user seed) via `scripts/roll_variant.py` so layouts are **fresh yet reproducible** — never use blind `Math.random()`.
4. **Client choices win:** Anything the client asked for, or `@REFERENCE` took from a site they like, is passed with `--lock field=value`. Never roll over it.
5. **Rolling ledger:** Read `shared_memory/design/design_history.json` (or `Shared_memory_structure.md`'s `design_history[]`) **before** designing, and record every chosen variant **after** approving.

---

## 4. Using the Deterministic Roll Script

```bash
# Roll fresh variants for a new project (updates shared_memory/design/design_history.json)
python rapid-randomizer/scripts/roll_variant.py \
  --seed "student-ai-pricing-v1" \
  --scope project \
  --ledger shared_memory/design/design_history.json

# Roll a non-repeating next section on an existing page
python rapid-randomizer/scripts/roll_variant.py \
  --seed "student-ai-pricing-v1/features" \
  --scope section \
  --ledger shared_memory/design/design_history.json
```

```bash
# Keep a choice the client or a reference site already made
python rapid-randomizer/scripts/roll_variant.py --seed "cafe-site" --scope project --lock "macro_layout=bento-grid"

# Record the display font @TYPO picked (fails if one of the last 2 projects used it)
python rapid-randomizer/scripts/roll_variant.py --seed "cafe-site" --display-font "Fraunces"
```

Each project has its own ledger. Project rolls are also saved to `~/.ai_coworker/project_history.json` on this computer, so a new project can avoid what the last ones used. Pass `--shared-ledger ""` to turn that off.

If Python cannot be run, manually inspect the last entry in `design_history` and pick an unused variant from each pool above, recording the chosen seed and variants in your output.

---

## 5. Integration Across Agents

- **`@ADAPTIVE`** (`agents/02_design_suite.md`): Reads ledger → rolls project `style_blend` + `macro_layout` (avoiding recent picks).
- **`@TYPO`** (`agents/02_design_suite.md`): Reads ledger → rolls `archetype` + `display` font (never repeating last display font).
- **`@SPATIAL`** (`reasoning-about-layout/SKILL.md`): Enforces consecutive-section structural variation in `S1 TREE` / `S4 BOXES` while keeping project spacing scale locked.
- **`@VISUAL`** (`visual-design-system/SKILL.md`): Locks brand tokens/personality while varying surface rhythm (`I4` — max 2 accents).
- **`@MOTION`** (`motion-expert/SKILL.md`): Varies motion signature per page/section while honoring `prefers-reduced-motion`.
