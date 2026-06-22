"""Unit tests for the string_utils module."""

import unittest

from string_utils import capitalize_words, count_vowels, truncate


class CapitalizeWordsTests(unittest.TestCase):
    def test_capitalizes_each_word(self):
        self.assertEqual(capitalize_words("hello world"), "Hello World")

    def test_empty_string(self):
        self.assertEqual(capitalize_words(""), "")

    def test_already_capitalized(self):
        self.assertEqual(capitalize_words("Hello World"), "Hello World")


class TruncateTests(unittest.TestCase):
    def test_returns_original_when_short_enough(self):
        self.assertEqual(truncate("short", 10), "short")

    def test_truncates_with_default_suffix(self):
        self.assertEqual(truncate("long text here", 9), "long t...")

    def test_result_does_not_exceed_max_length(self):
        result = truncate("long text here", 9)
        self.assertLessEqual(len(result), 9)

    def test_custom_suffix(self):
        self.assertEqual(truncate("long text here", 6, suffix="…"), "long …")


class CountVowelsTests(unittest.TestCase):
    def test_counts_vowels_case_insensitively(self):
        self.assertEqual(count_vowels("Claude"), 3)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("rhythm"), 0)

    def test_empty_string(self):
        self.assertEqual(count_vowels(""), 0)


if __name__ == "__main__":
    unittest.main()
