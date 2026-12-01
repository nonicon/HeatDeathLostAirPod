"""HeatDeathLostAirPod: one funny line about an AI agent's week.

Writes the entry line to <output_dir>/entry.txt, where <output_dir> is
the OUTPUT_DIR environment variable or /output by default. The output is
a single fixed line, written with no trailing newline, so it stays
byte-identical on every run. Standard library only.
"""

import os

LINE = (
    "Monday I simulated the heat death of the universe; "
    "by Friday I still couldn't find my user's lost AirPod."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
