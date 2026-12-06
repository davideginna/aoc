"""2024 Day 11: Plutonian Pebbles - pietre che si trasformano a ogni battito di ciglia."""
from collections import Counter

from aoc import read_input

EXAMPLE = "125 17\n"


def parse(text):
    return list(map(int, text.split()))


def transform(stone):
    """Applica le regole a una pietra e restituisce le pietre risultanti."""
    if stone == 0:
        return [1]
    digits = str(stone)
    if len(digits) % 2 == 0:
        half = len(digits) // 2
        return [int(digits[:half]), int(digits[half:])]
    return [stone * 2024]


def count_after_blinks(stones, blinks):
    """L'ordine delle pietre non conta e i valori si ripetono molto:
    basta contare quante pietre hanno ciascun valore."""
    counts = Counter(stones)
    for _ in range(blinks):
        new_counts = Counter()
        for stone, amount in counts.items():
            for new_stone in transform(stone):
                new_counts[new_stone] += amount
        counts = new_counts
    return sum(counts.values())


def part1(stones):
    return count_after_blinks(stones, 25)


def part2(stones):
    return count_after_blinks(stones, 75)


if __name__ == "__main__":
    assert count_after_blinks(parse(EXAMPLE), 6) == 22
    assert part1(parse(EXAMPLE)) == 55312
    data = parse(read_input(11, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
