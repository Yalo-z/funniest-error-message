"""Funniest Error Message for Real Life Wins.

Writes a single-sentence error message about an everyday human problem,
complete with a realistic error code, to /output/entry.txt.

The grader runs this as `python3 -P -s /bot/main.py` with an empty writable
/output (or $MAKEFUN_OUTPUT_DIR). It writes exactly one sentence, UTF-8,
no trailing newline, so the file holds 120 characters (1-180 required)
and 20 words (at most 25 required).

Entry in one line: after five snoozes, the alarm resigns and the bed gets
promoted to manager.
"""

import os

SENTENCE = (
    "Error 0xSNOOZE_LIMIT: snooze pressed 5 times, so your alarm has "
    "resigned and your bed has been promoted to your manager."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
