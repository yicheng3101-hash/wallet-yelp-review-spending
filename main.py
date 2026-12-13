"""Write the wallet's one-line Yelp review to /output/entry.txt."""

import os

LINE = (
    "\u2605\u2605\u2606\u2606\u2606 $14.99/month for meditation since March, "
    "then a $119 weighted blanket at 2 a.m. to calm down. "
    "I'm the only thing here getting lighter."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # World-readable so the grader (a different uid) can read the entry.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
