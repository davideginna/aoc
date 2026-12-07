"""2017 Day 21: Fractal Art - ingrandire una griglia sostituendo blocchi 2x2 / 3x3 con regole."""
from aoc import read_input

EXAMPLE = """../.# => ##./#../...
.#./..#/### => #..#/..../..../#..#
"""

START = (".#.", "..#", "###")


def rotate(block):
    """Ruota di 90 gradi in senso orario un blocco (tupla di righe)."""
    return tuple("".join(row) for row in zip(*reversed(block)))


def flip(block):
    return tuple(row[::-1] for row in block)


def variants(block):
    """Le 8 simmetrie del quadrato: 4 rotazioni, con e senza riflessione."""
    result = []
    for candidate in (block, flip(block)):
        for _ in range(4):
            result.append(candidate)
            candidate = rotate(candidate)
    return result


def parse(text):
    """Dizionario blocco -> blocco ingrandito, già esteso a tutte le rotazioni/riflessioni
    così che la ricerca diventi un semplice accesso al dizionario."""
    rules = {}
    for line in text.strip().splitlines():
        pattern, result = line.split(" => ")
        for variant in variants(tuple(pattern.split("/"))):
            rules[variant] = tuple(result.split("/"))
    return rules


def enhance(grid, rules):
    """Divide la griglia in blocchi 2x2 (se la dimensione è pari) o 3x3 e li sostituisce."""
    size = len(grid)
    block_size = 2 if size % 2 == 0 else 3
    new_rows = []
    for top in range(0, size, block_size):
        enhanced_blocks = [
            rules[tuple(row[left:left + block_size] for row in grid[top:top + block_size])]
            for left in range(0, size, block_size)
        ]
        # unisce riga per riga i blocchi ingranditi affiancati
        for row_parts in zip(*enhanced_blocks):
            new_rows.append("".join(row_parts))
    return tuple(new_rows)


def lit_after(rules, iterations):
    grid = START
    for _ in range(iterations):
        grid = enhance(grid, rules)
    return sum(row.count("#") for row in grid)


def part1(rules, iterations=5):
    return lit_after(rules, iterations)


def part2(rules):
    return lit_after(rules, 18)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE), iterations=2) == 12
    data = parse(read_input(21, 2017))
    print("part1:", part1(data))
    print("part2:", part2(data))
