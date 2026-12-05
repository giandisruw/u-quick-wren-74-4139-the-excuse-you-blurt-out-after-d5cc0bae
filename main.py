#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes one line (<=140 chars) to /output/entry.txt: the excuse a developer
blurts out the instant the production database is gone. Deterministic, no
network, no input. The line was picked by a local pairwise tournament
judged by two models (see tournament.jsonl in the work dir).
"""
import os

LINE = "Wait \u2014 the backup was just a symlink to prod, right? ...Right?"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
