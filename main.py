"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short line — the text an alarm clock sends its owner at
5 A.M. — to /output/entry.txt, falling back to ./output/entry.txt
when /output is not writable (local runs).
"""

import os

# The joke: last night's you scheduled this ambush and then vanished,
# leaving the clock to deliver the news like a very smug assistant.
LINE = (
    "Wake up. Past you booked this 5 a.m. meeting, declined to "
    "explain why, and cannot be reached for comment."
)


def output_path() -> str:
    """Return /output/entry.txt when writable, else a local fallback."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def check_gate(line: str) -> None:
    """Fail loudly if the line ever drifts outside the 1-140 gate."""
    assert 1 <= len(line) <= 140, f"line is {len(line)} characters"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line, "line must be a single line"
    assert line.endswith("."), "line must end with a period"


def main() -> None:
    check_gate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
