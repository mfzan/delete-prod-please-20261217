#!/usr/bin/env python3
"""Entry for make.fun: polite note left after deleting production."""

import os

ENTRY = (
    "Dear production, thank you so much for having me — I accidentally "
    "deleted your database, but I folded the logs, watered the "
    "houseplants, and shan't stay for dessert."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
