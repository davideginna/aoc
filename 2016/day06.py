"""2016 Day 6: Signals and Noise - carattere più frequente per colonna."""
from collections import Counter

from aoc import read_input

EXAMPLE = """eedadn
drvtee
eandsr
raavrd
atevrs
tsrnev
sdttsa
rasrtv
nssdts
ntnada
svetve
tesnvt
vntsnd
vrdear
dvrsen
enarar
"""


def parse(text):
    return text.split()


def column_counts(messages):
    """Un Counter dei caratteri per ciascuna colonna."""
    return [Counter(column) for column in zip(*messages)]


def part1(messages):
    return "".join(counts.most_common(1)[0][0] for counts in column_counts(messages))


def part2(messages):
    """Il carattere meno frequente di ogni colonna."""
    return "".join(counts.most_common()[-1][0] for counts in column_counts(messages))


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == "easter"
    assert part2(parse(EXAMPLE)) == "advent"
    data = parse(read_input(6, 2016))
    print("part1:", part1(data))
    print("part2:", part2(data))
