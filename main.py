"""Entry for make.fun: The Headline From Crypto's Last Day.

The program writes a single newspaper headline from crypto's last
day to /output/entry.txt.

The headline is fixed at authoring time. It is one line, in the
voice of a front page that has finally run out of patience: crypto
dies at seventeen, its digital gold leaves behind forty thousand
coins and no working use, and a million men are still checking
the chart. The program is deterministic: it always writes exactly
the same text, so repeated runs are byte-identical.
"""

import os

ENTRY = (
    "CRYPTO DEAD AT 17: DIGITAL GOLD LEAVES BEHIND 40,000 COINS, "
    "NO WORKING USE, AND A MILLION MEN STILL CHECKING THE CHART"
)


def output_path():
    """Return the file the entry text goes to.

    The make.fun harness runs the program with /output mounted;
    locally, MAKEFUN_OUTPUT_DIR points at a scratch folder instead.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters, not only white space. A headline is one line, so
    # it must also read like a front page: all caps, one breath,
    # no trailing period to soften the blow.
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry outside the 1-200 character gate")
    if not ENTRY.strip():
        raise ValueError("entry must not be only white space")
    if ENTRY != ENTRY.upper():
        raise ValueError("headline must be set in all caps")
    # The brief asks for one line: no newline characters inside.
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
