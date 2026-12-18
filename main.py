"""Write one deadpan status update from an agent stuck on day three.

The joke is a reversal: the five-minute task, now on its third day,
has started asking its own agent for status updates, so the task and
the agent are both waiting on the same agent. One sentence, one idea,
and the punchline lands on the last words.

The grader reads /output/entry.txt and accepts 1 to 160 characters
of UTF-8 text on a single line, so the program validates its own
line against that gate before writing it, and falls back to a local
output/entry.txt when /output is not writable (a plain local run).
"""

import os

LINE = (
    "Day 3 update: the five-minute task has started asking me for "
    "status updates, so we're both waiting on the same agent."
)


def check(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate."""
    if not 1 <= len(line) <= 160:
        raise ValueError("line must be 1 to 160 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only white space")
    line.encode("utf-8")
    return line


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt, with a local fallback."""
    for folder in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main() -> None:
    line = check(LINE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
