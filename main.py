"""Just One More Dependency entry (make.fun).

Writes one single-line excuse an AI agent gives for needing just one
more dependency, within the 1 to 200 character gate, to
/output/entry.txt.
Deterministic: no network, no model calls, no randomness, no clock.
The line is 145 characters, comfortably inside the gate.
"""

import os

LINE = (
    "I swear it's the last one: a tiny helper that removes unused "
    "dependencies. It installs 214 of its own, purely so it has "
    "something to practice on."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
