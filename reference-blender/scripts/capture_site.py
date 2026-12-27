#!/usr/bin/env python3
"""
Visit reference websites and measure their design, for AI_COWORKER (`reference-blender`).

Usage:
    python reference-blender/scripts/capture_site.py https://a.com https://b.com --out .reference-captures

For each site it saves desktop and phone screenshots plus report.json with fonts,
colors, corner radii, shadows, gaps, content widths and section structure.
It reads public pages only: no logins, no form input, no attempt to pass bot checks.
Page text is left out of the report on purpose, because it is untrusted content.

Needs:  pip install playwright   (uses Chrome or Edge if installed,
        otherwise run: python -m playwright install chromium)
Exit code: 0 all sites captured, 1 some failed, 2 setup or input error.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from typing import Any
from urllib.parse import urlparse

DESKTOP = {"width": 1280, "height": 800}
PHONE = {"width": 390, "height": 844}
# Very long pages make unreadable screenshots, so full-page shots stop here.
MAX_SHOT_HEIGHT = 6000
# A page with less visible text than this is probably a bot check or a failed load.
MIN_TEXT_CHARS = 40
BLOCK_TITLES = re.compile(
    r"just a moment|attention required|access denied|captcha|are you a robot|verify you are human", re.I
)

MEASURE_JS = r"""
async () => {
  const ctx = Object.assign(document.createElement('canvas'), {width: 1, height: 1})
    .getContext('2d', {willReadFrequently: true});
  // Paint and read back, so oklch(), lab() and rgb() all become hex. Mostly transparent colors are ignored.
  const hex = (c) => {
    ctx.clearRect(0, 0, 1, 1); ctx.fillStyle = c; ctx.fillRect(0, 0, 1, 1);
    const [r, g, b, a] = ctx.getImageData(0, 0, 1, 1).data;
    return a < 128 ? null : '#' + [r, g, b].map(v => v.toString(16).padStart(2, '0')).join('');
  };
  const add = (m, k, n) => { if (k !== null && k !== '') m[k] = (m[k] || 0) + n; };
  const top = (m, n) => {
    const total = Object.values(m).reduce((a, b) => a + b, 0) || 1;
    return Object.entries(m).sort((a, b) => b[1] - a[1]).slice(0, n)
      .map(([value, w]) => ({value, share: +(w / total).toFixed(2)}));
  };
  const font = (s) => s.fontFamily.split(',')[0].replace(/["']/g, '').trim();
  const px = (v) => Math.round(parseFloat(v)) + 'px';
  const m = {bg: {}, text: {}, action: {}, headFont: {}, bodyFont: {}, bodySize: {},
             radius: {}, shadow: {}, gap: {}, width: {}};
  const headings = {}; let chars = 0, animated = 0, hasGradient = false;
  for (const el of document.querySelectorAll('body, body *')) {
    const r = el.getBoundingClientRect(), s = getComputedStyle(el);
    if (r.width < 2 || r.height < 2 || s.visibility === 'hidden' || s.opacity === '0') continue;
    if (s.backgroundImage.includes('gradient(')) hasGradient = true;
    if (s.animationName !== 'none') animated++;
    const n = [...el.childNodes].filter(c => c.nodeType === 3)
      .reduce((t, c) => t + c.textContent.trim().length, 0);
    if (n) {
      chars += n; add(m.text, hex(s.color), n);
      const h = el.closest('h1,h2,h3');
      if (h) {
        add(m.headFont, font(s), n);
        headings[h.tagName] = headings[h.tagName] || {size: s.fontSize, weight: s.fontWeight,
          line_height: s.lineHeight, letter_spacing: s.letterSpacing, align: s.textAlign};
      } else { add(m.bodyFont, font(s), n); add(m.bodySize, s.fontSize, n); }
    }
    const isAction = el.matches('button, a, [role=button], input[type=submit]');
    if (isAction) add(m.action, hex(s.backgroundColor), 1);
    const boxed = hex(s.backgroundColor) || s.boxShadow !== 'none' || parseFloat(s.borderTopWidth) > 0;
    if (boxed && el !== document.body && r.height > 16)
      add(m.radius, parseFloat(s.borderTopLeftRadius) >= r.height / 2 ? 'pill' : px(s.borderTopLeftRadius), 1);
    if (s.boxShadow !== 'none') add(m.shadow, s.boxShadow, 1);
    if (/flex|grid/.test(s.display) && el.children.length > 1) {
      if (parseFloat(s.rowGap) > 0) add(m.gap, px(s.rowGap), 1);
      else if (parseFloat(s.columnGap) > 0) add(m.gap, px(s.columnGap), 1);
    }
    if (s.maxWidth.endsWith('px') && parseFloat(s.maxWidth) >= 320) add(m.width, px(s.maxWidth), 1);
  }
  // Background shares: sample what is on top at a grid of points, one screen at a time.
  // Adding up element areas would count hidden layers.
  const end = Math.min(document.documentElement.scrollHeight, 12000);
  for (let y = 0; y < end; y += innerHeight) {
    scrollTo(0, y); await new Promise(r => setTimeout(r, 30));
    for (let i = 0; i < 16; i++) for (let j = 0; j < 10; j++) {
      const stack = document.elementsFromPoint((i + 0.5) * innerWidth / 16, (j + 0.5) * innerHeight / 10);
      let found = '#ffffff';
      for (const el of stack) {
        if (el.matches('img, picture, video, canvas, svg, svg *')) { found = 'media'; break; }
        const s = getComputedStyle(el), c = parseFloat(s.opacity) > 0.5 && hex(s.backgroundColor);
        if (c) { found = c; break; }
        if (/gradient\(|url\(/.test(s.backgroundImage)) { found = 'gradient or image'; break; }
      }
      add(m.bg, found, 1);
    }
  }
  scrollTo(0, 0);
  // Sections: walk down through single-child wrappers until the page splits into blocks.
  const big = (e) => { const r = e.getBoundingClientRect(); return r.width >= innerWidth * 0.6 && r.height >= 80; };
  const skip = 'script,style,nav,header,footer,noscript';
  const kids = (e) => [...e.children].filter(c => !c.matches(skip) && big(c));
  let root = document.querySelector('main') || document.body, blocks = kids(root);
  while (blocks.length === 1 && kids(blocks[0]).length) blocks = kids(blocks[0]);
  // Open up any block taller than 2.5 screens, because it is usually a wrapper around several sections.
  for (let pass = 0; pass < 4; pass++)
    blocks = blocks.flatMap(b => b.offsetHeight > innerHeight * 2.5 && kids(b).length ? kids(b) : [b]);
  const columns = (block) => {
    let best = 1;
    for (const el of [block, ...block.querySelectorAll('*')]) {
      if (el.getBoundingClientRect().width < innerWidth * 0.5) continue;
      const rects = [...el.children].map(c => c.getBoundingClientRect())
        // Ignore carousels, logo strips and anything off screen, which are not columns.
        .filter(r => r.width > innerWidth * 0.14 && r.height > 60 && r.left > -8 && r.right < innerWidth + 8);
      if (rects.length < 2) continue;
      // Count side by side only. Stacked slides share a top edge but overlap.
      let count = 0, edge = -Infinity;
      for (const r of rects.filter(r => Math.abs(r.top - rects[0].top) < 8).sort((a, b) => a.left - b.left))
        if (r.left >= edge - 8) { count++; edge = r.right; }
      best = Math.max(best, count);
    }
    return best;
  };
  const sections = blocks.slice(0, 20).map(b => {
    const s = getComputedStyle(b), r = b.getBoundingClientRect();
    return {height: Math.round(r.height), columns: columns(b), background: hex(s.backgroundColor),
      images: b.querySelectorAll('img, picture, svg[width]').length,
      videos: b.querySelectorAll('video, iframe').length};
  });
  return {
    text_chars: chars,
    colors: {backgrounds: top(m.bg, 6), text: top(m.text, 5), buttons_and_links: top(m.action, 4),
             uses_gradients: hasGradient},
    type: {heading_fonts: top(m.headFont, 3), body_fonts: top(m.bodyFont, 3), body_sizes: top(m.bodySize, 4), headings},
    shape: {corner_radii: top(m.radius, 5), shadows: top(m.shadow, 3)},
    space: {gaps: top(m.gap, 6), max_widths: top(m.width, 4), page_height: document.documentElement.scrollHeight},
    sections, animated_elements: animated,
  };
}
"""


def slug(url: str, taken: set[str]) -> str:
    parts = urlparse(url)
    base = re.sub(r"[^a-z0-9]+", "-", (parts.netloc + parts.path).lower()).strip("-")[:60] or "site"
    name, n = base, 2
    while name in taken:
        name, n = f"{base}-{n}", n + 1
    taken.add(name)
    return name


def screenshot(page: Any, path: pathlib.Path, width: int) -> None:
    height = min(page.evaluate("document.documentElement.scrollHeight"), MAX_SHOT_HEIGHT)
    page.screenshot(path=str(path), full_page=True, clip={"x": 0, "y": 0, "width": width, "height": height})


def load(page: Any, url: str, timeout: int) -> int | None:
    response = page.goto(url, wait_until="domcontentloaded", timeout=timeout)
    try:
        page.wait_for_load_state("load", timeout=timeout)
    except Exception:
        pass  # A slow tracker or video should not lose the whole capture.
    # Scroll once so lazy images and reveal-on-scroll content appear, then return to the top.
    page.evaluate(
        """async () => { const end = Math.min(document.documentElement.scrollHeight, 12000);
        for (let y = 0; y < end; y += 600) { scrollTo(0, y); await new Promise(r => setTimeout(r, 80)); }
        scrollTo(0, 0); await new Promise(r => setTimeout(r, 400)); }"""
    )
    return response.status if response else None


def capture(browser: Any, url: str, out: pathlib.Path, name: str, timeout: int) -> dict[str, Any]:
    result: dict[str, Any] = {"url": url, "status": "failed"}
    context = browser.new_context(viewport=DESKTOP, accept_downloads=False)
    try:
        page = context.new_page()
        http = load(page, url, timeout)
        measured = page.evaluate(MEASURE_JS)
        result.update(final_url=page.url, http_status=http)
        blocked = (http or 200) >= 400 or BLOCK_TITLES.search(page.title() or "")
        if blocked or measured["text_chars"] < MIN_TEXT_CHARS:
            result["status"] = "blocked_or_empty"
            result["reason"] = "Error page, bot check or almost no text. Ask the user for screenshots instead."
            return result
        desktop, phone = out / f"{name}-desktop.png", out / f"{name}-phone.png"
        screenshot(page, desktop, DESKTOP["width"])
        page.set_viewport_size(PHONE)
        page.wait_for_timeout(500)
        screenshot(page, phone, PHONE["width"])
        result.update(status="captured", screenshots=[str(desktop), str(phone)], measured=measured)
    except Exception as exc:
        result["reason"] = str(exc).splitlines()[0][:300]
    finally:
        context.close()
    return result


def launch(playwright: Any) -> Any:
    errors = []
    for channel in (None, "chrome", "msedge"):
        try:
            return playwright.chromium.launch(channel=channel) if channel else playwright.chromium.launch()
        except Exception as exc:
            errors.append(str(exc).splitlines()[0])
    raise RuntimeError("No browser found. Run: python -m playwright install chromium. " + errors[0])


def main() -> int:
    parser = argparse.ArgumentParser(description="Measure the design of reference websites.")
    parser.add_argument("urls", nargs="+", help="Public http(s) page addresses")
    parser.add_argument("--out", default=".reference-captures", help="Output folder")
    parser.add_argument("--timeout", type=int, default=30, help="Seconds to wait per page")
    args = parser.parse_args()

    urls = [u if "://" in u else f"https://{u}" for u in args.urls]
    for url in urls:
        if urlparse(url).scheme not in ("http", "https") or not urlparse(url).netloc:
            print(json.dumps({"error": f"Not a web address: {url}"}), file=sys.stderr)
            return 2
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print(json.dumps({"error": "Playwright is missing. Run: pip install playwright"}), file=sys.stderr)
        return 2

    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    taken: set[str] = set()
    with sync_playwright() as p:
        try:
            browser = launch(p)
        except RuntimeError as exc:
            print(json.dumps({"error": str(exc)}), file=sys.stderr)
            return 2
        sites = [capture(browser, u, out, slug(u, taken), args.timeout * 1000) for u in urls]
        browser.close()

    report = json.dumps({"sites": sites}, indent=2, ensure_ascii=False)
    (out / "report.json").write_text(report + "\n", encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    print(report)
    return 0 if all(s["status"] == "captured" for s in sites) else 1


if __name__ == "__main__":
    raise SystemExit(main())
