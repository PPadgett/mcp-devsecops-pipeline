#!/usr/bin/env python3
"""
Fast Python syntax checker.

Recursively compiles all .py files to catch syntax errors quickly.
Exits non-zero if any syntax error is found.
"""

from __future__ import annotations

import os
import sys
import py_compile


EXCLUDE_DIRS = {
    ".git",
    ".github",
    ".venv",
    "venv",
    "__pycache__",
    ".pytest_cache",
    "htmlcov",
}


def should_skip_dir(dirname: str) -> bool:
    basename = os.path.basename(dirname)
    return basename in EXCLUDE_DIRS


def main() -> int:
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
    failures: list[tuple[str, Exception]] = []

    for root, dirs, files in os.walk(repo_root):
        # prune excluded dirs in-place
        dirs[:] = [d for d in dirs if not should_skip_dir(os.path.join(root, d))]

        for filename in files:
            if not filename.endswith(".py"):
                continue
            path = os.path.join(root, filename)
            try:
                py_compile.compile(path, doraise=True)
            except Exception as exc:  # SyntaxError or others
                failures.append((path, exc))

    if failures:
        print("Python syntax errors detected:")
        for path, exc in failures:
            print(f" - {path}: {exc}")
        return 1

    print("Python syntax OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())


