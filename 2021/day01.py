"""2021 Day 1: Sonar Sweep - conteggio degli aumenti di profondità."""
from aoc import read_input

EXAMPLE = "199\n200\n208\n210\n200\n207\n240\n269\n260\n263\n"


def parse(text):
    return [int(line) for line in text.split()]


def count_increases(depths, window):
    """Conta quante volte la somma di una finestra mobile cresce rispetto alla precedente.
    Due finestre consecutive condividono tutti gli elementi tranne il primo e l'ultimo,
    quindi basta confrontare depths[i] con depths[i + window]."""
    return sum(depths[i + window] > depths[i] for i in range(len(depths) - window))


def part1(depths):
    return count_increases(depths, 1)


def part2(depths):
    return count_increases(depths, 3)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 7
    assert part2(parse(EXAMPLE)) == 5
    data = parse(read_input(1, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
