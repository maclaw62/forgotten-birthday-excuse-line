"""Forgotten birthday: celebrated so hard in my head last Tuesday
that I assumed you had felt it.
"""

import os

LINE = (
    "I didn't forget your birthday; I celebrated it so hard in my "
    "head last Tuesday that I assumed you'd felt it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)  # one line, well under the 200-character limit


if __name__ == "__main__":
    main()
