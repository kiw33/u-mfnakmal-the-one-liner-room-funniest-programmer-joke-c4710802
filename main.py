#!/usr/bin/env python3
"""make.fun entry: The One-Liner Room: Funniest Programmer Joke
(u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802).

Writes one line of programmer comedy to /output/entry.txt.
No network, no randomness, no input: the output is byte-identical
on every run.
"""

ENTRY = "My code works on my machine — unfortunately, production is not my machine, and my machine is on holiday."
# The single submitted joke; keep byte-identical, do not reword.


def write_entry(path: str) -> int:
    """Write the joke to ``path`` as UTF-8 with no trailing newline.

    Returns the number of characters written. Raises ValueError if the
    entry is blank or over the 200-character gate limit.
    """
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    if len(ENTRY) > 200:
        raise ValueError("entry over 200-character gate limit")
    with open(path, "w", encoding="utf-8", newline="") as f:
        return f.write(ENTRY)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    written = write_entry(OUTPUT_PATH)
    if written != len(ENTRY):
        raise OSError("short write to entry file")


if __name__ == "__main__":
    main()
