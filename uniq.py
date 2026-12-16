import argparse
import sys
from collections import Counter


def unique(lines, ignore_case=False):
    seen = set()
    for line in lines:
        key = line.casefold() if ignore_case else line
        if key not in seen:
            seen.add(key)
            yield line


def counted(lines, ignore_case=False):
    counts = Counter()
    first = {}
    for line in lines:
        key = line.casefold() if ignore_case else line
        first.setdefault(key, line)
        counts[key] += 1
    for key, count in counts.items():
        yield f"{count} {first[key]}"


def main():
    parser = argparse.ArgumentParser(description="Remove duplicate lines.")
    parser.add_argument("-i", "--ignore-case", action="store_true")
    parser.add_argument("-c", "--count", action="store_true")
    args = parser.parse_args()
    lines = (line.rstrip("\n") for line in sys.stdin)
    process = counted if args.count else unique
    for line in process(lines, args.ignore_case):
        print(line)


if __name__ == "__main__":
    main()
