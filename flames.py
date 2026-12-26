"""FLAMES game logic, with no GUI so it can be tested.

FLAMES = Friends, Love, Affection, Marriage, Enemy, Siblings.
1. Cross out the letters the two names share (one for one).
2. Count the letters left over.
3. Go round the word FLAMES by that count, crossing out where you land,
   until one word is left.
"""
from collections import Counter

RESULTS = ["Friends", "Love", "Affection", "Marriage", "Enemy", "Siblings"]


def clean_name(name):
    """Lower-case letters only, so spaces, dots and digits don't count."""
    return [ch for ch in name.lower() if ch.isalpha()]


def leftover_count(name1, name2):
    """How many letters are left after crossing out the shared ones."""
    a, b = Counter(clean_name(name1)), Counter(clean_name(name2))
    return sum(((a - b) + (b - a)).values())


def flames(name1, name2):
    """Return the FLAMES word for two names.

    Raises ValueError if either name has no letters.
    """
    if not clean_name(name1) or not clean_name(name2):
        raise ValueError("Please type both names.")
    count = leftover_count(name1, name2)
    words = list(RESULTS)
    index = 0
    while len(words) > 1:
        index = (index + count - 1) % len(words)
        words.pop(index)
        if index == len(words):
            index = 0
    return words[0]
