"""2018 Day 1: Chronal Calibration - somma delle variazioni di frequenza."""
from itertools import cycle

from aoc import read_input


def parse(text):
    return [int(value) for value in text.replace(",", " ").split()]


def part1(changes):
    return sum(changes)


def part2(changes):
    """Ripete la lista finché una frequenza compare per la seconda volta."""
    frequency = 0
    seen = {frequency}
    for change in cycle(changes):
        frequency += change
        if frequency in seen:
            return frequency
        seen.add(frequency)


if __name__ == "__main__":
    assert part1(parse("+1, +1, +1")) == 3
    assert part1(parse("+1, +1, -2")) == 0
    assert part1(parse("-1, -2, -3")) == -6
    assert part2(parse("+1, -2, +3, +1")) == 2
    assert part2(parse("+1, -1")) == 0
    assert part2(parse("+3, +3, +4, -2, -4")) == 10
    assert part2(parse("-6, +3, +8, +5, -6")) == 5
    assert part2(parse("+7, +7, -2, -7, -4")) == 14
    data = parse(read_input(1, 2018))
    print("part1:", part1(data))
    print("part2:", part2(data))
