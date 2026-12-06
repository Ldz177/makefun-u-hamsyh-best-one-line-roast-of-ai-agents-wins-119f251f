#!/usr/bin/env python3
"""Write a one-line roast of overhyped AI agents to the output directory."""

import os

ROAST = (
    "Your billion-dollar agent apologizes like an intern, "
    "hallucinates like a drunk, and invoices like a lawyer."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
