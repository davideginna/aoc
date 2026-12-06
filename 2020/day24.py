"""2020 Day 24: Lobby Layout - piastrelle esagonali e automa cellulare.

Coordinate assiali (q, r) per la griglia esagonale: ogni direzione è uno spostamento fisso.
"""
import re
from collections import Counter

from aoc import read_input

EXAMPLE = """sesenwnenenewseeswwswswwnenewsewsw
neeenesenwnwwswnenewnwwsewnenwseswesw
seswneswswsenwwnwse
nwnwneseeswswnenewneswwnewseswneseene
swweswneswnenwsewnwneneseenw
eesenwseswswnenwswnwnwsewwnwsene
sewnenenenesenwsewnenwwwse
wenwwweseeeweswwwnwwe
wsweesenenewnwwnwsenewsenwwsesesenwne
neeswseenwwswnwswswnw
nenwswwsewswnenenewsenwsenwnesesenew
enewnwewneswsewnwswenweswnenwsenwsw
sweneswneswneneenwnewenewwneswswnese
swwesenesewenwneswnwwneseswwne
enesenwswwswneneswsenwnewswseenwsese
wnwnesenesenenwwnenwsewesewsesesew
nenewswnwewswnenesenwnesewesw
eneswnwswnwsenenwnwnwwseeswneewsenese
neswnwewnwnwseenwseesewsenwsweewe
wseweeenwnesenwwwswnew
"""

DIRECTIONS = {
    "e": (1, 0),
    "w": (-1, 0),
    "ne": (1, -1),
    "nw": (0, -1),
    "se": (0, 1),
    "sw": (-1, 1),
}


def parse(text):
    """Ogni riga diventa la lista dei passi (e, se, sw, w, nw, ne)."""
    return [re.findall(r"e|w|ne|nw|se|sw", line) for line in text.split()]


def walk(steps):
    q = r = 0
    for step in steps:
        dq, dr = DIRECTIONS[step]
        q, r = q + dq, r + dr
    return q, r


def initial_black_tiles(paths):
    """Ogni percorso gira la piastrella di arrivo: nere sono quelle girate un numero dispari di volte."""
    black = set()
    for steps in paths:
        black ^= {walk(steps)}
    return black


def part1(paths):
    return len(initial_black_tiles(paths))



def next_day(black):
    """Una nera resta nera con 1 o 2 vicine nere; una bianca diventa nera con esattamente 2."""
    neighbor_counts = Counter(
        (q + dq, r + dr) for q, r in black for dq, dr in DIRECTIONS.values()
    )
    return {
        tile
        for tile, count in neighbor_counts.items()
        if count == 2 or (count == 1 and tile in black)
    }


def part2(paths, days=100):
    black = initial_black_tiles(paths)
    for _ in range(days):
        black = next_day(black)
    return len(black)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 10
    assert part2(parse(EXAMPLE)) == 2208
    data = parse(read_input(24, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
