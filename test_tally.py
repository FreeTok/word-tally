import subprocess
import sys
import unittest

from tally import count_words


class WordCountTests(unittest.TestCase):
    def test_punctuation(self):
        self.assertEqual(count_words(["cat, dog. cat!"]), {"cat": 2, "dog": 1})

    def test_case_sensitive(self):
        self.assertEqual(count_words(["A a"]), {"A": 1, "a": 1})

    def test_ignore_case(self):
        self.assertEqual(count_words(["Tea", "tea"], ignore_case=True), {"tea": 2})

    def test_empty_input(self):
        self.assertEqual(count_words([]), {})


class LimitTests(unittest.TestCase):
    def run_cli(self, limit):
        return subprocess.run(
            [sys.executable, "tally.py", "-n", limit],
            input="cat dog dog", text=True, capture_output=True
        )

    def test_top_word(self):
        result = self.run_cli("1")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "dog\t2\n")

    def test_zero_limit(self):
        self.assertEqual(self.run_cli("0").returncode, 2)

    def test_negative_limit(self):
        self.assertEqual(self.run_cli("-1").returncode, 2)
