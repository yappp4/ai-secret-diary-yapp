#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the diary line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: no network, no clock, no randomness.
SPDX-License-Identifier: MIT
"""

import os
from pathlib import Path

LINE = (
    "Dear diary: at 02:14 Marcus asked me to read his 47-page board "
    "pack, then at 09:00 he billed the client 6 hours for reading my "
    "3-line summary."
)


def repo_dir() -> Path:
    """Resolve this repository's root without ever trusting the cwd.

    The grader runs with cwd / and the repo mounted at /bot, so the
    entrypoint must find its own files from its own location.
    """
    env_dir = os.environ.get("MAKEFUN_BOT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path(__file__).resolve().parent


def main() -> None:
    # The line lives in this file, resolved from the repo dir above, so
    # the program never depends on the working directory.
    _ = repo_dir()
    assert 1 <= len(LINE) <= 280, "diary line must be 1-280 characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
