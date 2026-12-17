import argparse
import re
import sys
from collections import Counter


def count_words(lines, ignore_case=False):
    counts = Counter()
    for line in lines:
        if ignore_case:
            line = line.casefold()
        counts.update(re.findall(r"\w+", line))
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Count word frequencies.")
    parser.add_argument("-i", "--ignore-case", action="store_true")
    parser.add_argument("-n", "--limit", type=int, help="show the top N words")
    args = parser.parse_args()
    if args.limit is not None and args.limit < 1:
        parser.error("limit must be positive")
    counts = count_words(sys.stdin, args.ignore_case)
    for word, count in counts.most_common(args.limit):
        print(word, count, sep="\t")
