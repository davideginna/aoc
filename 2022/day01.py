"""2022 Day 1: Calorie Counting - calorie totali trasportate da ogni elfo."""
from aoc import read_input

EXAMPLE = "1000\n2000\n3000\n\n4000\n\n5000\n6000\n\n7000\n8000\n9000\n\n10000\n"


def parse(text):
    """Una lista di totali: un blocco separato da riga vuota per ogni elfo."""
    return [sum(map(int, block.split())) for block in text.strip().split("\n\n")]


def part1(totals):
    return max(totals)


def part2(totals):
    """Somma dei tre totali più alti."""
    return sum(sorted(totals, reverse=True)[:3])


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 24000
    assert part2(parse(EXAMPLE)) == 45000
    data = parse(read_input(1, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
