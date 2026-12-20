"""Answer Your Mother.

Revision: ALL-CAPS fragments, one tech confusion, a named recipient and
a sign-off, because a real first text tries to be a letter, a shout and
a phone call at the same time. The claps stay; Sarah and Sunday 6 make
it a scene instead of a slogan.
"""

import os

ENTRY = (
    "HI IT'S MOM. WHY *clap* IS *clap* NOBODY *clap* ANSWERING?? IS "
    "THIS THING RECORDING? DINNER SUNDAY 6, SARAH. LOVE, MOM"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, "the brief caps the text at 120 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
