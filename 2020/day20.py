"""2020 Day 20: Jurassic Jigsaw - ricomporre un'immagine da tessere ruotate/specchiate.

Ipotesi sull'input (vera per gli input del puzzle, non garantita esplicitamente dal testo):
ogni bordo combacia con al più un'altra tessera, quindi gli abbinamenti sono univoci e
l'immagine si può ricostruire in modo greedy senza backtracking.
"""
from collections import defaultdict
from math import isqrt, prod

from aoc import read_input

EXAMPLE = """Tile 2311:
..##.#..#.
##..#.....
#...##..#.
####.#...#
##.##.###.
##...#.###
.#.#.#..##
..#....#..
###...#.#.
..###..###

Tile 1951:
#.##...##.
#.####...#
.....#..##
#...######
.##.#....#
.###.#####
###.##.##.
.###....#.
..#.#..#.#
#...##.#..

Tile 1171:
####...##.
#..##.#..#
##.#..#.#.
.###.####.
..###.####
.##....##.
.#...####.
#.##.####.
####..#...
.....##...

Tile 1427:
###.##.#..
.#..#.##..
.#.##.#..#
#.#.#.##.#
....#...##
...##..##.
...#.#####
.#.####.#.
..#..###.#
..##.#..#.

Tile 1489:
##.#.#....
..##...#..
.##..##...
..#...#...
#####...#.
#..#.#.#.#
...#.#.#..
##.#...##.
..##.##.##
###.##.#..

Tile 2473:
#....####.
#..#.##...
#.##..#...
######.#.#
.#...#.#.#
.#########
.###.#..#.
########.#
##...##.#.
..###.#.#.

Tile 2971:
..#.#....#
#...###...
#.#.###...
##.##..#..
.#####..##
.#..####.#
#..#.#..#.
..####.###
..#.#.###.
...#.#.#.#

Tile 2729:
...#.#.#.#
####.#....
..#.#.....
....#..#.#
.##..##.#.
.#.####...
####.#.#..
##.####...
##..#.##..
#.##...##.

Tile 3079:
#.#.#####.
.#..######
..#.......
######....
####.#..#.
.#...#.##.
#.#####.##
..#.###...
..#.......
..#.###...
"""


# --- Lettura ----------------------------------------------------------------

def parse(text):
    """Dizionario id tessera -> griglia (lista di stringhe)."""
    tiles = {}
    for block in text.strip().split("\n\n"):
        header, *rows = block.splitlines()
        tile_id = int(header.removeprefix("Tile ").removesuffix(":"))
        tiles[tile_id] = rows
    return tiles


# --- Trasformazioni di una griglia -------------------------------------------

def rotate_clockwise(grid):
    return ["".join(column) for column in zip(*reversed(grid))]


def flip_horizontal(grid):
    return [row[::-1] for row in grid]


def orientations(grid):
    """Le 8 disposizioni possibili: 4 rotazioni, con e senza specchiatura."""
    result = []
    for start in (grid, flip_horizontal(grid)):
        current = start
        for _ in range(4):
            result.append(current)
            current = rotate_clockwise(current)
    return result


# --- Bordi ---------------------------------------------------------------------

def top(grid):
    return grid[0]


def bottom(grid):
    return grid[-1]


def left(grid):
    return "".join(row[0] for row in grid)


def right(grid):
    return "".join(row[-1] for row in grid)


def borders(grid):
    return [top(grid), right(grid), bottom(grid), left(grid)]


def canonical(border):
    """Stessa chiave per un bordo e per il suo rovescio (la tessera può essere specchiata)."""
    return min(border, border[::-1])


def tiles_by_border(tiles):
    """Bordo canonico -> id delle tessere che lo possiedono."""
    index = defaultdict(list)
    for tile_id, grid in tiles.items():
        for border in borders(grid):
            index[canonical(border)].append(tile_id)
    return index


def is_outer_border(border, index):
    """Un bordo è esterno se nessun'altra tessera lo condivide."""
    return len(index[canonical(border)]) == 1


def find_corners(tiles, index):
    """Gli angoli sono le tessere con esattamente due bordi esterni."""
    return [
        tile_id
        for tile_id, grid in tiles.items()
        if sum(is_outer_border(b, index) for b in borders(grid)) == 2
    ]


# --- Ricomposizione --------------------------------------------------------

def orient_top_left_corner(grid, index):
    """Ruota un angolo in modo che i suoi bordi esterni siano in alto e a sinistra."""
    return next(
        candidate
        for candidate in orientations(grid)
        if is_outer_border(top(candidate), index) and is_outer_border(left(candidate), index)
    )


def find_neighbor(tiles, index, placed_id, edge, edge_of_candidate):
    """Trova la tessera (diversa da placed_id) e l'orientamento il cui bordo
    `edge_of_candidate` coincide esattamente con `edge`."""
    neighbor_id = next(t for t in index[canonical(edge)] if t != placed_id)
    grid = next(g for g in orientations(tiles[neighbor_id]) if edge_of_candidate(g) == edge)
    return neighbor_id, grid


def assemble(tiles):
    """Restituisce la matrice quadrata delle tessere orientate, riga per riga.

    Si parte da un angolo in alto a sinistra; la prima tessera di ogni riga si aggancia
    sotto quella della riga precedente, le altre a destra della tessera precedente.
    """
    index = tiles_by_border(tiles)
    side = isqrt(len(tiles))
    corner_id = find_corners(tiles, index)[0]
    layout = [[(corner_id, orient_top_left_corner(tiles[corner_id], index))]]
    for r in range(side):
        if r > 0:
            above_id, above_grid = layout[r - 1][0]
            layout.append([find_neighbor(tiles, index, above_id, bottom(above_grid), top)])
        for _ in range(1, side):
            left_id, left_grid = layout[r][-1]
            layout[r].append(find_neighbor(tiles, index, left_id, right(left_grid), left))
    return [[grid for _, grid in row] for row in layout]


def strip_border(grid):
    return [row[1:-1] for row in grid[1:-1]]


def build_image(tiles):
    """Unisce le tessere ricomposte togliendo a ciascuna il bordo."""
    image = []
    for tile_row in assemble(tiles):
        stripped = [strip_border(grid) for grid in tile_row]
        for lines in zip(*stripped):
            image.append("".join(lines))
    return image


# --- Mostri marini ------------------------------------------------------------

SEA_MONSTER = [
    "                  # ",
    "#    ##    ##    ###",
    " #  #  #  #  #  #   ",
]

MONSTER_OFFSETS = [
    (r, c) for r, line in enumerate(SEA_MONSTER) for c, ch in enumerate(line) if ch == "#"
]


def monster_cells(image):
    """Celle dell'immagine coperte da almeno un mostro (immagine già orientata)."""
    height, width = len(image), len(image[0])
    monster_height, monster_width = len(SEA_MONSTER), len(SEA_MONSTER[0])
    covered = set()
    for r in range(height - monster_height + 1):
        for c in range(width - monster_width + 1):
            cells = [(r + dr, c + dc) for dr, dc in MONSTER_OFFSETS]
            if all(image[y][x] == "#" for y, x in cells):
                covered.update(cells)
    return covered


def part1(tiles):
    return prod(find_corners(tiles, tiles_by_border(tiles)))


def part2(tiles):
    """Cerca i mostri in tutte le 8 disposizioni; per ipotesi compaiono in una sola."""
    image = build_image(tiles)
    total_rough = sum(row.count("#") for row in image)
    for candidate in orientations(image):
        covered = monster_cells(candidate)
        if covered:
            return total_rough - len(covered)
    raise ValueError("nessun mostro trovato")


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 20899048083289
    assert part2(parse(EXAMPLE)) == 273
    data = parse(read_input(20, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
