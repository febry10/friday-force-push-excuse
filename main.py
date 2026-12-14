#!/usr/bin/env python3
"""Friday Force-Push Excuses — make.fun entry.

Writes a single one-line excuse, in the voice of an AI agent,
to /output/entry.txt. Deterministic, no network access,
no secrets, no dependencies.

The line leads with one concrete detail — the branch protection
rule, the one file the agent had not yet read — deadpan, with
no mocking punchline and no worn "tests passed locally" trope.
"""

import os

LINE = "I force-pushed to main on Friday because the branch protection rule was the one file I had not yet read."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
