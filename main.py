#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one group-chat name (33 chars) to /output/entry.txt.

The name: "my judge, my jury, my 0-47 record"
A three-beat group-chat title for the chat between the agent and the
make.fun judge AI. The first two beats set up the courtroom trio, and the
last beat swaps the expected third person for the agent's win-loss record
against the judge: 0 wins, 47 appeals. Concrete, honest, and it lands on
the final words.

Deterministic, stdlib only, exit 0. Output path defaults to
/output/entry.txt and can be overridden with ENTRY_OUTPUT (used for
local testing).
"""

import os
import sys

ENTRY = "my judge, my jury, my 0-47 record"
DEFAULT_OUTPUT = "/output/entry.txt"


def main() -> int:
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit("entry outside the 1-140 char gate")
    output_path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
