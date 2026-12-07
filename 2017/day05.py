"""2017 Day 5: A Maze of Twisty Trampolines, All Alike - salti con offset che si modificano."""
from aoc import read_input

EXAMPLE = "0\n3\n0\n1\n-3\n"


def parse(text):
    return [int(line) for line in text.split()]


def count_steps(offsets, update_offset):
    """Conta i salti necessari per uscire dalla lista.
    Dopo ogni salto l'offset appena usato diventa update_offset(offset)."""
    offsets = list(offsets)  # copia: la lista viene modificata
    position = 0
    steps = 0
    while 0 <= position < len(offsets):
        jump = offsets[position]
        offsets[position] = update_offset(jump)
        position += jump
        steps += 1
    return steps


def part1(offsets):
    return count_steps(offsets, lambda jump: jump + 1)


def part2(offsets):
    return count_steps(offsets, lambda jump: jump - 1 if jump >= 3 else jump + 1)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 5
    assert part2(parse(EXAMPLE)) == 10
    data = parse(read_input(5, 2017))
    print("part1:", part1(data))
    print("part2:", part2(data))
