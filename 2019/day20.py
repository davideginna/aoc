"""2019 Day 20: Donut Maze - labirinto con portali (e, nella parte 2, livelli ricorsivi).

I portali sono coppie di lettere scritte accanto a una casella '.'; due caselle con la stessa
etichetta sono collegate (attraversare il portale costa 1 passo). AA è l'ingresso, ZZ l'uscita.

Parte 2: i portali sul bordo esterno portano al livello superiore (livello - 1), quelli sul
bordo interno al livello inferiore (livello + 1). Al livello 0 i portali esterni sono muri e
AA/ZZ esistono solo al livello 0. BFS sugli stati (casella, livello).
Per evitare una ricerca infinita quando non c'è soluzione, il livello è limitato a
MAX_DEPTH: ipotesi sufficiente per gli input del puzzle (non c'è motivo di scendere più in
profondità del numero di portali).
"""
from collections import deque

from aoc import read_input

EXAMPLE_SIMPLE = """         A
         A
  #######.#########
  #######.........#
  #######.#######.#
  #######.#######.#
  #######.#######.#
  #####  B    ###.#
BC...##  C    ###.#
  ##.##       ###.#
  ##...DE  F  ###.#
  #####    G  ###.#
  #########.#####.#
DE..#######...###.#
  #.#########.###.#
FG..#########.....#
  ###########.#####
             Z
             Z
"""

EXAMPLE_LARGE = """                   A
                   A
  #################.#############
  #.#...#...................#.#.#
  #.#.#.###.###.###.#########.#.#
  #.#.#.......#...#.....#.#.#...#
  #.#########.###.#####.#.#.###.#
  #.............#.#.....#.......#
  ###.###########.###.#####.#.#.#
  #.....#        A   C    #.#.#.#
  #######        S   P    #####.#
  #.#...#                 #......VT
  #.#.#.#                 #.#####
  #...#.#               YN....#.#
  #.###.#                 #####.#
DI....#.#                 #.....#
  #####.#                 #.###.#
ZZ......#               QG....#..AS
  ###.###                 #######
JO..#.#.#                 #.....#
  #.#.#.#                 ###.#.#
  #...#..DI             BU....#..LF
  #####.#                 #.#####
YN......#               VT..#....QG
  #.###.#                 #.###.#
  #.#...#                 #.....#
  ###.###    J L     J    #.#.###
  #.....#    O F     P    #.#...#
  #.###.#####.#.#####.#####.###.#
  #...#.#.#...#.....#.....#.#...#
  #.#####.###.###.#.#.#########.#
  #...#.#.....#...#.#.#.#.....#.#
  #.###.#####.###.###.#.#.#######
  #.#.........#...#.............#
  #########.###.###.#############
           B   J   C
           U   P   P
"""

EXAMPLE_RECURSIVE = """             Z L X W       C
             Z P Q B       K
  ###########.#.#.#.#######.###############
  #...#.......#.#.......#.#.......#.#.#...#
  ###.#.#.#.#.#.#.#.###.#.#.#######.#.#.###
  #.#...#.#.#...#.#.#...#...#...#.#.......#
  #.###.#######.###.###.#.###.###.#.#######
  #...#.......#.#...#...#.............#...#
  #.#########.#######.#.#######.#######.###
  #...#.#    F       R I       Z    #.#.#.#
  #.###.#    D       E C       H    #.#.#.#
  #.#...#                           #...#.#
  #.###.#                           #.###.#
  #.#....OA                       WB..#.#..ZH
  #.###.#                           #.#.#.#
CJ......#                           #.....#
  #######                           #######
  #.#....CK                         #......IC
  #.###.#                           #.###.#
  #.....#                           #...#.#
  ###.###                           #.#.#.#
XF....#.#                         RF..#.#.#
  #####.#                           #######
  #......CJ                       NM..#...#
  ###.#.#                           #.###.#
RE....#.#                           #......RF
  ###.###        X   X       L      #.#.#.#
  #.....#        F   Q       P      #.#.#.#
  ###.###########.###.#######.#########.###
  #.....#...#.....#.......#...#.....#.#...#
  #####.#.###.#######.#######.###.###.#.#.#
  #.......#.......#.#.#.#.#...#...#...#.#.#
  #####.###.#####.#.#.#.#.###.###.#.###.###
  #.......#.....#.#...#...............#...#
  #############.#.#.###.###################
               A O F   N
               A A D   M
"""

DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
MAX_DEPTH = 200


def parse(text):
    """Restituisce (caselle aperte, collegamenti dei portali, ingresso, uscita).

    I collegamenti sono {casella: (casella di arrivo, variazione di livello)}.
    Le righe vengono allineate alla stessa larghezza: gli spazi iniziali contano.
    """
    lines = [line for line in text.split("\n") if line.strip()]
    width = max(len(line) for line in lines)
    grid = [line.ljust(width) for line in lines]
    height = len(grid)

    open_tiles = set()
    labelled_tiles = {}  # etichetta -> lista di (casella, è_esterna)
    for r in range(height):
        for c in range(width):
            if grid[r][c] != ".":
                continue
            open_tiles.add((r, c))
            for dr, dc in DIRECTIONS:
                first = grid[r + dr][c + dc]
                if not first.isupper():
                    continue
                second = grid[r + 2 * dr][c + 2 * dc]
                # Le etichette si leggono dall'alto in basso o da sinistra a destra.
                label = second + first if dr < 0 or dc < 0 else first + second
                is_outer = r == 2 or c == 2 or r == height - 3 or c == width - 3
                labelled_tiles.setdefault(label, []).append(((r, c), is_outer))

    portals = {}
    for label, tiles in labelled_tiles.items():
        if label in ("AA", "ZZ"):
            continue
        (tile_a, a_is_outer), (tile_b, b_is_outer) = tiles
        portals[tile_a] = (tile_b, -1 if a_is_outer else +1)
        portals[tile_b] = (tile_a, -1 if b_is_outer else +1)
    entrance = labelled_tiles["AA"][0][0]
    exit_tile = labelled_tiles["ZZ"][0][0]
    return open_tiles, portals, entrance, exit_tile


def shortest_path(maze, recursive):
    """BFS da AA a ZZ. Se recursive è falso il livello resta sempre 0."""
    open_tiles, portals, entrance, exit_tile = maze
    start = (entrance, 0)
    queue = deque([(start, 0)])
    seen = {start}
    while queue:
        (tile, level), steps = queue.popleft()
        if tile == exit_tile and level == 0:
            return steps
        next_states = []
        r, c = tile
        for dr, dc in DIRECTIONS:
            neighbour = (r + dr, c + dc)
            if neighbour in open_tiles:
                next_states.append((neighbour, level))
        if tile in portals:
            destination, level_change = portals[tile]
            new_level = level + level_change if recursive else level
            if 0 <= new_level <= MAX_DEPTH:
                next_states.append((destination, new_level))
        for state in next_states:
            if state not in seen:
                seen.add(state)
                queue.append((state, steps + 1))
    raise ValueError("nessun percorso da AA a ZZ")


def part1(maze):
    return shortest_path(maze, recursive=False)


def part2(maze):
    return shortest_path(maze, recursive=True)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE_SIMPLE)) == 23
    assert part1(parse(EXAMPLE_LARGE)) == 58
    assert part2(parse(EXAMPLE_SIMPLE)) == 26
    assert part2(parse(EXAMPLE_RECURSIVE)) == 396
    data = parse(read_input(20, 2019))
    print("part1:", part1(data))
    print("part2:", part2(data))
