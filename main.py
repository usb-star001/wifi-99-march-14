"""Wi-Fi drops at 99%: the router's one-line excuse.

Writes the excuse to /output/entry.txt (UTF-8, one line, <=180 chars).
"""

import os

LINE = (
    "You set my password to your ex's birthday, so at 99% "
    "I sent her the last 1%: 'March 14. He never changed it.'"
)


def main() -> None:
    # Gate guard: one line, UTF-8, 1-180 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 180, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
