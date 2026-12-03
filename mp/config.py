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

# Round 2, approved and frozen 2026-12-03.
CFG2 = yaml.safe_load((ROOT / "configs" / "prereg_round2.yaml").read_text())
FREEZE2_COMMIT = "f2ee83aef7cf1c0802b8e5c6384ace3f2e994452"
FROZEN2_FILES = ["PREREGISTRATION_ROUND2.md", "configs/prereg_round2.yaml"]


def assert_frozen() -> None:
    """Stop unless both rounds' pre-registration files are byte-identical to their freeze commits."""
    for commit, files in ((FREEZE_COMMIT, FROZEN_FILES), (FREEZE2_COMMIT, FROZEN2_FILES)):
        try:
            diff = subprocess.run(["git", "-C", str(ROOT), "diff", "--quiet", commit, "--", *files])
        except FileNotFoundError:
            raise SystemExit("git is needed to check the freeze")
        if diff.returncode != 0:
            raise SystemExit(f"{files} differ from the frozen commit {commit[:7]}; record an amendment instead.")
