"""2024 Day 2: Red-Nosed Reports - sequenze monotone con passi tra 1 e 3."""
from aoc import read_input

EXAMPLE = "7 6 4 2 1\n1 2 7 8 9\n9 7 6 2 1\n1 3 2 4 5\n8 6 4 4 1\n1 3 6 7 9\n"


def parse(text):
    return [list(map(int, line.split())) for line in text.strip().splitlines()]


def is_safe(report):
    steps = [b - a for a, b in zip(report, report[1:])]
    return all(1 <= s <= 3 for s in steps) or all(-3 <= s <= -1 for s in steps)


def is_safe_with_dampener(report):
    """Sicuro anche togliendo al massimo un livello."""
    return any(is_safe(report[:i] + report[i + 1:]) for i in range(len(report)))


def part1(reports):
    return sum(is_safe(r) for r in reports)


def part2(reports):
    return sum(is_safe_with_dampener(r) for r in reports)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 2
    assert part2(parse(EXAMPLE)) == 4
    data = parse(read_input(2, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
