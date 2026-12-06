"""2021 Day 6: Lanternfish - crescita esponenziale della popolazione."""
from aoc import read_input

EXAMPLE = "3,4,3,1,2\n"


def parse(text):
    return [int(n) for n in text.strip().split(",")]


def simulate(timers, days):
    """Non si simula ogni pesce (sarebbero miliardi): si conta quanti pesci hanno
    ciascun valore del timer (0..8) e si fa scorrere il contatore ogni giorno."""
    counts = [0] * 9
    for timer in timers:
        counts[timer] += 1
    for _ in range(days):
        spawning = counts[0]
        counts = counts[1:] + [spawning]  # i nuovi pesci partono da 8
        counts[6] += spawning  # i genitori ripartono da 6
    return sum(counts)


def part1(timers):
    return simulate(timers, 80)


def part2(timers):
    return simulate(timers, 256)


if __name__ == "__main__":
    assert simulate(parse(EXAMPLE), 18) == 26
    assert part1(parse(EXAMPLE)) == 5934
    assert part2(parse(EXAMPLE)) == 26984457539
    data = parse(read_input(6, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
