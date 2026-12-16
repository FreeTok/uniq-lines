import sys


def unique(lines):
    seen = set()
    for line in lines:
        if line not in seen:
            seen.add(line)
            yield line


if __name__ == "__main__":
    for line in unique(line.rstrip("\n") for line in sys.stdin):
        print(line)
