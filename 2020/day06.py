"""2020 Day 6: Custom Customs - risposte "sì" per gruppo di passeggeri."""
from aoc import read_input

EXAMPLE = "abc\n\na\nb\nc\n\nab\nac\n\na\na\na\na\n\nb\n"


def parse(text):
    """Ogni gruppo diventa una lista di insiemi (le domande a cui ogni persona ha risposto sì)."""
    return [[set(person) for person in block.split()] for block in text.strip().split("\n\n")]


def part1(groups):
    """Domande a cui ha risposto sì almeno una persona del gruppo."""
    return sum(len(set.union(*group)) for group in groups)


def part2(groups):
    """Domande a cui hanno risposto sì tutte le persone del gruppo."""
    return sum(len(set.intersection(*group)) for group in groups)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 11
    assert part2(parse(EXAMPLE)) == 6
    data = parse(read_input(6, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
