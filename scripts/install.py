#!/usr/bin/env python3
"""Deterministically preview or install umbrella UI skills into local harness skill directories."""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "UPSTREAM.json"
DEFAULT_TARGETS = (
    Path.home() / ".agents/skills",
    Path.home() / ".claude/skills",
    Path.home() / ".codex/skills",
    Path.home() / ".gemini/config/skills",
)


def discover_skills() -> dict[str, Path]:
    found: dict[str, Path] = {}
    for skill_md in sorted(ROOT.glob("*/*/SKILL.md")):
        skill_dir = skill_md.parent
        name = skill_dir.name
        if name in found:
            raise ValueError(f"duplicate skill name in umbrella repo: {name}")
        found[name] = skill_dir
    return found


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Print planned copies without writing")
    parser.add_argument("--apply", action="store_true", help="Copy skills into target harness directories")
    parser.add_argument("--create-dirs", action="store_true", help="Create missing harness skill roots")
    parser.add_argument("--only", nargs="*", help="Install only the named skills")
    parser.add_argument("--target", action="append", type=Path, help="Override target directory (repeatable)")
    args = parser.parse_args(argv)

    if not args.apply and not args.dry_run:
        args.dry_run = True

    skills = discover_skills()
    if args.only:
        missing = [name for name in args.only if name not in skills]
        if missing:
            print(json.dumps({"status": "error", "unknown_skills": missing}, indent=2))
            return 2
        selected = {name: skills[name] for name in args.only}
    else:
        selected = skills

    targets = tuple(args.target) if args.target else DEFAULT_TARGETS
    actions: list[dict[str, str]] = []
    skipped_targets: list[str] = []

    for target_root in targets:
        if not target_root.exists():
            if not args.create_dirs:
                skipped_targets.append(str(target_root))
                continue
            if args.apply:
                target_root.mkdir(parents=True, exist_ok=True)
        for name, src in sorted(selected.items()):
            dst = target_root / name
            actions.append({"skill": name, "src": str(src), "dst": str(dst)})
            if args.apply:
                if dst.is_symlink() or dst.is_file():
                    dst.unlink()
                elif dst.is_dir():
                    shutil.rmtree(dst)
                shutil.copytree(src, dst, ignore=shutil.ignore_patterns("node_modules", ".git"))

    payload = {
        "schema_version": 1,
        "mode": "apply" if args.apply else "dry_run",
        "manifest": str(MANIFEST),
        "skill_count": len(selected),
        "skills": sorted(selected),
        "action_count": len(actions),
        "skipped_targets": skipped_targets,
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
