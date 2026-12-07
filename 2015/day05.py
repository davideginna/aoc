"""2015 Day 5: Doesn't He Have Intern-Elves For This? - stringhe "nice" secondo regole testuali."""
from aoc import read_input

VOWELS = "aeiou"
FORBIDDEN_PAIRS = ("ab", "cd", "pq", "xy")


def parse(text):
    return text.split()


def is_nice(word):
    """Almeno tre vocali, almeno una lettera doppia consecutiva, nessuna coppia vietata."""
    has_three_vowels = sum(char in VOWELS for char in word) >= 3
    has_double_letter = any(a == b for a, b in zip(word, word[1:]))
    has_forbidden_pair = any(pair in word for pair in FORBIDDEN_PAIRS)
    return has_three_vowels and has_double_letter and not has_forbidden_pair


def has_repeated_pair(word):
    """Una coppia di lettere compare due volte senza sovrapporsi (es. "xyxy", non "aaa")."""
    return any(word[i:i + 2] in word[i + 2:] for i in range(len(word) - 1))


def has_letter_sandwich(word):
    """Una lettera si ripete con esattamente una lettera in mezzo (es. "xyx")."""
    return any(a == c for a, c in zip(word, word[2:]))


def is_nice_v2(word):
    return has_repeated_pair(word) and has_letter_sandwich(word)


def part1(words):
    return sum(is_nice(word) for word in words)


def part2(words):
    return sum(is_nice_v2(word) for word in words)


if __name__ == "__main__":
    assert is_nice("ugknbfddgicrmopn")
    assert is_nice("aaa")
    assert not is_nice("jchzalrnumimnmhp")
    assert not is_nice("haegwjzuvuyypxyu")
    assert not is_nice("dvszwmarrgswjxmb")
    assert is_nice_v2("qjhvhtzxzqqjkmpb")
    assert is_nice_v2("xxyxx")
    assert not is_nice_v2("uurcxstgmygtbstg")
    assert not is_nice_v2("ieodomkazucvgmuy")
    assert not has_repeated_pair("aaa")
    data = parse(read_input(5, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
