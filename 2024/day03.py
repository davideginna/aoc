"""2024 Day 3: Mull It Over - istruzioni mul(a,b) in memoria corrotta."""
import re

from aoc import read_input

EXAMPLE1 = "xmul(2,4)%&mul[3,7]!@^do_not_mul(5,5)+mul(32,64]then(mul(11,8)mul(8,5))"
EXAMPLE2 = "xmul(2,4)&mul[3,7]!^don't()_mul(5,5)+mul(32,64](mul(11,8)undo()?mul(8,5))"

INSTRUCTION = re.compile(r"mul\((\d{1,3}),(\d{1,3})\)|do\(\)|don't\(\)")


def part1(memory):
    return sum(int(a) * int(b) for a, b in re.findall(r"mul\((\d{1,3}),(\d{1,3})\)", memory))


def part2(memory):
    """do() e don't() abilitano/disabilitano le mul successive."""
    enabled, total = True, 0
    for match in INSTRUCTION.finditer(memory):
        if match.group(0) == "do()":
            enabled = True
        elif match.group(0) == "don't()":
            enabled = False
        elif enabled:
            total += int(match.group(1)) * int(match.group(2))
    return total


if __name__ == "__main__":
    assert part1(EXAMPLE1) == 161
    assert part2(EXAMPLE2) == 48
    data = read_input(3, 2024)
    print("part1:", part1(data))
    print("part2:", part2(data))
