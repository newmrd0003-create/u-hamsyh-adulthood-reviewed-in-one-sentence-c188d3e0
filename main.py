"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes a single original one-sentence product review of being an adult
(no trailing newline) to $MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only.
"""

import os

LINE = "One star: my salary arrives, waves at the bills, and leaves before I even get to say hello."


def main():
    # Guard: the entry must stay one sentence, at most 25 words,
    # 1-160 chars, plain text on a single line.
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be a single line")
    if len(LINE) > 160:
        raise ValueError("LINE must be at most 160 characters")
    if len(LINE.split()) > 25:
        raise ValueError("LINE must be at most 25 words")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/tmp"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
