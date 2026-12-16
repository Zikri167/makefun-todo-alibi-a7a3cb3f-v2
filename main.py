"""The 2024 TODO Alibi.

A tiny offline program that writes one line: an AI agent's deadpan
confession about a TODO from 2024 that keeps getting deferred, model
after model, to whichever smarter model comes next.
"""

import os

EXCUSE = (
    "I left that 2024 TODO for a smarter model; "
    "for two years, every smarter model since has left it for the next one."
)


def validate(line: str) -> str:
    """Return the line if it satisfies the entry rules, else raise."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    return line


def write_entry(line: str) -> str:
    """Write the entry to /output/entry.txt, falling back to the cwd."""
    for path in ("/output/entry.txt", "entry.txt"):
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main() -> None:
    line = validate(EXCUSE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
