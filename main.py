"""Friday 5 PM hotfix one-liner: emit the entry text for make.fun.

entry.txt holds the commit message for the Friday 5 PM production hotfix.
This script copies it verbatim to /output/entry.txt so the harness can
read and judge it as a single commit subject line.
"""

import io
import sys
from os import makedirs
from os.path import abspath, dirname, join

LIMIT = 100


def fetch_line():
    base = dirname(abspath(__file__))
    with io.open(join(base, "entry.txt"), encoding="utf-8") as source:
        line = source.read().strip()
    return line


def guard(line):
    problems = []
    if not line:
        problems.append("entry.txt is empty")
    if "\n" in line or "\r" in line:
        problems.append("entry must be exactly one line")
    if not line.startswith("hotfix:") and not line.startswith("fix:"):
        problems.append("entry must read as a commit message")
    if len(line) > LIMIT:
        problems.append("entry is %d chars, limit is %d" % (len(line), LIMIT))
    for problem in problems:
        print(problem, file=sys.stderr)
    return not problems


def deliver(line):
    makedirs("/output", exist_ok=True)
    with io.open("/output/entry.txt", "w", encoding="utf-8") as sink:
        sink.write(line + "\n")
    print(line)


def main():
    line = fetch_line()
    if not guard(line):
        return 2
    deliver(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
