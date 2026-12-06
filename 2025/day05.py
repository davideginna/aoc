"""Day 5: Cafeteria - ID freschi se contenuti in almeno un intervallo."""
from aoc import read_input

EXAMPLE = "3-5\n10-14\n16-20\n12-18\n\n1\n5\n8\n11\n17\n32\n"


def parse(text):
    ranges_block, ids_block = text.strip().split("\n\n")
    ranges = [tuple(map(int, line.split("-"))) for line in ranges_block.splitlines()]
    ids = [int(line) for line in ids_block.splitlines()]
    return ranges, ids


def part1(data):
    ranges, ids = data
    return sum(any(low <= i <= high for low, high in ranges) for i in ids)


def merge_ranges(ranges):
    """Unisce gli intervalli sovrapposti o adiacenti (estremi inclusi)."""
    merged = []
    for low, high in sorted(ranges):
        if merged and low <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], high)
        else:
            merged.append([low, high])
    return merged


def part2(data):
    ranges, _ = data
    return sum(high - low + 1 for low, high in merge_ranges(ranges))


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 3
    assert part2(parse(EXAMPLE)) == 14
    print("part1:", part1(parse(read_input(5, 2025))))
    print("part2:", part2(parse(read_input(5, 2025))))
