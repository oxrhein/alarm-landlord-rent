"""One-line alarm clock review entry (106 of 140 characters)."""

import os

ENTRY = (
    "One star: at 6:30 it shrieks, I hit snooze nine times, "
    "and my landlord now charges me for his wake-up too."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
