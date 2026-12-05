"""Write the four-line game pitch for The Hundred-Play Pitch Jam.

Writes exactly one file, entry.txt, into the directory named by the
MAKEFUN_OUTPUT_DIR environment variable (default /output). It writes
nothing to the current working directory.
"""

import os

PITCH = """The Yesterday Switchboard
You run a switchboard for callers from other years, and every answer you give rewrites someone's past \u2014 including your own.
The phone rings: a caller from 1974 begs you to stop her younger self boarding the midnight train, and you have ten seconds to pick one of three reply cards before the line dies.
Every run deals a fresh queue of callers, dilemmas and eras from a daily seed; your answers echo into later calls, new cards unlock as paradoxes pile up, and one wrong word can strand you in a year that never was.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
