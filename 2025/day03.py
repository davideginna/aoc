"""Day 3: Lobby - massimo numero formabile scegliendo cifre in ordine."""
from aoc import read_input

EXAMPLE = "987654321111111\n811111111111119\n234234234234278\n818181911112111\n"


def parse(text):
    return text.split()


def max_joltage(bank, count):
    """Greedy: per ogni posizione prende la cifra più alta lasciando
    abbastanza cifre a destra per completare il numero."""
    digits, start = [], 0
    for remaining in range(count, 0, -1):
        window = bank[start:len(bank) - remaining + 1]
        best = max(window)
        start += window.index(best) + 1
        digits.append(best)
    return int("".join(digits))


def part1(banks):
    return sum(max_joltage(bank, 2) for bank in banks)


def part2(banks):
    return sum(max_joltage(bank, 12) for bank in banks)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 357
    assert part2(parse(EXAMPLE)) == 3121910778619
    print("part1:", part1(parse(read_input(3, 2025))))
    print("part2:", part2(parse(read_input(3, 2025))))
