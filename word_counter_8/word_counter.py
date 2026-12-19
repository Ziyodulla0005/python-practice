import re
from collections import Counter


def count_words(text):
    return len(re.findall(r"\w+", text))


def count_characters(text, include_spaces=True):
    if include_spaces:
        return len(text)
    return len(text.replace(" ", ""))


def word_frequencies(text):
    words = re.findall(r"\w+", text.lower())
    return Counter(words)


def most_common_words(text, limit=3):
    return word_frequencies(text).most_common(limit)


def longest_word(text):
    words = re.findall(r"\w+", text)
    return max(words, key=len) if words else ""


if __name__ == "__main__":
    print(count_words("the quick brown fox"))
