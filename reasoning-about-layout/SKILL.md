---
name: reasoning-about-layout
description: Plans web page space with compact Chain of Symbol (CoS) diagrams before writing CSS, then audits the rendered page with Playwright. Use when designing, building, or fixing spacing, padding, looks cramped, looks off, align, layout, responsive, landing page, dashboard, or forms in HTML + Tailwind, React, or plain HTML and CSS. Do not use for backend work, copy edits, or color-only changes.
---

# Reasoning About Layout (`@SPATIAL`)

Plan space in compact symbols **before** writing any CSS. Translate symbols 1:1 to CSS. Then render and measure the result.

## Chain of Symbol (CoS) Legend

| Symbol | Meaning | CSS |
| :--- | :--- | :--- |
| `A /16/ B` | A above B, 16px gap | column + `gap: 16px` |
| `A \|16\| B` | A left of B, 16px gap | row + `gap: 16px` |
| `A \|<>\| B` | pushed to opposite ends | `justify-content: space-between` |
| `P > ( ... )` | P contains | a real wrapper element |
| `p24` or `p(12,16)` | padding, all sides or block,inline | `padding` |
| `w=256` | fixed width | `flex: 0 0 256px` |
| `w=fill` | takes remaining space | `flex: 1; min-width: 0` |
| `w<=640` | shrinks only when it must | `width: 100%; max-width: 640px` |
| `A =L= B` | same left edge (also `R`, `T`, `B`, `CX`, `CY`) | shared container or grid line |
| `A =base= B` | same text baseline | `align-items: baseline` |
| `A ^2` | sits on elevation layer 2 | shadow and z-index tokens |
| `3x( ... )` | repeated 3 times | grid |
| `@<928 : ...` | layout when container is narrower than 928 | container or media query |

**Rule:** Never write prose in the plan (ban sentences like "the title sits above the text with some space"). Every symbol states relation and distance together.

## Mandatory Chain Order (S1–S7)

Run in order **before** any CSS. State density first (`normal` or `dense`).

1. **S1 TREE** — what contains what, what is a group.
2. **S2 GAPS** — put a distance in every relation, from the spacing scale only.
3. **S3 LADDER** — list gaps from inner to outer; prove they grow.
4. **S4 BOXES** — compute widths: `parent inner = children + gaps` (subtract borders too).
5. **S5 ALIGN** — name shared edges (`=L=`, `=R=`, `=T=`, `=B=`, `=CX=`, `=CY=`) and baselines (`=base=`).
6. **S6 REFLOW** — recompute S4 at `320` and `768`; derive breakpoints from content.
7. **S7 DEPTH** — assign layers (`^0`–`^4`), one job per layer.

**Translation rule:** Translate S1–S7 to CSS one to one. If CSS needs a value not in the plan, fix the plan first.

## Scale to Task

- **One-property fix** (e.g., adjusting one padding value): run **S2 and S3 only**.
- **Component repair** (e.g., cramped card): run **S1–S5**.
- **New page or responsive section**: run **S1–S7**.

## HARD Rules (Always Check)

1. **Scale only:** Spacing/sizing values must come from `4, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 640, 768` px. Hairline borders and computed column widths are exempt.
2. **Font scale only:** Font sizes must come from `12, 14, 16, 18, 20, 24, 30, 36, 48, 60, 72` px (use `px` or `rem`, never nested `em`).
3. **Group ladder:** Space around a group must be larger than space inside it. Equal is allowed only when a visible border or background already separates the groups.
4. **Single spacing owner:** The parent owns space between children via `gap` or one-directional margin. Never stack margins from both sides.
5. **Pointer targets:** At least `24x24` CSS px, or spaced as WCAG 2.2 SC 2.5.8 allows. Aim for `44x44` on touch and primary actions.
6. **No horizontal scroll at 320px:** Except 2D content such as data tables and maps.
7. **No clipped text:** Must remain unclipped at increased text spacing and 200% zoom.
8. **DOM matches visual order:** Never reorder content visually with CSS in a way that breaks reading/focus order.

## Worked Example: Features Section (Viewport 1280)

Density: `normal`

```text
S1 TREE
section > ( head > ( h2 / lead ) / grid > 3x( card ) )
card > ( icon / text > ( title / body ) / link )

S2 GAPS
section p(96,80) > ( head /48/ grid )
head w<=640 > ( h2 /16/ lead )
grid > 3x( card ) |32|
card p24 > ( icon /16/ text > ( title /8/ body ) /24/ link )

S3 LADDER
title-body 8 < icon-text 16 < text-link 24 <= card pad 24 < card-card 32 < head-grid 48 < section pad 96 OK

S4 BOXES
inner = 1280 - 2*80 = 1120
card = (1120 - 2*32) / 3 = 352
text = 352 - 2*24 = 304 OK

S5 ALIGN
h2 =L= lead =L= first card ; icon =L= title =L= link
links share one bottom edge across cards (link: margin-top: auto)

S6 REFLOW
smallest usable card = 240 text + 48 pad = 288
3 columns need 3*288 + 2*32 = 928 inner
@<928 : 1 column. 2 columns rejected, card 3 would be alone.
768: p(64,32), inner 704, 1 column, gap /24/
320: p(64,16), inner 288, card 288, text 240 OK

S7 DEPTH
page ^0 ; card ^1 ; nothing else raised
```

### Wrong vs. Right Card (Equal Gaps Failure)

**WRONG** (every gap at `16`, nothing feels grouped):
```text
card p16 > ( icon /16/ text > ( title /16/ body ) /16/ link )
S3: title-body 16 = icon-text 16 = text-link 16 = card pad 16 FAIL
```

**RIGHT** (gaps grow from inner to outer):
```text
card p24 > ( icon /16/ text > ( title /8/ body ) /24/ link )
S3: title-body 8 < icon-text 16 < text-link 24 <= card pad 24 OK
```

*(Note: `text-link 24 <= card pad 24` passes only when `card` carries a visible border or background separating it from `section`.)*

## Verify Loop (After Writing CSS)

1. Run `python scripts/audit_layout.py <url-or-html-path> --shots <folder>`. It checks `320`, `768`, `1280` and `1536` and saves a screenshot of each.
2. Open every screenshot and look at it. The script cannot judge balance, emphasis or whether the page looks finished.
3. Compare measured gaps against the S2 plan and list each mismatch in symbols, e.g.:
   `title /8/ body -> measured /20/ (line-height)`
4. Fix the cause in the plan first, then update CSS. Rerun until **0 HARD failures** (max **3 rounds**), then report anything remaining.
5. Stress-test with: long text, missing images, `1` item, and `12` items.

**No-browser fallback:** If no browser/Playwright runtime is available, redo S4 by hand at `320`, `768`, `1280`, and `1536` and state explicitly that nothing was rendered.

## References (Open Only When Needed)

- [references/patterns.md](references/patterns.md) — Open when planning a `nav`, `hero`, `card grid`, `form`, `sidebar app`, `dashboard`, `pricing`, or `modal` (includes `1280` and `320` CoS plans).
- [references/rules.md](references/rules.md) — Open when checking `DEFAULT` rules (spacing tiers, sizing, text-as-spatial-object, separation, depth layers, CSS traps) with wrong/right pairs.
- [scripts/audit_layout.py](scripts/audit_layout.py) — Run in Verify Loop step 1 to audit rendered DOM geometry.
- [evals/evals.json](evals/evals.json) — Open when benchmarking `no skill` vs `prose plan` vs `CoS skill`.
