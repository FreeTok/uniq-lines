import sys


def unique(lines):
    return dict.fromkeys(lines)


if __name__ == "__main__":
    for line in unique(line.rstrip("\n") for line in sys.stdin):
        print(line)
