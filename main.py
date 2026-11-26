"""What the Elevator Would Say.

Writes the funniest thing an elevator would say if it could talk,
in the elevator's own voice, to /output/entry.txt.
"""

import os

LINE = "You pressed all fourteen buttons. Brilliant. Now we stop at every floor, and I'm taking the stairs next time."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
