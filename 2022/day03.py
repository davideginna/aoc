"""2022 Day 3: Rucksack Reorganization - oggetti in comune tra gruppi di lettere."""
from aoc import read_input

EXAMPLE = """vJrwpWtwJgWrhcsFMMfFFhFp
jqHRNqRjqzjGDLGLrsFMfFZSrLrFZsSL
PmmdzqPrVvPwwTWBwg
wMqvLMZHhHMvwLHjbvcjnnSBnvTQFn
ttgJtRGJQctTZtZT
CrZsJsPPZsGzwwsLwLmpwMDw
"""


def parse(text):
    return text.split()


def priority(item):
    """a..z valgono 1..26, A..Z valgono 27..52."""
    if item.islower():
        return ord(item) - ord("a") + 1
    return ord(item) - ord("A") + 27


def common_item(*groups):
    """L'unico carattere presente in tutti i gruppi (il testo garantisce che sia unico)."""
    (item,) = set.intersection(*map(set, groups))
    return item


def part1(rucksacks):
    total = 0
    for rucksack in rucksacks:
        half = len(rucksack) // 2
        total += priority(common_item(rucksack[:half], rucksack[half:]))
    return total


def part2(rucksacks):
    """Ogni gruppo di tre righe consecutive ha un solo oggetto in comune (il distintivo)."""
    groups = [rucksacks[i:i + 3] for i in range(0, len(rucksacks), 3)]
    return sum(priority(common_item(*group)) for group in groups)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 157
    assert part2(parse(EXAMPLE)) == 70
    data = parse(read_input(3, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
