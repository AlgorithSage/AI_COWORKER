---
name: visual-design-system
description: Applies systematic UI design decisions (personality, design tokens, P1-P3 visual hierarchy, actions, color/contrast, typography styling, elevation, images/icons, states, finishing, and an 8-point visual audit) directly under @FE after @SPATIAL finishes the CoS layout plan. Use when building or refining UI components, styling tokens, visual hierarchy, color palettes, contrast, buttons, empty states, or polishing pages. Do not use for backend work or pure copy edits.
---

# Visual Design System (`@VISUAL`)

Make design decisions from **systems and hierarchy**, not decoration. Obey every `MUST` rule. Break a `DEFAULT` rule only with a **one-line reason**.

> **Division of labor under `@FE`:**
> - **`@SPATIAL`** (`reasoning-about-layout/SKILL.md`) runs **FIRST** and owns spatial geometry, `S1–S7` CoS plans, spacing/box math, `320px` reflow floor, and Playwright geometry auditing.
> - **`@VISUAL`** (this skill) runs **RIGHT AFTER `@SPATIAL`** and owns **personality, P1–P3 hierarchy, tokens, actions, color/contrast, typography styling, elevation tokens, images/icons, states, finishing, and the 8-point visual audit**.

Base CSS tokens live in [assets/tokens.css](assets/tokens.css). Use type tokens via `font: var(--w-strong) var(--t-24) var(--font);`.

---

## 1. Personality (Pick One Row Across the Whole Site)

Never mix square and rounded corners. If unsure, match the sites users already trust without copying a direct competitor.

| Feel | Font | Radius (px) | Color | Copy |
| :--- | :--- | :--- | :--- | :--- |
| serious, formal | neutral sans or serif | `0` to `2` | blue, deep neutral | precise, impersonal |
| neutral, product | neutral sans | `4` to `8` | one confident primary | plain, direct |
| elegant, classic | serif headings, sans body | `0` to `4` | gold, warm greys | calm, polished |
| playful, friendly | rounded sans | `12` to `24` | pink or another bright hue | casual, warm |

## 2. Token Roles

| Role | Token |
| :--- | :--- |
| text P1 | `--grey-900` |
| text P2 | `--grey-600` |
| text P3 | `--grey-500` (on white or `--grey-100` only) |
| page | `--grey-100` or `white` |
| card | `white` |
| input and control edges | `--grey-500` (lighter greys fall below the 3:1 that F7 requires; use them for dividers only) |
| solid button | `white` on `--pri-500`, hover `--pri-600` |
| soft panel | `--pri-800` text on `--pri-100` |
| alert | `deep` text on `tint` |
| warning | **never** white text on `--warn-base` |

*(Never invent testimonials, customer logos, or statistics. Use clearly marked placeholders.)*

---

## 3. Rules (A–I)

### A. Scope & Order of Work
- **A1 `MUST`**: Start from one real feature and its actual fields, content, and actions. Design nav and page shell last, once you know what they must hold.
- **A2 `MUST`**: Work in order: content → hierarchy → spacing (`@SPATIAL`) → type → color → depth → finishing. The page must read clearly in greyscale.
- **A3 `MUST`**: Design the smallest useful version. Show no button, tab, or section whose function does not exist yet.
- **A4 `DEFAULT`**: Plan one screen, build it, then fix what real content breaks. Do not design every edge case in theory first.
- **A5 `DEFAULT`**: Choose by elimination: guess a token, compare with the one below and above, keep the best.

### B. Visual Hierarchy
- **B1 `MUST`**: Rank every element `P1`, `P2`, or `P3` before styling. One `P1` per view.
- **B2 `MUST`**: Do not carry hierarchy with font size alone. Use weight and color first so `P1` is not oversized and `P3` is not tiny.
- **B3 `MUST`**: Three text colors (`P1` dark, `P2` grey, `P3` lighter grey). Two weights (`400`/`500` normal, `600`/`700` strong). Never below `400` in UI text.
- **B4 `MUST`**: If `P1` does not stand out, quiet its competitors before making `P1` louder. Soften inactive nav items; remove sidebar background.
- **B5 `MUST`**: No grey text and no faded white text on a colored background. Pick a color with the background's hue and adjust saturation/lightness.
- **B6 `DEFAULT`**: Drop data labels when format/context explains the value, or merge them (`12 left in stock`, `3 bedrooms`). Form inputs always keep a visible label.
- **B7 `DEFAULT`**: Make a needed data label quieter than its value. Reverse on spec sheets where users scan for labels.
- **B8 `MUST`**: Choose heading tags for meaning and style for hierarchy. Section titles in apps are often small.
- **B9 `DEFAULT`**: Balance weight with contrast: soften solid icons beside text. If a thin border is too faint, make it `2px` before darkening.

### C. Actions
- **C1 `MUST`**: One primary action per view (solid, high contrast). Secondary: outline or soft fill. Tertiary: link style.
- **C2 `MUST`**: Style a button by its **rank**, not its meaning. A delete action that is not the main task stays secondary/tertiary; make it big and red only in the confirmation step.
- **C3 `DEFAULT`**: Mark links in link-heavy UI with weight or darker color. Minor links show style on hover **and** keyboard focus. Links inside paragraphs always look like links.

### D. Space & Layout *(coordinate with `@SPATIAL` CoS plan)*
- **D1 `MUST`**: Every gap and padding comes from space tokens (`--s-1`..`--s-10`). Neighboring steps differ by >= ~25%.
- **D2 `MUST`**: More space around a group than inside it (check label→input, heading→text, item→item, and horizontal rows).
- **D3 `DEFAULT`**: Begin with too much space and remove it. Go dense only on purpose (e.g., dashboard) and state it.
- **D4 `MUST`**: Give each element the width it needs. If `600px` is enough, use `600px` even under a full-width nav.
- **D5 `DEFAULT`**: If a narrow block looks lost on a wide page, move supporting text into a second column instead of stretching.
- **D6 `MUST`**: Fixed widths for sidebars; `max-width` for cards and forms. Only fluid content flexes. A grid must not make a card wider on tablet than on desktop.
- **D7 `MUST`**: Design mobile-first (~`400px` starting canvas, verified down to `@SPATIAL`'s `320px` floor), then adapt upward.
- **D8 `DEFAULT`**: Sizes do not scale uniformly. Big text shrinks faster on mobile; large buttons get proportionally more padding.

### E. Typography
- **E1 `MUST`**: Use only type tokens (`--t-12`..`--t-72`). Use `rem` or `px`, never `em`, for font sizes.
- **E2 `DEFAULT`**: Default to neutral sans or system stack. For other fonts, choose popular families with >= 5 weights. No condensed or low x-height UI fonts.
- **E3 `MUST`**: Paragraphs at `45–75` chars/line (~`20–35em`) even beside wider images.
- **E4 `MUST`**: Line-height falls as size rises and rises as lines lengthen (`~1.5` body, up to `2` for wide text, `~1` large headlines).
- **E5 `MUST`**: Align mixed sizes on one line by `baseline`, not `center`.
- **E6 `MUST`**: Left-align text by default. Center only short blocks (`2–3` lines).
- **E7 `MUST`**: Right-align numbers in tables with `font-variant-numeric: tabular-nums`. Turn on hyphenation if justifying text.
- **E8 `DEFAULT`**: Leave `letter-spacing` alone except large headlines (`-0.02em`) and all-caps labels (`0.05em`).

### F. Color
- **F1 `MUST`**: Define shades in advance: 8–10 greys, 5–10 shades of 1 primary (max 2), and state colors. Never call `lighten()`/`darken()` on the fly.
- **F2 `DEFAULT`**: `500` = button bg, `900` = text, `100` = tinted bg. Fill `700` and `300`, then the rest; finish by eye.
- **F3 `MUST`**: No pure black (`#000`) for text or surfaces; start from very dark grey.
- **F4 `DEFAULT`**: Tint greys (cool blue or warm yellow/orange) consistently across the site.
- **F5 `DEFAULT`**: Raise saturation as lightness moves away from `50%`.
- **F6 `DEFAULT`**: Hue-shift max `20–30°`: toward `60/180/300` to lighten, toward `0/120/240` to darken.
- **F7 `MUST`**: Contrast: `4.5:1` normal text, `3:1` large text (`>=24px` or bold `>=19px`), control edges, and meaningful icons.
- **F8 `DEFAULT`**: If white text needs a distractingly dark bg, flip to dark colored text on a light tint. On dark panels, shift colored text hue toward cyan, magenta, or yellow.
- **F9 `MUST`**: Color never carries meaning alone — add an icon, sign, label, or lightness difference (including in charts).

### G. Depth
- **G1 `MUST`**: Light comes from above. Raised: lighter top edge + shadow below. Inset (inputs, wells): dark inner top shadow + lighter bottom edge.
- **G2 `MUST`**: Use elevation tokens by height: `--e-1` buttons/cards, `--e-2` hover/sticky bars, `--e-3` dropdowns, `--e-4` drag/popovers, `--e-5` modals. *(Maps to `@SPATIAL` layer stack; keep z-index strictly aligned with elevation.)*
- **G3 `DEFAULT`**: Responsive elevation: up when dragging, down/none when pressed.
- **G4 `DEFAULT`**: Flat style shows depth with color (lighter = closer, darker = recessed) or short solid shadow without blur.
- **G5 `DEFAULT`**: Overlap creates layers (card crossing two bgs or taller than parent). Give overlapping images a background-colored border.

### H. Images & Icons
- **H1 `MUST`**: Use real, good photos or none. Mark missing images clearly — never hide behind a grey box.
- **H2 `MUST`**: Text over photos needs even contrast (overlay, lower contrast, single-color tint, or large soft text glow with no offset).
- **H3 `MUST`**: Never enlarge `16–24px` icons to `3x–4x`; keep near drawn size inside a tinted shape. Redraw logos simply for favicons.
- **H4 `MUST`**: Never shrink full app screenshots until text is unreadable. Capture smaller viewport, crop, or draw simplified UI.
- **H5 `MUST`**: User images use fixed-ratio containers with `object-fit: cover`. Stop pale images bleeding into the page with a faint inner shadow or semi-transparent inner border.

### I. Finishing & States
- **I1 `MUST`**: Separate with space first → background change → shadow → border last. Remove borders where a background change already separates.
- **I2 `MUST`**: Design empty states as real screens (visual, one-line help, one clear action). Hide non-functional tabs/filters.
- **I3 `DEFAULT`**: Upgrade what exists before adding chrome: icon bullets, styled quote marks, custom underlines, brand-colored checkboxes.
- **I4 `DEFAULT`**: If still plain, pick **at most two**: new bg color for one section, gradient (`<=30°` hue spread), low-contrast pattern, one simple shape, one accent border.
- **I5 `DEFAULT`**: Question defaults (sectioned/columned dropdowns, merged table columns, selectable cards for key radios).

---

## 4. 7-Step Process

1. **Brief** — Feature, main job, personality, density (one line each).
2. **Rank** — List all content/actions as `P1`, `P2`, `P3`; name the single primary action.
3. **Layout in symbols** — Defer to `@SPATIAL` (`S1–S7` CoS plan; check `400px` mobile-first design and `320px` floor + `1280px`).
4. **Tokens** — Adapt [assets/tokens.css](assets/tokens.css) to the chosen personality and recheck contrast.
5. **Build** — Full working code. Greyscale structure first, then color, depth, finishing.
6. **States** — Cover `hover`, `focus`, `pressed`, `disabled`, `loading`, `error`, `empty`, very long text, `1` item, many items. (Note any that cannot happen.)
7. **Audit** — Render at `320`, `400`, `768`, `1280` (if available). Run `@SPATIAL`'s `audit_layout.py` **plus** the 8-point visual audit below. Fix failures, then report (or explicitly state if rendering was unavailable).

---

## 5. Diagnosis Table

| Symptom | Likely Cause | Check Rules |
| :--- | :--- | :--- |
| Looks noisy | Too many `P1` elements | B4, C1, I1 |
| Looks flat or boring | No contrast between ranks | B1, B2, then I4 |
| Looks cramped | Space added in tiny increments | D3 |
| Looks scattered | Inner gap equals outer gap | D2 |
| Looks stretched on desktop | Content fills width just because it can | D4, D5, E3 |
| Looks cheap | Random values, border soup, washed-out colors | D1, E1, F1, F5, I1 |
| Text hard to read | Long lines, wrong line-height, weak contrast | E3, E4, F7 |
| Main button gets lost | Competing buttons or colors | B4, C1, C2 |
| Colored panel looks dull | Grey or faded text on color | B5, F8 |

---

## 6. 8-Point Visual Audit

Output as a table: `check | pass or fixed | rule ID`.

1. **Squint test:** Blur screenshot — is `P1` still seen first?
2. **Greyscale test:** Remove color — are hierarchy and states still clear?
3. **Group test:** Is every outer gap larger than the gap inside the group?
4. **Token test:** Are all sizes, gaps, colors, shadows, and radii from tokens?
5. **Action test:** Exactly one solid primary button per view?
6. **Contrast test:** Calculate each text/bg pair (never guess).
7. **Border test:** Remove each border in turn; restore only ones you miss.
8. **Reality test:** Do long names, missing images, and empty data still look designed?
