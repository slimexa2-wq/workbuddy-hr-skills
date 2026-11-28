"""Enforceable architecture checks for workbuddy-hr-skills."""

from __future__ import annotations

import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    errors: list[str] = []

    if not (ROOT / "tests" / "__init__.py").is_file():
        errors.append("Missing tests/__init__.py for unittest discovery")

    skills_dir = ROOT / "skills"
    if skills_dir.is_dir():
        for skill in sorted(skills_dir.iterdir()):
            if skill.is_dir() and not skill.name.startswith("."):
                if not (skill / "SKILL.md").is_file():
                    errors.append(f"Skill missing SKILL.md: {skill.relative_to(ROOT)}")

    for folder in ("guards", "scripts"):
        d = ROOT / folder
        if not d.is_dir():
            continue
        for py in sorted(d.glob("*.py")):
            rel = py.relative_to(ROOT).as_posix()
            tree = ast.parse(py.read_text(encoding="utf-8"), filename=rel)
            for node in ast.walk(tree):
                if isinstance(node, ast.ExceptHandler):
                    if node.type is None:
                        errors.append(f"{rel}:{node.lineno} bare except is forbidden")
                    if len(node.body) == 1 and isinstance(node.body[0], ast.Pass):
                        errors.append(f"{rel}:{node.lineno} silent except-pass is forbidden")

    hub_file = ROOT / "ultra_modules" / "hub.py"
    if hub_file.is_file():
        tree = ast.parse(hub_file.read_text(encoding="utf-8"), filename="ultra_modules/hub.py")
        for node in ast.walk(tree):
            if isinstance(node, ast.ExceptHandler) and len(node.body) == 1 and isinstance(node.body[0], ast.Pass):
                errors.append(f"ultra_modules/hub.py:{node.lineno} silent except-pass is forbidden")

    if errors:
        for err in errors:
            print(f"[ARCH-CHECK FAIL] {err}", file=sys.stderr)
        return 1
    print("arch_check OK (workbuddy-hr-skills)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
