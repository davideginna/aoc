"""2022 Day 13: Distress Signal - confronto di pacchetti annidati (liste e interi)."""
import functools
import json

from aoc import read_input

EXAMPLE = """[1,1,3,1,1]
[1,1,5,1,1]

[[1],[2,3,4]]
[[1],4]

[9]
[[8,7,6]]

[[4,4],4,4]
[[4,4],4,4,4]

[7,7,7,7]
[7,7,7]

[]
[3]

[[[]]]
[[]]

[1,[2,[3,[4,[5,6,7]]]],8,9]
[1,[2,[3,[4,[5,6,0]]]],8,9]
"""


def parse(text):
    """Lista di coppie di pacchetti (i pacchetti sono JSON validi)."""
    return [tuple(json.loads(line) for line in block.splitlines())
            for block in text.strip().split("\n\n")]


def compare(left, right):
    """Restituisce <0 se left viene prima, >0 se dopo, 0 se indistinguibili."""
    if isinstance(left, int) and isinstance(right, int):
        return left - right
    if isinstance(left, int):
        left = [left]
    if isinstance(right, int):
        right = [right]
    for a, b in zip(left, right):
        result = compare(a, b)
        if result != 0:
            return result
    return len(left) - len(right)


def part1(pairs):
    return sum(index for index, (left, right) in enumerate(pairs, 1) if compare(left, right) < 0)


DIVIDERS = ([[2]], [[6]])


def part2(pairs):
    packets = [packet for pair in pairs for packet in pair] + list(DIVIDERS)
    packets.sort(key=functools.cmp_to_key(compare))
    return (packets.index(DIVIDERS[0]) + 1) * (packets.index(DIVIDERS[1]) + 1)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 13
    assert part2(parse(EXAMPLE)) == 140
    data = parse(read_input(13, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
