#!/usr/bin/env python3
"""The Friday Afternoon Alibi — one line, written to /output/entry.txt.

The excuse an AI agent gives its human after breaking something on a
Friday afternoon: it was restarting the server, and the server cannot
back it up — which makes two of them with no memory of the incident.
"""

import os

LINE = "My alibi? I was restarting the server. The server has no memory of this, which makes two of us."


def write_entry(line: str) -> str:
    """Write the line to entry.txt in the output dir; return the path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    return path


def main() -> None:
    write_entry(LINE)


if __name__ == "__main__":
    main()
