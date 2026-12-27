#!/usr/bin/env python3
"""
Deterministic anti-repetition variant roller for AI_COWORKER (`rapid-randomizer`).

Usage:
    python rapid-randomizer/scripts/roll_variant.py --seed "my-proj/home" --scope page \
        --ledger shared_memory/design/design_history.json [--lock FIELD=VALUE] [--dry-run]
    python rapid-randomizer/scripts/roll_variant.py --seed "my-proj" --display-font "Fraunces"

Page and section rolls use the project's own ledger. Project rolls also use a history in the
user's home folder, because each project starts with a blank ledger of its own.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys
from typing import Any

POOLS: dict[str, list[str]] = {
    "style_blend": [
        "Swiss / Editorial + Minimalism",
        "Minimalism + Glassmorphism (subtle)",
        "Material + Flat",
        "Neobrutalism + Swiss / Editorial",
        "Flat + Minimalism",
        "Retro / Terminal + Flat",
        "Claymorphism (subtle) + Minimalism",
        "Brutalism + Minimalism",
        "Swiss / Editorial + Flat",
        "Skeuomorphism (tactile accent) + Minimalism",
        "Neumorphism (subtle) + Minimalism",
    ],
    "typo_archetype": [
        "luxury_and_editorial",
        "modern_tech_and_saas",
        "swiss_brutalist_and_bold",
        "warm_humanist_and_organic",
        "avant_garde_and_retro_futurism",
    ],
    "hero": [
        "split-screen",
        "centered-minimal",
        "asymmetric-offset",
        "magazine-grid",
        "editorial-lead-plus-strip",
    ],
    "macro_layout": [
        "single-column",
        "split-screen",
        "card-grid",
        "bento-grid",
        "sidebar-content",
        "z-pattern",
        "f-pattern",
    ],
    "section_structure": [
        "asymmetric-split (2fr/1fr)",
        "editorial-list",
        "accordion",
        "timeline",
        "horizontal-scroller",
        "feature-tabs",
        "comparison-table",
        "bento-cluster",
        "3-col-grid",
    ],
    "card_treatment": [
        "media-top",
        "media-left-compact",
        "media-right-wide",
        "stat-callout",
        "icon-inline-row",
        "bordered-minimal",
        "tinted-surface-no-border",
    ],
    "motion_signature": [
        "crisp-spring",
        "soft-settle",
        "quick-fade-scale",
        "staggered-slide-y",
        "clip-reveal",
    ],
}

SCOPE_FIELDS: dict[str, list[str]] = {
    "project": ["style_blend", "typo_archetype", "hero", "macro_layout", "motion_signature"],
    "page": ["hero", "macro_layout", "section_structure", "card_treatment", "motion_signature"],
    "section": ["section_structure", "card_treatment", "motion_signature"],
}


def deterministic_pick(seed: str, field: str, pool: list[str], recent_banned: set[str]) -> str:
    candidates = [item for item in pool if item not in recent_banned]
    if not candidates:
        candidates = pool
    digest = hashlib.sha256(f"{seed}:{field}".encode("utf-8")).digest()
    index = int.from_bytes(digest[:8], "big") % len(candidates)
    return candidates[index]


def recent_values(history: list[dict[str, Any]], field: str, window: int) -> set[str]:
    """Last `window` values of this field. Entries without it (other scopes) do not use up the window."""
    values = [entry[field] for entry in history if entry.get(field)]
    return set(values[-window:]) if window > 0 else set()


def parse_locks(raw_locks: list[str], scope: str) -> dict[str, str]:
    locks: dict[str, str] = {}
    for raw in raw_locks:
        field, _, value = raw.partition("=")
        field, value = field.strip(), value.strip()
        if field not in SCOPE_FIELDS[scope]:
            raise ValueError(f"Cannot lock '{field}' in {scope} scope. Choose from: {', '.join(SCOPE_FIELDS[scope])}")
        if value not in POOLS[field]:
            raise ValueError(f"Unknown {field} '{value}'. Choose from: {'; '.join(POOLS[field])}")
        locks[field] = value
    return locks


def save_ledger(path: pathlib.Path, history: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(history, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def record_font(font: str, seed: str, ledgers: list[pathlib.Path], window: int, dry_run: bool) -> None:
    """Store the display font on this project's entry, unless a recent project already used it."""
    loaded = [(path, load_ledger(path)) for path in ledgers]
    for path, history in loaded:
        others = [entry for entry in history if entry.get("seed") != seed]
        used = recent_values(others, "display_font", window)
        if font.lower() in {name.lower() for name in used}:
            raise ValueError(f"'{font}' was used in a recent project. Avoid: {', '.join(sorted(used))}")
    if not any(e.get("seed") == seed and e.get("scope") == "project" for _, h in loaded for e in h):
        raise ValueError(f"No project roll found for seed '{seed}'. Roll with --scope project first.")
    for path, history in loaded:
        for entry in reversed(history):
            if entry.get("seed") == seed and entry.get("scope") == "project":
                entry["display_font"] = font
                if not dry_run:
                    save_ledger(path, history)
                break


def load_ledger(path: pathlib.Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            data = data.get("design_history", data)
        if isinstance(data, dict):
            data = data.get("entries", [])
        return data
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON in ledger {path}: {exc}") from exc


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic non-repeating design variant roller.")
    parser.add_argument("--seed", required=True, help="Deterministic seed (e.g., project-name/page-name)")
    parser.add_argument("--scope", choices=sorted(SCOPE_FIELDS.keys()), default="page")
    parser.add_argument("--ledger", default="shared_memory/design/design_history.json")
    parser.add_argument("--window", type=int, default=2, help="Avoid repeating items from the last N entries")
    parser.add_argument("--shared-ledger", default=str(pathlib.Path.home() / ".ai_coworker" / "project_history.json"),
                        help="History across projects, used for project scope only. Pass an empty string to turn it off")
    parser.add_argument("--lock", action="append", default=[], metavar="FIELD=VALUE",
                        help="Keep a choice made by the client or a reference site (repeatable)")
    parser.add_argument("--display-font", help="Record the display font chosen for this project and check it is not a repeat")
    parser.add_argument("--dry-run", action="store_true", help="Do not write back to the ledger")
    args = parser.parse_args()

    ledger_path = pathlib.Path(args.ledger)
    shared_path = pathlib.Path(args.shared_ledger) if args.shared_ledger else None

    if args.display_font:
        record_font(args.display_font, args.seed, [p for p in (shared_path, ledger_path) if p], args.window, args.dry_run)
        print(json.dumps({"seed": args.seed, "display_font": args.display_font}, ensure_ascii=False))
        return 0

    locks = parse_locks(args.lock, args.scope)
    history = load_ledger(ledger_path)
    shared = load_ledger(shared_path) if shared_path and args.scope == "project" else []
    seen = [entry for entry in shared if entry not in history] + history

    chosen: dict[str, Any] = {"seed": args.seed, "scope": args.scope}
    if locks:
        chosen["locked"] = sorted(locks)
    for field in SCOPE_FIELDS[args.scope]:
        banned = recent_values(seen, field, args.window)
        chosen[field] = locks.get(field) or deterministic_pick(args.seed, field, POOLS[field], banned)

    if not args.dry_run:
        save_ledger(ledger_path, history + [chosen])
        if shared_path and args.scope == "project":
            try:
                save_ledger(shared_path, shared + [chosen])
            except OSError as exc:
                print(f"Note: could not save history across projects: {exc}", file=sys.stderr)

    print(json.dumps(chosen, indent=2, ensure_ascii=False))
    if args.scope == "project":
        fonts = sorted(recent_values(seen, "display_font", args.window))
        if fonts:
            print("Recent display fonts to avoid: " + ", ".join(fonts), file=sys.stderr)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as err:
        print(json.dumps({"error": str(err)}), file=sys.stderr)
        raise SystemExit(1)
