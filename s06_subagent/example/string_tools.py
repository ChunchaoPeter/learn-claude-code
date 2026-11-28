"""
string_tools.py
~~~~~~~~~~~~~~~
Utility functions for common string transformations.
"""

import re


def slugify(text: str) -> str:
    """
    Convert a string into a URL-friendly slug.

    The transformation pipeline:
      1. Lowercase  – normalise case.
      2. Replace spaces / special characters with hyphens.
      3. Remove every character that is not alphanumeric or a hyphen.
      4. Collapse runs of multiple consecutive hyphens into a single one.
      5. Strip leading and trailing hyphens.

    Args:
        text: The input string to slugify.

    Returns:
        A clean, hyphen-separated slug string.

    Examples:
        >>> slugify("Hello, World!")
        'hello-world'
        >>> slugify("  Python is  GREAT!!! ")
        'python-is-great'
        >>> slugify("café & résumé")
        'caf-r-sum'
        >>> slugify("---multiple---hyphens---")
        'multiple-hyphens'
    """
    # Step 1: Lowercase the entire string
    slug = text.lower()

    # Step 2: Replace spaces and common special characters with hyphens
    slug = re.sub(r"[\s\-_/\\&@#$%^*()+=\[\]{}|<>,.;:!?'\"~`]+", "-", slug)

    # Step 3: Remove any remaining characters that are not alphanumeric or hyphens
    slug = re.sub(r"[^a-z0-9\-]", "", slug)

    # Step 4: Collapse multiple consecutive hyphens into a single hyphen
    slug = re.sub(r"-{2,}", "-", slug)

    # Step 5: Strip leading and trailing hyphens
    slug = slug.strip("-")

    return slug


# ---------------------------------------------------------------------------
# Quick smoke-test – run this file directly to verify behaviour
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    test_cases = [
        ("Hello, World!", "hello-world"),
        ("  Python is  GREAT!!! ", "python-is-great"),
        ("café & résumé", "caf-rsum"),
        ("---multiple---hyphens---", "multiple-hyphens"),
        ("Under_score and spaces", "under-score-and-spaces"),
        ("ALL CAPS STRING", "all-caps-string"),
        ("already-a-slug", "already-a-slug"),
        ("", ""),
        ("123 Numbers 456", "123-numbers-456"),
        ("C++ is #1!", "c-is-1"),
    ]

    all_passed = True
    for text, expected in test_cases:
        result = slugify(text)
        status = "PASS" if result == expected else "FAIL"
        if status == "FAIL":
            all_passed = False
        print(f"[{status}] slugify({text!r})")
        if status == "FAIL":
            print(f"       expected : {expected!r}")
            print(f"       got      : {result!r}")

    print()
    print("All tests passed!" if all_passed else "Some tests FAILED.")
