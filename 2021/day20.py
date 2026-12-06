"""2021 Day 20: Trench Map - automa cellulare su immagine infinita.

L'immagine è infinita: fuori dalla zona nota tutti i pixel hanno lo stesso valore
(lo "sfondo"). Ad ogni passo lo sfondo diventa algorithm[0] se era spento, oppure
algorithm[511] se era acceso. Nell'input reale algorithm[0] è '#' e lo sfondo
lampeggia, per questo va tenuto esplicitamente.
"""
from aoc import read_input

EXAMPLE = """..#.#..#####.#.#.#.###.##.....###.##.#..###.####..#####..#....#..#..##..##
#..######.###...####..#..#####..##..#.#####...##.#.#..#.##..#.#......#.###
.######.###.####...#.##.##..#..#..#####.....#.#....###..#.##......#.....#.
.#..#..##..#...##.######.####.####.#.#...#.......#..#.#.#...####.##.#.....
.#..#...##.#.##..#...##.#.##..###.#......#.#.......#.#.#.####.###.##...#..
...####.#..#..#.##.#....##..#.####....##...##..#...#......#.#.......#.....
..##..####..#...#.#.#...##..#.#..###..#####........#..####......#..#

#..#.
#....
##..#
..#..
..###
"""


def parse(text):
    algorithm_block, image_block = text.strip().split("\n\n")
    algorithm = [ch == "#" for ch in algorithm_block.replace("\n", "")]
    lit = {
        (r, c)
        for r, line in enumerate(image_block.splitlines())
        for c, ch in enumerate(line)
        if ch == "#"
    }
    rows = len(image_block.splitlines())
    cols = len(image_block.splitlines()[0])
    return algorithm, lit, (0, rows, 0, cols)


def enhance(algorithm, lit, bounds, background):
    """Un passo di miglioramento. bounds = (r_min, r_max, c_min, c_max) esclusi i massimi:
    fuori da bounds ogni pixel vale `background`. La zona nota cresce di 1 per lato."""
    r_min, r_max, c_min, c_max = bounds

    def is_lit(r, c):
        if r_min <= r < r_max and c_min <= c < c_max:
            return (r, c) in lit
        return background

    new_lit = set()
    for r in range(r_min - 1, r_max + 1):
        for c in range(c_min - 1, c_max + 1):
            index = 0
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    index = index * 2 + is_lit(r + dr, c + dc)
            if algorithm[index]:
                new_lit.add((r, c))
    new_background = algorithm[511] if background else algorithm[0]
    return new_lit, (r_min - 1, r_max + 1, c_min - 1, c_max + 1), new_background


def count_lit_after(data, steps):
    algorithm, lit, bounds = data
    background = False
    for _ in range(steps):
        lit, bounds, background = enhance(algorithm, lit, bounds, background)
    assert not background, "con lo sfondo acceso i pixel accesi sarebbero infiniti"
    return len(lit)


def part1(data):
    return count_lit_after(data, 2)


def part2(data):
    return count_lit_after(data, 50)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 35
    assert part2(parse(EXAMPLE)) == 3351
    data = parse(read_input(20, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
