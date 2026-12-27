#!/usr/bin/env python3
"""
Layout audit script for the `reasoning-about-layout` skill.

Usage:
    python scripts/audit_layout.py <url-or-html-file> [--widths 320,768,1280,1536] [--shots DIR]

Outputs JSON array of findings to stdout:
    [{ "selector": str, "width": int, "rule": str, "severity": "HARD"|"WARNING",
       "measured": any, "expected": any }]

Exit code: 0 no HARD findings, 1 HARD findings, 2 setup or input error.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys
from typing import Any

# Allowed spacing/sizing scale (px) from SKILL.md.
SPACING_SCALE = {0, 4, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 640, 768}

# Absorbs sub-pixel rounding only. At 1px, off-scale values such as 13px would pass as 12px.
SCALE_TOLERANCE_PX = 0.5

# Near-miss left-edge alignment tolerance: 1px to 3px looks accidentally crooked.
NEAR_MISS_MIN_PX = 1.0
NEAR_MISS_MAX_PX = 3.0

# WCAG 2.2 SC 2.5.8 minimum target size (24x24 CSS px).
MIN_TARGET_PX = 24.0

# Maximum comfortable rendered characters per line for body paragraphs.
MAX_CHARS_PER_LINE = 75

# Default viewports to audit (matches verify loop in SKILL.md).
DEFAULT_WIDTHS = [320, 768, 1280, 1536]

AUDIT_JS = r"""
({ scale, scaleTol, nearMin, nearMax, minTarget, maxChars }) => {
  const findings = [];
  const SPACE_PROPS = ["rowGap", "columnGap", "paddingTop", "paddingRight", "paddingBottom", "paddingLeft",
    "marginTop", "marginRight", "marginBottom", "marginLeft"];
  const vw = window.innerWidth;

  function sel(el) {
    if (!el || el.nodeType !== 1) return "unknown";
    if (el.id) return `#${el.id}`;
    const tag = el.tagName.toLowerCase();
    const cls = typeof el.className === "string"
      ? el.className.trim().split(/\s+/).filter(Boolean).slice(0, 2).join(".")
      : "";
    return cls ? `${tag}.${cls}` : tag;
  }

  function isVisible(el) {
    const style = getComputedStyle(el);
    if (style.display === "none" || style.visibility === "hidden" || parseFloat(style.opacity) === 0) {
      return false;
    }
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0;
  }

  function onScale(val) {
    if (!Number.isFinite(val)) return true;
    if (val <= 2 && val > 0) return true; // Hairline borders / sub-pixel rounding
    for (const s of scale) {
      if (Math.abs(val - s) <= scaleTol) return true;
    }
    return false;
  }

  function add(el, rule, severity, measured, expected) {
    findings.push({ selector: sel(el), width: vw, rule, severity, measured, expected });
  }

  // 1. Horizontal overflow (HARD at 320px; WARNING otherwise unless scrollable 2D data)
  if (document.documentElement.scrollWidth > vw + 1) {
    add(
      document.documentElement,
      "horizontal-overflow",
      vw <= 320 ? "HARD" : "WARNING",
      document.documentElement.scrollWidth,
      `<= ${vw}`
    );
  }

  // Shapes inside an SVG are drawing, not layout, so only the <svg> itself is checked.
  const isLayout = (el) => isVisible(el) && !el.parentElement?.closest("svg");
  const allEls = Array.from(document.querySelectorAll("body *")).filter(isLayout);

  // A clean document gives the browser's own default spacing for each tag, so defaults are not reported.
  const frame = document.createElement("iframe");
  frame.style.cssText = "position:absolute;width:800px;height:600px;visibility:hidden";
  document.documentElement.appendChild(frame);
  frame.contentDocument.write("<!doctype html><body></body>");
  const defaults = new Map();
  function defaultStyle(el) {
    const key = `${el.tagName}:${el.type || ""}`;
    if (!defaults.has(key)) {
      const blank = frame.contentDocument.createElement(el.tagName);
      if (el.tagName === "INPUT") blank.type = el.type;
      frame.contentDocument.body.appendChild(blank);
      const st = frame.contentWindow.getComputedStyle(blank);
      const copy = { fontSize: parseFloat(st.fontSize) };
      for (const p of SPACE_PROPS) copy[p] = parseFloat(st[p]) || 0;
      defaults.set(key, copy);
      blank.remove();
    }
    return defaults.get(key);
  }
  function isDefault(el, st, p, val) {
    const d = defaultStyle(el);
    // Heading and paragraph margins are set in em, so compare them relative to font size as well.
    const scaled = d[p] * parseFloat(st.fontSize) / d.fontSize;
    return d[p] > 0 && (Math.abs(val - d[p]) < 0.5 || Math.abs(val - scaled) < 0.5);
  }
  function isAuto(el, p) {
    const name = p.replace(/[A-Z]/g, c => "-" + c.toLowerCase());
    return p.startsWith("margin") && el.computedStyleMap?.().get(name)?.value === "auto";
  }

  // 1b. Clipped text check
  for (const el of allEls) {
    if (el.clientWidth <= 1 || el.clientHeight <= 1) continue; // Screen-reader-only text is hidden on purpose.
    const st = getComputedStyle(el);
    const clipsX = st.overflowX === "hidden" || st.overflowX === "clip";
    const clipsY = st.overflowY === "hidden" || st.overflowY === "clip";
    if ((clipsX && el.scrollWidth > el.clientWidth + 2) || (clipsY && el.scrollHeight > el.clientHeight + 2)) {
      if (el.innerText && el.innerText.trim().length > 0) {
        add(el, "clipped-text", "HARD",
          { scrollW: el.scrollWidth, clientW: el.clientWidth, scrollH: el.scrollHeight, clientH: el.clientHeight },
          "scroll <= client"
        );
      }
    }
  }

  // 2. Off-scale gap, padding, and margin (auto margins and browser defaults are skipped)
  for (const el of allEls) {
    const st = getComputedStyle(el);
    for (const p of SPACE_PROPS) {
      const raw = st[p];
      if (!raw || raw === "normal" || raw === "auto") continue;
      const val = parseFloat(raw);
      if (val > 0 && !onScale(val) && !isAuto(el, p) && !isDefault(el, st, p, val)) {
        add(el, `off-scale-${p}`, "HARD", val, "value in SPACING_SCALE");
      }
    }
  }

  // 3. Overlapping siblings without a declared layer (z-index)
  // Inline text that wraps has overlapping boxes without overlapping on screen, so inline elements are skipped.
  frame.remove();
  const parents = new Set(allEls.map(e => e.parentElement).filter(Boolean));
  const isBlockish = (el) => isLayout(el) && getComputedStyle(el).display !== "inline";
  for (const parent of parents) {
    const kids = Array.from(parent.children).filter(isBlockish);
    for (let i = 0; i < kids.length; i++) {
      const a = kids[i].getBoundingClientRect();
      const za = getComputedStyle(kids[i]).zIndex;
      for (let j = i + 1; j < kids.length; j++) {
        const b = kids[j].getBoundingClientRect();
        const zb = getComputedStyle(kids[j]).zIndex;
        const overlapX = Math.min(a.right, b.right) - Math.max(a.left, b.left);
        const overlapY = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
        if (overlapX > 2 && overlapY > 2 && (za === "auto" && zb === "auto")) {
          add(kids[j], "sibling-overlap-no-layer", "HARD",
            { overlapX: Math.round(overlapX), overlapY: Math.round(overlapY), with: sel(kids[i]) },
            "no overlap or explicit z-index layer"
          );
        }
      }
    }
  }

  // 4. Near-miss left-edge alignment (1px to 3px difference among siblings)
  for (const parent of parents) {
    const kids = Array.from(parent.children).filter(isBlockish);
    const lefts = kids.map(k => ({ el: k, left: k.getBoundingClientRect().left }));
    for (let i = 0; i < lefts.length; i++) {
      for (let j = i + 1; j < lefts.length; j++) {
        const diff = Math.abs(lefts[i].left - lefts[j].left);
        if (diff >= nearMin && diff <= nearMax) {
          add(lefts[j].el, "near-miss-alignment", "WARNING",
            { diffPx: Number(diff.toFixed(2)), with: sel(lefts[i].el) },
            "0px (shared edge) or >= 4px intentional offset"
          );
        }
      }
    }
  }

  // 5. Pointer targets under 24x24 that also fail WCAG 2.2 SC 2.5.8 spacing exception
  const interactive = Array.from(
    document.querySelectorAll("a[href], button, input, select, textarea, [role='button'], [tabindex]:not([tabindex='-1'])")
  ).filter(el => isVisible(el) && el.clientWidth !== 1);
  const undersized = (r) => r.width < minTarget || r.height < minTarget;
  // WCAG 2.5.8 exempts links that sit inside a sentence.
  const inSentence = (el) => el.tagName === "A" && getComputedStyle(el).display === "inline" &&
    (el.parentElement.innerText || "").trim().length > (el.innerText || "").trim().length + 10;

  for (let i = 0; i < interactive.length; i++) {
    const el = interactive[i];
    const r = el.getBoundingClientRect();
    if (!undersized(r) || inSentence(el)) continue;

    // Spacing exception: a 24px circle centered on the target must not touch another target,
    // or the 24px circle of another undersized target.
    const cx = r.left + r.width / 2;
    const cy = r.top + r.height / 2;
    const radius = minTarget / 2;
    let failsSpacing = false;

    for (let j = 0; j < interactive.length; j++) {
      if (i === j) continue;
      const o = interactive[j].getBoundingClientRect();
      const nearestX = Math.max(o.left, Math.min(cx, o.right));
      const nearestY = Math.max(o.top, Math.min(cy, o.bottom));
      const dist = Math.hypot(cx - nearestX, cy - nearestY);
      const centers = Math.hypot(cx - (o.left + o.width / 2), cy - (o.top + o.height / 2));
      if (dist < radius || (undersized(o) && centers < minTarget)) {
        failsSpacing = true;
        break;
      }
    }

    if (failsSpacing) {
      add(el, "target-size-wcag-2-5-8", "HARD",
        { width: Math.round(r.width), height: Math.round(r.height) },
        `>= ${minTarget}x${minTarget} or clear 24px spacing`
      );
    }
  }

  // 6. Paragraphs over 75 characters per rendered line
  const paras = Array.from(document.querySelectorAll("p")).filter(isVisible);
  for (const p of paras) {
    const text = (p.innerText || "").trim();
    if (text.length <= maxChars) continue;
    const range = document.createRange();
    range.selectNodeContents(p);
    const rects = Array.from(range.getClientRects()).filter(r => r.width > 1 && r.height > 1);
    const lines = Math.max(1, rects.length);
    const avgChars = text.length / lines;
    if (avgChars > maxChars) {
      add(p, "line-length-too-long", "WARNING",
        Number(avgChars.toFixed(1)),
        `<= ${maxChars} chars/line`
      );
    }
  }

  // 7. Group check: outer gap not larger than inner gap (WARNING, needs judgment)
  for (const el of allEls) {
    const st = getComputedStyle(el);
    if (st.display !== "flex" && st.display !== "grid") continue;
    const outerGap = Math.max(parseFloat(st.rowGap) || 0, parseFloat(st.columnGap) || 0);
    if (outerGap <= 0) continue;

    for (const child of Array.from(el.children).filter(isVisible)) {
      const cst = getComputedStyle(child);
      if (cst.display !== "flex" && cst.display !== "grid") continue;
      const innerGap = Math.max(parseFloat(cst.rowGap) || 0, parseFloat(cst.columnGap) || 0);
      const hasBorderOrBg =
        parseFloat(cst.borderTopWidth) > 0 ||
        (cst.backgroundColor && cst.backgroundColor !== "rgba(0, 0, 0, 0)" && cst.backgroundColor !== "transparent");

      if (innerGap > 0 && outerGap <= innerGap && !(outerGap === innerGap && hasBorderOrBg)) {
        add(child, "group-gap-ladder", "WARNING",
          { innerGap, outerGap, hasBorderOrBg },
          "outerGap > innerGap (equal only with visible border/bg)"
        );
      }
    }
  }

  return findings;
}
"""


def resolve_target(raw_target: str) -> str:
    if raw_target.startswith(("http://", "https://", "file://")):
        return raw_target
    p = pathlib.Path(raw_target).expanduser().resolve()
    if not p.exists():
        raise FileNotFoundError(f"Target file not found: {p}")
    return p.as_uri()


def launch_browser(playwright: Any) -> Any:
    """Use Playwright's own browser, or an installed Chrome or Edge if it is missing."""
    for channel in (None, "chrome", "msedge"):
        try:
            return playwright.chromium.launch(channel=channel) if channel else playwright.chromium.launch()
        except Exception:
            continue
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit rendered web layout against CoS rules.")
    parser.add_argument("target", help="URL or local HTML file path")
    parser.add_argument(
        "--widths",
        default=",".join(str(w) for w in DEFAULT_WIDTHS),
        help="Comma-separated viewport widths (default: 320,768,1280,1536)",
    )
    parser.add_argument("--shots", help="Folder for one full-page screenshot per width")
    args = parser.parse_args()

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print(
            json.dumps(
                {
                    "error": "Playwright is not installed.",
                    "fix": "pip install playwright && playwright install chromium",
                },
                indent=2,
            ),
            file=sys.stderr,
        )
        return 2

    try:
        url = resolve_target(args.target)
    except FileNotFoundError as exc:
        print(json.dumps({"error": str(exc)}, indent=2), file=sys.stderr)
        return 2

    widths = [int(w.strip()) for w in args.widths.split(",") if w.strip()]
    results: list[dict[str, Any]] = []

    with sync_playwright() as p:
        browser = launch_browser(p)
        if browser is None:
            print(json.dumps({"error": "No browser found.", "fix": "playwright install chromium"}, indent=2), file=sys.stderr)
            return 2
        page = browser.new_page()
        for w in widths:
            page.set_viewport_size({"width": w, "height": 900})
            try:
                page.goto(url, wait_until="load")
            except Exception as exc:
                print(json.dumps({"error": f"Could not open {url}: {str(exc).splitlines()[0]}"}, indent=2), file=sys.stderr)
                return 2
            try:
                # Apps with live connections never go idle, so stop waiting after 3 seconds.
                page.wait_for_load_state("networkidle", timeout=3000)
            except Exception:
                pass
            if args.shots:
                pathlib.Path(args.shots).mkdir(parents=True, exist_ok=True)
                page.screenshot(path=str(pathlib.Path(args.shots) / f"{w}.png"), full_page=True)
            findings = page.evaluate(
                AUDIT_JS,
                {
                    "scale": sorted(SPACING_SCALE),
                    "scaleTol": SCALE_TOLERANCE_PX,
                    "nearMin": NEAR_MISS_MIN_PX,
                    "nearMax": NEAR_MISS_MAX_PX,
                    "minTarget": MIN_TARGET_PX,
                    "maxChars": MAX_CHARS_PER_LINE,
                },
            )
            results.extend(findings)
        browser.close()

    print(json.dumps(results, indent=2))
    has_hard = any(r.get("severity") == "HARD" for r in results)
    return 1 if has_hard else 0


if __name__ == "__main__":
    raise SystemExit(main())
