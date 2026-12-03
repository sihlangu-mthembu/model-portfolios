"""Load the frozen pre-registration and refuse to run if it has changed since the freeze."""
from __future__ import annotations

import subprocess
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CFG = yaml.safe_load((ROOT / "configs" / "prereg.yaml").read_text())

# The commit at which the owner-approved pre-registration was frozen (2026-12-03).
FREEZE_COMMIT = "9da9e08ed886d95724b8b2652087806d390dc7c8"
FROZEN_FILES = ["PREREGISTRATION.md", "configs/prereg.yaml"]


def assert_frozen() -> None:
    """Stop unless the pre-registration files are byte-identical to the freeze commit."""
    try:
        diff = subprocess.run(["git", "-C", str(ROOT), "diff", "--quiet", FREEZE_COMMIT, "--", *FROZEN_FILES])
    except FileNotFoundError:
        raise SystemExit("git is needed to check the freeze")
    if diff.returncode != 0:
        raise SystemExit("The pre-registration differs from the frozen commit; record an amendment instead.")
