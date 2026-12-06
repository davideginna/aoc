"""2021 Day 3: Binary Diagnostic - bit più e meno comuni per colonna."""
from aoc import read_input

EXAMPLE = """00100
11110
10110
10111
10101
01111
00111
11100
10000
11001
00010
01010
"""


def parse(text):
    return text.split()


def most_common_bit(numbers, position):
    """Bit più comune nella colonna indicata; in caso di parità vince "1"."""
    ones = sum(number[position] == "1" for number in numbers)
    return "1" if ones * 2 >= len(numbers) else "0"


def part1(numbers):
    width = len(numbers[0])
    gamma = "".join(most_common_bit(numbers, i) for i in range(width))
    epsilon = "".join("1" if bit == "0" else "0" for bit in gamma)
    return int(gamma, 2) * int(epsilon, 2)


def filter_rating(numbers, keep_most_common):
    """Filtra colonna per colonna finché resta un solo numero.
    Con keep_most_common=False si tiene il bit meno comune (a parità, "0")."""
    candidates = list(numbers)
    position = 0
    while len(candidates) > 1:
        wanted = most_common_bit(candidates, position)
        if not keep_most_common:
            wanted = "0" if wanted == "1" else "1"
        candidates = [n for n in candidates if n[position] == wanted]
        position += 1
    return int(candidates[0], 2)


def part2(numbers):
    oxygen = filter_rating(numbers, keep_most_common=True)
    co2 = filter_rating(numbers, keep_most_common=False)
    return oxygen * co2


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 198
    assert part2(parse(EXAMPLE)) == 230
    data = parse(read_input(3, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
