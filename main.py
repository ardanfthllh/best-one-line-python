"""Best One Line of Python — make.fun entry generator.

Writes a single line of Python to /output/entry.txt.

The entry: one line that turns a plain dict of weekday numbers into a
horizontal bar chart, printed straight to the terminal. No imports, no
loops spelled out, no helper function — just a dict, a comprehension, an
f-string and the block character doing all the work:

    print('\\n'.join(f'{d:>3} {"█"*v}' for d, v in {...}.items()))

Why this line is a strong entry:
  * Surprising — a whole chart (labels, alignment, bars) from one
    expression; most readers expect a chart to need a library.
  * Useful — the pattern is genuinely reusable: swap the dict for any
    label -> count mapping (sales per day, bugs per module, votes per
    option) and you get an instant terminal chart.
  * Runnable — it is verified below (compile + exec with stdout
    captured) before anything is written, and the run must print one
    bar per dict entry with the exact bar lengths from the data.
  * Tight — 112 characters, every one of them earning its place.

Gate (competition.yaml): /output/entry.txt must be UTF-8 text of
1-500 characters, not only whitespace. This entry is 112 characters.

Note: /output is a mount point in the grader sandbox, so this program
never removes or recreates it — it only creates it if missing
(os.makedirs with exist_ok=True) and overwrites entry.txt inside it.
"""

import io
import os
import sys
from contextlib import redirect_stdout

# The entry itself: exactly one line of Python, no trailing newline
# inside the string (the file gets one trailing newline on write).
# Gate (verified 2026-12-06, local run): 112 chars, 1 line, UTF-8,
# compiles, executes, prints 7 bars matching the data exactly.
ENTRY = (
    "print('\\n'.join(f'{d:>3} {\"█\"*v}'for d,v in"
    "{'Mon':4,'Tue':9,'Wed':6,'Thu':11,'Fri':7,'Sat':13,'Sun':5}.items()))"
)

# The data the entry charts, kept here so the self-check below can
# confirm the printed bars match the numbers, bar for bar.
EXPECTED_BARS = {
    "Mon": 4,
    "Tue": 9,
    "Wed": 6,
    "Thu": 11,
    "Fri": 7,
    "Sat": 13,
    "Sun": 5,
}


def verify_entry(entry: str) -> str:
    """Prove the entry is valid, runnable, and does what it claims.

    Returns the captured stdout of running the entry.
    Raises AssertionError on any mismatch.
    """
    # 1. One line only, no hidden newlines.
    assert "\n" not in entry, "entry must be a single line"
    assert entry.strip(), "entry must not be blank"

    # 2. It must be valid Python syntax.
    compile(entry, "<entry>", "exec")

    # 3. It must run, with no imports and no network, and print a
    #    7-line bar chart whose bar lengths match the data exactly.
    captured = io.StringIO()
    with redirect_stdout(captured):
        exec(compile(entry, "<entry>", "exec"), {"__builtins__": __builtins__})
    output = captured.getvalue()

    lines = output.rstrip("\n").split("\n")
    assert len(lines) == len(EXPECTED_BARS), (
        f"expected {len(EXPECTED_BARS)} chart lines, got {len(lines)}"
    )
    for line, (day, count) in zip(lines, EXPECTED_BARS.items()):
        label, _, bar = line.partition(" ")
        assert label == day, f"bad label {label!r}, expected {day!r}"
        assert bar == "█" * count, (
            f"bar for {day} is {len(bar)} blocks, expected {count}"
        )
    return output


def main() -> int:
    output = verify_entry(ENTRY)

    # Gate check: 1-500 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 500, f"entry is {len(ENTRY)} chars, gate is 1-500"
    assert ENTRY.strip(), "entry must not be only whitespace"

    # Never rmtree /output: in the grader it is a mount point, so
    # removing it fails. Just make sure it exists and overwrite the file.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")

    print(f"entry ({len(ENTRY)} chars) verified and written to /output/entry.txt")
    print("--- entry output when run ---")
    print(output, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
