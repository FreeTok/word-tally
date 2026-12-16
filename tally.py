import re
import sys
from collections import Counter


def count_words(lines):
    return Counter(word for line in lines for word in re.findall(r"\w+", line))


if __name__ == "__main__":
    for word, count in count_words(sys.stdin).most_common():
        print(word, count)
