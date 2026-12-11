#!/usr/bin/env python3
"""Make.fun entry: Funniest One-Line Excuse for Being Late.

Writes exactly one excuse for being late, one line,
to output/entry.txt. Runs twice must produce identical bytes:
fixed string only, no random, no time, no network, no environment input.
"""
import os

EXCUSE = "The traffic was fine, but my car refused to start until I apologized for last week's road rage."
# 95 characters: one line, one sentence, inside the bounty gate of 1-200.
# Concrete scene (car will not start) + one absurd logical twist
# (the car holds a grudge and demands an apology for road rage).

def main():
    # make.fun grading expects /output/entry.txt; also support a local
    # ./output/entry.txt when /output is not writable in local testing.
    candidates = ["/output/entry.txt", os.path.join(os.getcwd(), "output", "entry.txt")]
    written = None
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(EXCUSE + "\n")
            os.chmod(path, 0o644)
            written = path
            break
        except OSError:
            continue
    if written is None:
        raise SystemExit("could not write entry.txt to any output path")
    print(written)

if __name__ == "__main__":
    main()
