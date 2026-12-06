"""2020 Day 9: Encoding Error - numeri che non sono somma di due tra i precedenti."""
from itertools import combinations

from aoc import read_input

EXAMPLE = "35\n20\n15\n25\n47\n40\n62\n55\n65\n95\n102\n117\n150\n182\n127\n219\n299\n277\n309\n576\n"


def parse(text):
    return [int(line) for line in text.split()]


def is_sum_of_two(target, candidates):
    return any(a + b == target for a, b in combinations(candidates, 2) if a != b)


def first_invalid(numbers, preamble):
    """Primo numero che non è somma di due numeri distinti tra i `preamble` precedenti."""
    for i in range(preamble, len(numbers)):
        if not is_sum_of_two(numbers[i], numbers[i - preamble:i]):
            return numbers[i]
    raise ValueError("nessun numero non valido")


def part1(numbers, preamble=25):
    return first_invalid(numbers, preamble)


def contiguous_range_summing_to(numbers, target):
    """Primo intervallo contiguo di almeno due numeri con somma `target`.
    Ricerca esaustiva O(n^2) con somma progressiva: con ~1000 numeri è immediata."""
    for start in range(len(numbers)):
        total = numbers[start]
        for end in range(start + 1, len(numbers)):
            total += numbers[end]
            if total == target:
                return numbers[start:end + 1]
    raise ValueError("nessun intervallo trovato")


def part2(numbers, preamble=25):
    block = contiguous_range_summing_to(numbers, first_invalid(numbers, preamble))
    return min(block) + max(block)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE), preamble=5) == 127
    assert part2(parse(EXAMPLE), preamble=5) == 62
    data = parse(read_input(9, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
