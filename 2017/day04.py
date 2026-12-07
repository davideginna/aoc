"""2017 Day 4: High-Entropy Passphrases - passphrase senza parole ripetute."""
from aoc import read_input


def parse(text):
    return [line.split() for line in text.strip().splitlines()]


def has_no_duplicates(words):
    return len(set(words)) == len(words)


def part1(passphrases):
    return sum(has_no_duplicates(words) for words in passphrases)


def has_no_anagrams(words):
    """Due parole sono anagrammi se hanno le stesse lettere ordinate."""
    return has_no_duplicates(["".join(sorted(word)) for word in words])


def part2(passphrases):
    return sum(has_no_anagrams(words) for words in passphrases)


if __name__ == "__main__":
    assert part1(parse("aa bb cc dd ee\naa bb cc dd aa\naa bb cc dd aaa\n")) == 2
    example_2 = "abcde fghij\nabcde xyz ecdab\na ab abc abd abf abj\niiii oiii ooii oooi oooo\noiii ioii iioi iiio\n"
    assert part2(parse(example_2)) == 3
    data = parse(read_input(4, 2017))
    print("part1:", part1(data))
    print("part2:", part2(data))
