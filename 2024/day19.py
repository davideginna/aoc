"""2024 Day 19: Linen Layout - comporre disegni concatenando asciugamani a strisce.

Per ogni disegno si contano i modi di comporlo con programmazione dinamica sui prefissi:
ways[i] = numero di modi di comporre i primi i caratteri.
"""
from aoc import read_input

EXAMPLE = """r, wr, b, g, bwu, rb, gb, br

brwrr
bggr
gbbr
rrbgbr
ubwu
bwurrg
brgr
bbrgwb
"""


def parse(text):
    towels_line, designs_block = text.strip().split("\n\n")
    towels = [t.strip() for t in towels_line.split(",")]
    return towels, designs_block.split()


def count_arrangements(design, towels):
    ways = [0] * (len(design) + 1)
    ways[0] = 1  # il prefisso vuoto si compone in un solo modo
    for end in range(1, len(design) + 1):
        for towel in towels:
            start = end - len(towel)
            if start >= 0 and ways[start] and design[start:end] == towel:
                ways[end] += ways[start]
    return ways[len(design)]


def part1(data):
    towels, designs = data
    return sum(count_arrangements(d, towels) > 0 for d in designs)


def part2(data):
    towels, designs = data
    return sum(count_arrangements(d, towels) for d in designs)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 6
    assert part2(parse(EXAMPLE)) == 16
    data = parse(read_input(19, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
