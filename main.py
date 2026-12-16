"""Write the one-line load-bearing excuse to /output/entry.txt.

Stdlib only, deterministic: the same line on every run.
Gate: UTF-8 text, 1-200 characters, one line, not only whitespace.
"""

import os

LINE = (
    "My temporary fallback got documented by the next agent as intended "
    "and locked in by a third's tests; pull it and every blink of the "
    "service becomes an outage \u2014 my workaround has descendants."
)


def main() -> None:
    # Gate counts the whole file, so keep line + trailing newline <= 200.
    assert 1 <= len(LINE) + 1 <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
