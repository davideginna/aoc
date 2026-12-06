"""2024 Day 15: Warehouse Woes - robot che spinge casse in un magazzino.

Parte 2: le casse sono larghe due celle ("[]"). In verticale una cassa può spingerne
due, quindi le casse coinvolte si raccolgono con una visita in ampiezza: se una di
esse urta un muro non si muove nulla, altrimenti si spostano tutte insieme.
"""
from aoc import read_input

SMALL_EXAMPLE = """########
#..O.O.#
##@.O..#
#...O..#
#.#.O..#
#...O..#
#......#
########

<^^>>>vv<v>>v<<
"""

LARGE_EXAMPLE = """##########
#..O..O.O#
#......O.#
#.OO..O.O#
#..O@..O.#
#O#..O...#
#O..O..O.#
#.OO.O.OO#
#....O...#
##########

<vv>^<v^>v>^vv^v>v<>v^v<v<^vv<<<^><<><>>v<vvv<>^v^>^<<<><<v<<<v^vv^v>^
vvv<<^>^v^^><<>>><>^<<><^vv^^<>vvv<>><^^v>^>vv<>v<<<<v<^v>^<^^>>>^<v<v
><>vv>v^v^<>><>>>><^^>vv>v<^^^>>v^v^<^^>v^^>v^<^v>v<>>v^v^<v>v^^<^^vv<
<<v<^>>^^^^>>>v^<>vvv^><v<<<>^^^vv^<vvv>^>v<^^^^v<>^>vvvv><>>v^<<^^^^^
^><^><>>><>^^<<^^v>>><^<v>^<vv>>v>>>^v><>^v><<<<v>>v<v<v>vvv>^<><<>^><
^>><>^v<><^vvv<^^<><v<<<<<><^v<<<><<<^^<v<^^^><^>>^<v^><<<^>>^v<v^v<v^
>^>>^v>vv>^<<^v<>><<><<v<<v><>v<^vv<<<>^^v^>^^>>><<^v>>v^v><^^>>^<>vv^
<><^^>^^^<><vvvvv^v<v<<>^v<v>v<<^><<><<><<<^^<<<^<<>><<><^^^>^^<>^>v<>
^^>vv<^v^v<vv>^<><v<^v>^^^>>>^^vvv^>vvv<>>>^<^>>>>>^<<^v>^vvv<>^<><<v>
v^^>>><<^^<>>^v^<v^vv<>v^<<>^<^v^v><^<<<><<^<v><v<>vv>>v><v^<vv<>v^<<^
"""

DIRECTIONS = {"^": (-1, 0), "v": (1, 0), "<": (0, -1), ">": (0, 1)}


def parse(text):
    """Restituisce (griglia come dict posizione -> carattere, lista delle mosse)."""
    grid_text, moves_text = text.strip().split("\n\n")
    grid = {
        (r, c): ch
        for r, line in enumerate(grid_text.splitlines())
        for c, ch in enumerate(line)
    }
    moves = [DIRECTIONS[ch] for ch in moves_text if ch in DIRECTIONS]
    return grid, moves


def try_push(grid, robot, direction):
    """Prova a spostare il robot (e le casse davanti a lui). Restituisce la nuova posizione."""
    dr, dc = direction
    first = (robot[0] + dr, robot[1] + dc)
    # Cerca la prima cella libera dopo la fila di casse.
    cell = first
    while grid[cell] == "O":
        cell = (cell[0] + dr, cell[1] + dc)
    if grid[cell] == "#":
        return robot
    # Spostare una fila di casse equivale a portare la prima in fondo alla fila.
    grid[cell] = grid[first]
    grid[first] = "@"
    grid[robot] = "."
    return first


def gps_sum(grid, box_char):
    return sum(100 * r + c for (r, c), ch in grid.items() if ch == box_char)


WIDENED_TILES = {"#": "##", "O": "[]", ".": "..", "@": "@."}


def widen(grid):
    """Raddoppia la larghezza della mappa secondo le regole della parte 2."""
    wide = {}
    for (r, c), ch in grid.items():
        left, right = WIDENED_TILES[ch]
        wide[(r, 2 * c)] = left
        wide[(r, 2 * c + 1)] = right
    return wide


def cells_to_push(grid, robot, direction):
    """Celle (robot compreso) che devono spostarsi per eseguire la mossa,
    oppure None se qualcosa urta un muro."""
    dr, dc = direction
    to_push = [robot]
    seen = {robot}
    index = 0
    while index < len(to_push):
        r, c = to_push[index]
        index += 1
        ahead = (r + dr, c + dc)
        tile = grid[ahead]
        if tile == "#":
            return None
        if tile == ".":
            continue
        # Una mezza cassa trascina sempre anche l'altra metà.
        pieces = [ahead]
        if tile == "[":
            pieces.append((ahead[0], ahead[1] + 1))
        elif tile == "]":
            pieces.append((ahead[0], ahead[1] - 1))
        for piece in pieces:
            if piece not in seen:
                seen.add(piece)
                to_push.append(piece)
    return to_push


def move_wide(grid, robot, direction):
    """Esegue una mossa nel magazzino largo. Restituisce la nuova posizione del robot."""
    to_push = cells_to_push(grid, robot, direction)
    if to_push is None:
        return robot
    dr, dc = direction
    moved = {cell: grid[cell] for cell in to_push}
    for cell in to_push:
        grid[cell] = "."
    for (r, c), tile in moved.items():
        grid[(r + dr, c + dc)] = tile
    return (robot[0] + dr, robot[1] + dc)


def part1(data):
    grid, moves = data
    grid = dict(grid)
    robot = next(pos for pos, ch in grid.items() if ch == "@")
    for direction in moves:
        robot = try_push(grid, robot, direction)
    return gps_sum(grid, "O")



def part2(data):
    grid, moves = data
    grid = widen(grid)
    robot = next(pos for pos, ch in grid.items() if ch == "@")
    for direction in moves:
        robot = move_wide(grid, robot, direction)
    return gps_sum(grid, "[")


if __name__ == "__main__":
    assert part1(parse(SMALL_EXAMPLE)) == 2028
    assert part1(parse(LARGE_EXAMPLE)) == 10092
    assert part2(parse(LARGE_EXAMPLE)) == 9021
    data = parse(read_input(15, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
