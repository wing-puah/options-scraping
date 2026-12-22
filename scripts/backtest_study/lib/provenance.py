"""`git` read-outs for report headers, shared by the studies.

Each study carried a private `_git(*args)` that runs git in the repo root. Two
shapes were in use, and they differ on purpose in what they return on failure,
so both are kept: `git` (any exception -> "?", 10 s timeout) and `git_blank`
(only OSError caught -> "", no timeout). `root` defaults to the repo root; the
runner passes its own `ROOT` so tests that repoint it still work.
"""
from __future__ import annotations

import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]


def git(*args: str, root: Path | None = None) -> str:
    try:
        return subprocess.run(["git", *args], cwd=root or REPO_ROOT, capture_output=True,
                              text=True, timeout=10).stdout.strip()
    except Exception:
        return "?"


def git_blank(*args: str, root: Path | None = None) -> str:
    try:
        return subprocess.run(["git", *args], cwd=root or REPO_ROOT, capture_output=True,
                              text=True, check=False).stdout.strip()
    except OSError:
        return ""
