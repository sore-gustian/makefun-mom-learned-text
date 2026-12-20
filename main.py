"""Answer Your Mother.

Draft thinking: a new texter who has just discovered emphasis will use
all of it at once. The claps between words turn a simple complaint into
a performance, and then, unbothered, she carries straight on to dinner.
"""

import os

ENTRY = (
    "HI IT'S MOM. WHY *clap* IS *clap* NOBODY *clap* ANSWERING *clap* "
    "THEIR *clap* MOTHER?? Dinner Sunday."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, "the brief caps the text at 120 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
