"""Utility functions for common string operations."""


def capitalize_words(text):
    """Capitalise the first letter of each word in a string.

    Args:
        text: The input srting to process.

    Returns:
        A new string with each word capitalised.

    Example:
        >>> capitalize_words("hello world")
        'Hello World'
    """
    return text.title()


def truncate(text, max_length, suffix="..."):
    """Shorten a string to max_length characters.

    If the string is longer than max_length, it is truncated and
    the suffix is appended. The total lenght including the suffix
    will not exceed max_length.

    Args:
        text: The input string to truncate.
        max_length: Maximum allowed lenght of the result.
        suffix: String appended when truncation occurs (default "...").

    Returns:
        The original string if short enough, otherwise a truncated version.
    """
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)] + suffix


def count_vowels(text):
    """Count the number of vowells in a string (case-insensitive).

    Args:
        text: The input string.

    Returns:
        Integer count of vowels found.
    """
    return sum(1 for ch in text.lower() if ch in "aeiou")
