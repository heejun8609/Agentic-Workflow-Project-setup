from collections import Counter


def count_words(text):
    return len(text.split())


def count_lines(text):
    return len(text.splitlines())


def top_words(text, n=3):
    words = [w.strip(".,!?").lower() for w in text.split()]
    return Counter(w for w in words if w).most_common(n)
