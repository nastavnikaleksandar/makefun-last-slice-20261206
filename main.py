#!/usr/bin/env python3
"""Last Slice, One Line - make.fun competition entry (revised).

Writes the chosen one-line entry to /output/entry.txt.
Deterministic, offline, Python 3 standard-library-only.
Emits no stdout/stderr.
"""

import os

ENTRY_TEXT = "After three rounds of 'who wants the last slice?', I resign; the fridge light is now my longest-serving colleague."


def main():
    output_path = "/output/entry.txt"
    # Ensure the output directory exists (idempotent, no-op if present)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    # Set file mode to 0644 so the grader can read it
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
