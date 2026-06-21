# string-utils

A small Python library with utility functions for common string operations.

## Functions

- `capitalize_words(text)` — capitalises the first letter of each word
- `truncate(text, max_length, suffix)` — shortens a string with an optional suffix
- `count_vowels(text)` — counts vowels in a string

## Usage

```python
from string_utils import capitalize_words, truncate, count_vowels

capitalize_words("hello world")   # "Hello World"
truncate("long text here", 9)     # "long t..."
count_vowels("Claude")            # 3
```
