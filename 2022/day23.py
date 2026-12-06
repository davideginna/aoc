"""2022 Day 23: Unstable Diffusion - elfi che si sparpagliano su una griglia infinita."""
from collections import Counter

from aoc import read_input

EXAMPLE = """....#..
..###.#
#...#.#
.#...##
#.###..
##.#.##
.#..#..
"""

# Per ogni direzione proposta: (spostamento, le tre celle da controllare libere).
# Coordinate (riga, colonna); N = riga - 1.
N, S, W, E = (-1, 0), (1, 0), (0, -1), (0, 1)
NW, NE, SW, SE = (-1, -1), (-1, 1), (1, -1), (1, 1)
PROPOSALS = [
    (N, (N, NE, NW)),
    (S, (S, SE, SW)),
    (W, (W, NW, SW)),
    (E, (E, NE, SE)),
]
ALL_NEIGHBOURS = [N, S, W, E, NW, NE, SW, SE]


def parse(text):
    return {
        (row, col)
        for row, line in enumerate(text.split())
        for col, ch in enumerate(line)
        if ch == "#"
    }


def shifted(position, offset):
    return position[0] + offset[0], position[1] + offset[1]


def propose(elves, elf, round_number):
    """Cella proposta dall'elfo, oppure None se resta fermo."""
    if all(shifted(elf, offset) not in elves for offset in ALL_NEIGHBOURS):
        return None
    for i in range(len(PROPOSALS)):
        move, checks = PROPOSALS[(round_number + i) % len(PROPOSALS)]
        if all(shifted(elf, offset) not in elves for offset in checks):
            return shifted(elf, move)
    return None


def play_round(elves, round_number):
    """Restituisce (nuove posizioni, True se almeno un elfo si è mosso)."""
    proposals = {}
    for elf in elves:
        target = propose(elves, elf, round_number)
        if target is not None:
            proposals[elf] = target
    target_counts = Counter(proposals.values())
    new_elves = set()
    moved = False
    for elf in elves:
        target = proposals.get(elf)
        if target is not None and target_counts[target] == 1:
            new_elves.add(target)
            moved = True
        else:
            new_elves.add(elf)
    return new_elves, moved


def empty_tiles(elves):
    rows = [row for row, _ in elves]
    cols = [col for _, col in elves]
    return (max(rows) - min(rows) + 1) * (max(cols) - min(cols) + 1) - len(elves)


def part1(elves):
    for round_number in range(10):
        elves, _ = play_round(elves, round_number)
    return empty_tiles(elves)


def part2(elves):
    round_number = 0
    while True:
        elves, moved = play_round(elves, round_number)
        round_number += 1
        if not moved:
            return round_number


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 110
    assert part2(parse(EXAMPLE)) == 20
    data = parse(read_input(23, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
