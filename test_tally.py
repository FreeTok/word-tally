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
