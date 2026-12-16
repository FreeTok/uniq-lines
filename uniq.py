import argparse
import sys


def unique(lines, ignore_case=False):
    seen = set()
    for line in lines:
        key = line.casefold() if ignore_case else line
        if key not in seen:
            seen.add(key)
            yield line


def main():
    parser = argparse.ArgumentParser(description="Remove duplicate lines.")
    parser.add_argument("-i", "--ignore-case", action="store_true")
    args = parser.parse_args()
    lines = (line.rstrip("\n") for line in sys.stdin)
    for line in unique(lines, args.ignore_case):
        print(line)


if __name__ == "__main__":
    main()
