# Default Design Rules & Wrong/Right Pairs

All rules below are **DEFAULT** (break only with a stated reason in the S1–S7 plan). HARD rules live in `../SKILL.md`.

---

## 1. Spacing Scale & Tiers

### Start Roomier, Then Tighten
- **Rule:** Start one step roomier than feels right, then remove space only when cohesion drops.
- **Why:** Removing excess whitespace is faster than diagnosing crowding caused by stacked tight gaps.
- **WRONG:** `card p12 > ( title /4/ body /8/ button )` (cramped, hard to scan).
- **RIGHT:** `card p24 > ( title /8/ body /24/ button )`.

### Spacing Tiers (Normal Density)
| Relationship | Tier (px) |
| :--- | :--- |
| icon and label, label and input | `4` to `8` |
| siblings in a component | `12` to `16` |
| card padding, between groups | `24` to `32` |
| heading block to content | `48` to `64` |
| between page sections | `64` to `128` |

### Dense UI Adjustment
- **Rule:** Dense UI (tables, dashboards) moves every tier down one step. State `Density: dense` at the top of the plan.
- **Why:** Keeps inner-to-outer grouping intact while fitting more scannable data above the fold.
- **WRONG:** Applying `normal` `p(96,80)` section padding to a monitoring dashboard.
- **RIGHT:** `Density: dense` → `main p(24,24) > ( topbar /16/ kpi_row /24/ table )`.

---

## 2. Sizing

### Give Each Element the Width It Needs
- **Rule:** Do not fill the screen just because space exists.
- **Why:** Full-width forms and prose stretch eye travel and break visual grouping.
- **WRONG:** `form w=fill` spanning `1280px`.
- **RIGHT:** `form w<=512`.

### Fixed vs. Fill vs. Max-Width
- **Rule:** Sidebars, icons, and avatars get fixed widths (`w=256`, `w=16`, `w=32`). Main content gets `w=fill`. Cards and forms get `w<=...`. Use percentages only when a ratio must truly scale.
- **Why:** Prevents icons from squashing and stops readable content from stretching past line-length limits.
- **WRONG:** `layout > ( sidebar w=20% |24| main w=80% )` (sidebar becomes 64px on 320px or 384px on 1920px).
- **RIGHT:** `layout > ( sidebar w=256 |24| main w=fill )`.

### Asymmetric Mobile Scaling
- **Rule:** Large elements shrink faster than small ones on mobile (e.g., `48px` heading with `18px` body on desktop → `20–24px` heading with `14px` body on mobile).
- **Why:** Proportional scaling crushes body readability or leaves headings oversized on `320px`.
- **WRONG:** Desktop `48 / 16` scaled uniformly by 0.5x → `24 / 8` (unreadable body).
- **RIGHT:** Desktop `48 / 18` → Mobile `24 / 14`.

### Button Padding Scaling
- **Rule:** Button padding does not scale proportionally to font size. Large buttons get extra padding; small buttons get noticeably tighter.
- **Why:** Keeps visual balance and comfortable touch/click rhythm.
- **WRONG:** Scaling `12px` button padding to `p(4,8)` and `20px` button padding to `p(8,14)`.
- **RIGHT:** `sm (14px): p(8,12)`, `md (16px): p(12,16)`, `lg (18px): p(16,24)`.

---

## 3. Text as a Spatial Object

### Line Length: 45–75 Characters
- **Rule:** Keep paragraphs at `45–75` characters per rendered line even inside a wider container. Measure the rendered line because `ch` is only an estimate.
- **Why:** Long lines lose the eye on return sweeps; short lines force choppy reading.
- **WRONG:** `p w=fill` inside a `1120px` container (~130 chars/line).
- **RIGHT:** `p w<=640` (verify rendered line <= 75 chars in `audit_layout.py`).

### Line-Height Scales Inversely with Font Size
- **Rule:** `~1.5` for body, up to `2` for small or very wide text, `~1.0–1.2` for headlines.
- **Why:** Large display text looks disconnected at `1.5`; small dense text blurs together at `1.2`.
- **WRONG:** `h1 { font-size: 48px; line-height: 1.5; }` (creates huge invisible gaps).
- **RIGHT:** `h1 { font-size: 48px; line-height: 1.1; }`, `body { font-size: 16px; line-height: 1.5; }`.

### Optical Gaps vs. CSS Gaps
- **Rule:** Line-height adds invisible vertical space above and below glyphs. Compare optical gaps in screenshots, not only CSS `gap` numbers.
- **Why:** `gap: 8px` plus `line-height: 1.5` can measure ~`16–20px` optically.
- **WRONG:** Assuming CSS `gap: 8px` looks like `8px` between a `36px` title and `16px` paragraph.
- **RIGHT:** Inspect screenshot and log mismatches in verify loop (`title /8/ body -> measured /20/ (line-height)`).

### Baseline Alignment for Mixed Font Sizes
- **Rule:** Mixed font sizes on one row align by baseline (`=base=`), not center.
- **Why:** Centering different x-heights makes prices, units, and labels look misaligned.
- **WRONG:** `price_row { display: flex; align-items: center; }` (`$49` and `/mo` float).
- **RIGHT:** `price_row > ( amount =base= unit )` (`align-items: baseline`).

### Alignment of Text Blocks
- **Rule:** Left-align body text. Center only short blocks of `2–3` lines.
- **Why:** Ragged left edges slow down scanning for multi-line reading.
- **WRONG:** Centered 8-line feature explanation.
- **RIGHT:** Centered 2-line hero subhead; left-aligned card body and form help text.

---

## 4. Separation Hierarchy

- **Rule:** Try **more space** first, then a **background change**, then a **shadow**, and a **border last**.
- **Why:** Borders everywhere create visual noise and reduce inner box width.
- **WRONG:** Wrapping every list row, card, sidebar, and header in `1px solid #ccc`.
- **RIGHT:** Separate rows with `/16/`, group panels with a surface fill (`^1` or subtle bg), use `1px` borders only when space + surface cannot separate.

---

## 5. Depth & Motion (Web Only — No AR/VR Units)

| Layer | Token | Job |
| :--- | :--- | :--- |
| `^0` | `--layer-page` | page canvas |
| `^1` | `--layer-card` | raised card / content surface |
| `^2` | `--layer-popover` | dropdown or sticky bar |
| `^3` | `--layer-modal` | modal dialog |
| `^4` | `--layer-toast` | toast notification |

- **Rule:** One job per layer, few layers. Closer means more attention and a larger, softer shadow. Pick the layer first, then its shadow token.
- **Why:** Prevents random `z-index: 9999` wars and decorative shadows that confuse hierarchy.
- **WRONG:** `card { box-shadow: 0 20px 50px rgba(0,0,0,.3); z-index: 99; }` on every card.
- **RIGHT:** `page ^0 ; card ^1 ; header ^2 ; modal ^3 ; toast ^4`.
- **Token naming:** Name by role (`--space-section`, `--layer-modal`), not appearance (`--gap-large`, `--shadow-big`).
- **Hover & reduced motion:** On hover, move the whole control and move one element at a time. Under `prefers-reduced-motion: reduce`, replace movement with a fade or outline.

---

## 6. CSS Traps

1. **Flex/grid overflow:** Always add `min-width: 0` on `w=fill` children, or long text/URLs break the container.
   - **WRONG:** `.main { flex: 1; }`
   - **RIGHT:** `.main { flex: 1; min-width: 0; }`
2. **Borders eat inner width:** Subtract `2 * border` in S4 (e.g., `box-sizing: border-box` reduces inner box width by `2px` for a `1px` border).
3. **Nested border-radius:** `inner radius = outer radius - padding`, never below `0`.
   - **WRONG:** Outer `rounded-xl (12px)`, `p24`, inner `rounded-xl (12px)`.
   - **RIGHT:** Outer `16px`, `p8`, inner `8px`.
4. **Absolute positioning:** Use only for overlays and badges, never for page flow.
   - **WRONG:** `position: absolute` to place a CTA next to a heading.
   - **RIGHT:** `heading |<>| cta` with flexbox.
5. **Fixed heights on text containers:** Use `min-height`, never fixed `height`.
   - **WRONG:** `.card-body { height: 64px; overflow: hidden; }` (clips translated or 200%-zoomed text).
   - **RIGHT:** `.card-body { min-height: 64px; }`.
