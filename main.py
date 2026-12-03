"""One-Line Office Joke Laugh-Off entry.

Writes a single original one-line joke about office life to
``$MAKEFUN_OUTPUT_DIR/entry.txt``.

Standard library only. Deterministic: the same fixed text is written on
every run, so two runs produce byte-identical output.
"""

import os

JOKE = (
    "Our meeting room is named after Dave, who quit in 2019 \u2014 "
    "it's the only meeting he's ever attended on time."
)


def main() -> None:
    """Write the joke to the output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
