"""2023 Day 10: Pipe Maze - anello di tubi che parte da S e area racchiusa."""
from aoc import read_input

DAY = 10
EXAMPLE_SIMPLE = """-L|F7
7S-7|
L|7||
-L-J|
L|-JF
"""
EXAMPLE_COMPLEX = """7-F7-
.FJ|7
SJLL7
|F--J
LJ.LJ
"""
EXAMPLE_ENCLOSED_4 = """...........
.S-------7.
.|F-----7|.
.||.....||.
.||.....||.
.|L-7.F-J|.
.|..|.|..|.
.L--J.L--J.
...........
"""
EXAMPLE_SQUEEZE_4 = """..........
.S------7.
.|F----7|.
.||....||.
.||....||.
.|L-7F-J|.
.|..||..|.
.L--JL--J.
..........
"""
EXAMPLE_ENCLOSED_8 = """.F----7F7F7F7F-7....
.|F--7||||||||FJ....
.||.FJ||||||||L7....
FJL7L7LJLJ||LJ.L-7..
L--J.L7...LJS7F-7L7.
....F-J..F7FJ|L7L7L7
....L7.F7||L7|.L7L7|
.....|FJLJ|FJ|F7|.LJ
....FJL-7.||.||||...
....L---J.LJ.LJLJ...
"""
EXAMPLE_ENCLOSED_10 = """FF7FSF7F7F7F7F7F---7
L|LJ||||||||||||F--J
FL-7LJLJ||||||LJL-77
F--JF--7||LJLJ7F7FJ-
L---JF-JLJ.||-FJLJJ7
|F|F-JF---7F7-L7L|7|
|FFJF7L7F-JF7|JL---7
7-L-JL7||F7|L7F-7F7|
L.L7LFJ|||||FJL7||LJ
L7JLJL-JLJLJL--JLJ.L
"""

NORTH, SOUTH, WEST, EAST = (-1, 0), (1, 0), (0, -1), (0, 1)
PIPE_CONNECTIONS = {
    "|": (NORTH, SOUTH),
    "-": (WEST, EAST),
    "L": (NORTH, EAST),
    "J": (NORTH, WEST),
    "7": (SOUTH, WEST),
    "F": (SOUTH, EAST),
}


def parse(text):
    """Restituisce (dizionario posizione -> carattere, posizione di S)."""
    grid = {(r, c): ch for r, line in enumerate(text.split()) for c, ch in enumerate(line)}
    start = next(position for position, ch in grid.items() if ch == "S")
    return grid, start


def step(position, direction):
    return position[0] + direction[0], position[1] + direction[1]


def opposite(direction):
    return -direction[0], -direction[1]


def start_directions(grid, start):
    """Direzioni da S verso i vicini che hanno un tubo collegato a S."""
    directions = []
    for direction in (NORTH, SOUTH, WEST, EAST):
        neighbour = grid.get(step(start, direction), ".")
        if opposite(direction) in PIPE_CONNECTIONS.get(neighbour, ()):
            directions.append(direction)
    return directions


def find_loop(grid, start):
    """Percorre l'anello partendo da S e restituisce le celle in ordine di percorrenza.
    Si assume (come garantito dal testo) che S abbia esattamente due tubi collegati."""
    direction = start_directions(grid, start)[0]
    loop = [start]
    position = step(start, direction)
    while position != start:
        loop.append(position)
        first, second = PIPE_CONNECTIONS[grid[position]]
        # si prosegue dal lato opposto a quello da cui si è entrati
        direction = second if first == opposite(direction) else first
        position = step(position, direction)
    return loop


def part1(data):
    """Il punto più lontano lungo l'anello è a metà della sua lunghezza."""
    return len(find_loop(*data)) // 2


def part2(data):
    """Celle racchiuse dall'anello, senza flood fill.
    L'anello è un poligono con vertici nei centri delle celle: la formula dell'area di Gauss
    (shoelace) ne dà l'area A, e il teorema di Pick (A = I + B/2 - 1, con B = celle dell'anello
    sul bordo) dà il numero di punti interni I = A - B/2 + 1, cioè le celle racchiuse."""
    loop = find_loop(*data)
    doubled_area = 0
    for (r1, c1), (r2, c2) in zip(loop, loop[1:] + loop[:1]):
        doubled_area += r1 * c2 - r2 * c1
    area = abs(doubled_area) // 2
    return area - len(loop) // 2 + 1


if __name__ == "__main__":
    assert part1(parse(EXAMPLE_SIMPLE)) == 4
    assert part1(parse(EXAMPLE_COMPLEX)) == 8
    assert part2(parse(EXAMPLE_ENCLOSED_4)) == 4
    assert part2(parse(EXAMPLE_SQUEEZE_4)) == 4
    assert part2(parse(EXAMPLE_ENCLOSED_8)) == 8
    assert part2(parse(EXAMPLE_ENCLOSED_10)) == 10
    data = parse(read_input(DAY, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
