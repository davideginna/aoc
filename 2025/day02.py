"""Day 2: Gift Shop - ID formati da una sequenza di cifre ripetuta."""
from aoc import read_input

EXAMPLE = ("11-22,95-115,998-1012,1188511880-1188511890,222220-222224,"
           "1698522-1698528,446443-446449,38593856-38593862,565653-565659,"
           "824824821-824824827,2121212118-2121212124")


def parse(text):
    ranges = []
    for item in text.strip().split(","):
        if item:
            low, high = item.split("-")
            ranges.append((int(low), int(high)))
    return ranges


def is_repeated_twice(number):
    s = str(number)
    half = len(s) // 2
    return len(s) % 2 == 0 and s[:half] == s[half:]


def is_repeated_at_least_twice(number):
    s = str(number)
    for size in range(1, len(s) // 2 + 1):
        if len(s) % size == 0 and s[:size] * (len(s) // size) == s:
            return True
    return False


def part1(ranges):
    # Gli intervalli sono piccoli abbastanza da enumerarli direttamente.
    return sum(n for low, high in ranges for n in range(low, high + 1) if is_repeated_twice(n))


def part2(ranges):
    return sum(n for low, high in ranges for n in range(low, high + 1) if is_repeated_at_least_twice(n))


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 1227775554
    assert part2(parse(EXAMPLE)) == 4174379265
    print("part1:", part1(parse(read_input(2, 2025))))
    print("part2:", part2(parse(read_input(2, 2025))))
