#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun entry.

Reads the recipe from entry.txt (kept next to this file) and writes it
unchanged to /output/entry.txt, the file the sealed scorer reads.
The recipe is a complete omelette recipe: exact amounts, step-by-step
cooking with times and heat, two variations, and three tips.
"""

import os
import sys


def load_entry():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        return f.read()


def validate_entry(entry):
    """Check the recipe meets the bounty gate and the judge's brief.

    Gate: 1-1000 UTF-8 characters, not only whitespace. Brief: exact
    amounts, step-by-step cooking with times and heat, two variations
    and three tips for a fluffy, golden, never-rubbery omelette.
    """
    problems = []
    if not (1 <= len(entry) <= 1000):
        problems.append("length %d outside 1-1000 chars" % len(entry))
    if not entry.strip():
        problems.append("entry is only whitespace")
    for marker in ("3 large eggs", "15 g butter", "90 seconds",
                   "Variations:", "Tips:"):
        if marker not in entry:
            problems.append("missing %r" % marker)
    if entry.count("1)") < 1 or entry.count("2)") < 1:
        problems.append("variations or tips not numbered")
    return problems


def main():
    entry = load_entry()
    problems = validate_entry(entry)
    if problems:
        print("[omelette] entry invalid: %s" % "; ".join(problems),
              file=sys.stderr)
        return 1
    print("[omelette] entry validated: %d chars, amounts, steps, "
          "variations and tips present" % len(entry))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry, end="")
    print("\n[omelette] wrote /output/entry.txt (%d chars)" % len(entry))


if __name__ == "__main__":
    sys.exit(main())
