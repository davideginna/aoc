"""2024 Day 4: Ceres Search - ricerca di XMAS e di X-MAS in una griglia di lettere."""
from aoc import read_input

EXAMPLE = """MMMSXXMASM
MSAMXMSMSA
AMXSXMAAMM
MSAMASMSMX
XMASAMXAMM
XXAMMXXAMA
SMSMSASXSS
SAXAMASAAA
MAMMMXMMMM
MXMXAXMASX
"""

DIRECTIONS = [(dr, dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if (dr, dc) != (0, 0)]


def parse(text):
    """Griglia come dizionario (riga, colonna) -> lettera: fuori griglia vale ''."""
    return {(r, c): ch for r, line in enumerate(text.split()) for c, ch in enumerate(line)}


def part1(grid):
    word = "XMAS"
    return sum(
        all(grid.get((r + dr * i, c + dc * i), "") == word[i] for i in range(len(word)))
        for (r, c) in grid
        for dr, dc in DIRECTIONS
    )


def part2(grid):
    """Una 'A' al centro con MAS su entrambe le diagonali (in qualsiasi verso)."""
    count = 0
    for (r, c), ch in grid.items():
        if ch != "A":
            continue
        diagonal1 = grid.get((r - 1, c - 1), "") + grid.get((r + 1, c + 1), "")
        diagonal2 = grid.get((r - 1, c + 1), "") + grid.get((r + 1, c - 1), "")
        if {diagonal1, diagonal2} <= {"MS", "SM"}:
            count += 1
    return count


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 18
    assert part2(parse(EXAMPLE)) == 9
    data = parse(read_input(4, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
