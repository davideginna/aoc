"""2026 Day 9: Peaceful Parlor

The input is a grid of traces (| - F 7 L J), obstructions (#) and damaged
traces (.). Every trace connects in exactly two directions, and two adjacent
traces either both connect to each other or neither does.

Each damaged trace starts with all six shapes possible; the candidates are
narrowed by constraint propagation (arc consistency): a shape survives only
if, in every direction, at least one candidate of the neighbour agrees on
whether the two tiles are connected. Obstructions and the board edge accept
no connection. A damaged trace is deduced when one candidate is left.

Part 1: total print time of all known traces (base time * position factor).
Part 2: all traces must form one closed loop; fill every damaged trace and
compute the print time of the whole board (see the notes before LoopBoard).
"""
from aoc import read_input

UP, DOWN, LEFT, RIGHT = (-1, 0), (1, 0), (0, -1), (0, 1)
OPPOSITE = {UP: DOWN, DOWN: UP, LEFT: RIGHT, RIGHT: LEFT}

CONNECTIONS = {
    "|": {UP, DOWN},
    "-": {LEFT, RIGHT},
    "F": {DOWN, RIGHT},
    "7": {DOWN, LEFT},
    "L": {UP, RIGHT},
    "J": {UP, LEFT},
}

BASE_PRINT_TIME = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def deduce(grid: list[str]) -> list[list[str]]:
    """Return the grid with every damaged trace that has a unique shape filled in."""
    height, width = len(grid), len(grid[0])
    # Candidate shapes per trace cell; obstructions are left out of the dict.
    candidates = {}
    for row in range(height):
        for col in range(width):
            tile = grid[row][col]
            if tile == ".":
                candidates[row, col] = set(CONNECTIONS)
            elif tile != "#":
                candidates[row, col] = {tile}

    def neighbour_allows(cell, direction, connected: bool) -> bool:
        """Can the neighbour in `direction` agree that the link is `connected`?"""
        neighbour = (cell[0] + direction[0], cell[1] + direction[1])
        if neighbour not in candidates:  # obstruction or outside the board
            return not connected
        back = OPPOSITE[direction]
        return any((back in CONNECTIONS[shape]) == connected
                   for shape in candidates[neighbour])

    changed = True
    while changed:
        changed = False
        for cell, shapes in candidates.items():
            if len(shapes) == 1:
                continue
            consistent = {
                shape for shape in shapes
                if all(neighbour_allows(cell, d, d in CONNECTIONS[shape]) for d in OPPOSITE)
            }
            if consistent != shapes:
                candidates[cell] = consistent
                changed = True

    result = [list(line) for line in grid]
    for (row, col), shapes in candidates.items():
        if len(shapes) == 1:
            result[row][col] = next(iter(shapes))
    return result


def print_time(grid: list[list[str]]) -> int:
    """Sum of base time * (1 + row + 1000 * col) over the known traces."""
    return sum(
        BASE_PRINT_TIME[tile] * (1 + row + 1000 * col)
        for row, line in enumerate(grid)
        for col, tile in enumerate(line)
        if tile in BASE_PRINT_TIME
    )


def part1(text: str) -> int:
    return print_time(deduce(text.split()))


# --- Part 2: every trace on one closed loop -------------------------------
#
# Part 2 is solved on the links between adjacent trace cells rather than on
# the shapes. Each link is ON, OFF or still unknown. Rules applied until
# nothing changes:
#   - degree: every trace cell has exactly two ON links. With two ON the rest
#     are OFF; if ON + unknown is exactly two, the unknown ones are ON.
#   - no small loops: the ON links form paths. A link joining the two ends of
#     the same path would close a loop that leaves other cells out, so it is
#     OFF (unless it is the very last link, which closes the whole circuit).
# For the examples and the input these two rules alone fix every link, so
# there is no search/backtracking: if links stay unknown, part2 says so.

ON, OFF, UNKNOWN = 1, 0, -1


class Contradiction(Exception):
    """The links cannot form a single loop (inconsistent input)."""


class LoopBoard:
    """Links between adjacent trace cells and what is known about them."""

    def __init__(self, grid: list[str]):
        self.height, self.width = len(grid), len(grid[0])
        self.cells = [(r, c) for r in range(self.height) for c in range(self.width)
                      if grid[r][c] != "#"]
        self.cell_index = {cell: i for i, cell in enumerate(self.cells)}
        # links[k] = (cell a, cell b, direction from a to b); a < b.
        self.links = []
        self.cell_links = [[] for _ in self.cells]  # link ids touching a cell
        for a, (r, c) in enumerate(self.cells):
            for direction in (DOWN, RIGHT):
                b = self.cell_index.get((r + direction[0], c + direction[1]))
                if b is not None:
                    self.cell_links[a].append(len(self.links))
                    self.cell_links[b].append(len(self.links))
                    self.links.append((a, b, direction))
        self.value = [UNKNOWN] * len(self.links)
        # path_end[x] = other end of the ON path ending at cell x
        # (x itself while x has no ON link; meaningless for inner path cells).
        self.path_end = list(range(len(self.cells)))
        self.on_count = 0
        self.pending = list(range(len(self.cells)))  # cells to re-check

        # Undamaged traces fix all their links.
        for a, (r, c) in enumerate(self.cells):
            tile = grid[r][c]
            if tile != ".":
                for link in self.cell_links[a]:
                    self.set_link(link, self.direction_from(a, link) in CONNECTIONS[tile])
                # A border/obstruction side the shape points to is impossible.
                for direction in CONNECTIONS[tile]:
                    if (r + direction[0], c + direction[1]) not in self.cell_index:
                        raise Contradiction

    def direction_from(self, cell: int, link: int):
        a, _, direction = self.links[link]
        return direction if cell == a else OPPOSITE[direction]

    def set_link(self, link: int, on: bool) -> None:
        current = self.value[link]
        if current != UNKNOWN:
            if current != (ON if on else OFF):
                raise Contradiction
            return
        a, b, _ = self.links[link]
        self.value[link] = ON if on else OFF
        self.pending += (a, b)
        if not on:
            return
        self.on_count += 1
        end_a, end_b = self.path_end[a], self.path_end[b]
        if end_a == b:  # a and b were the two ends of one path: loop closed
            if self.on_count != len(self.cells):
                raise Contradiction
            return
        self.path_end[end_a], self.path_end[end_b] = end_b, end_a
        # The link joining the two new ends would close a loop too early.
        # (If a and b were both isolated, the new ends are a and b again and
        # the "closing" link is the one just set: nothing to do.)
        closing = self.link_between(end_a, end_b)
        if closing not in (None, link) and self.on_count + 1 < len(self.cells):
            self.set_link(closing, False)

    def link_between(self, a: int, b: int):
        for link in self.cell_links[a]:
            if b in self.links[link][:2]:
                return link
        return None

    def propagate(self) -> None:
        """Apply the degree rule until no cell changes.

        The no-small-loops rule runs inside set_link, each time a link is ON.
        """
        while self.pending:
            cell = self.pending.pop()
            values = [self.value[link] for link in self.cell_links[cell]]
            on, unknown = values.count(ON), values.count(UNKNOWN)
            if on > 2 or on + unknown < 2:
                raise Contradiction
            if unknown and (on == 2 or on + unknown == 2):
                for link in self.cell_links[cell]:
                    if self.value[link] == UNKNOWN:
                        self.set_link(link, on != 2)

    def shapes(self) -> list[list[str]]:
        """Grid of shapes for a fully solved board."""
        result = [["#"] * self.width for _ in range(self.height)]
        by_connections = {frozenset(d): shape for shape, d in CONNECTIONS.items()}
        for i, (r, c) in enumerate(self.cells):
            connected = frozenset(self.direction_from(i, link)
                                  for link in self.cell_links[i] if self.value[link] == ON)
            result[r][c] = by_connections[connected]
        return result


def part2(text: str) -> int:
    board = LoopBoard(text.split())
    board.propagate()
    if UNKNOWN in board.value:
        raise ValueError("the rules alone do not fix every link: a search would be needed")
    if board.on_count != len(board.cells):
        raise Contradiction
    return print_time(board.shapes())


EXAMPLE_SMALL = """\
...#..
......
F...F.
L..7..
......
...#..
"""

EXAMPLE_SMALL_DEDUCED = """\
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ
"""

EXAMPLE_TINY = """\
F-7
|#|
L-J
"""

EXAMPLE_LARGE = """\
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""

EXAMPLE_LARGE_DEDUCED = """\
F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J
"""


if __name__ == "__main__":
    def as_text(grid):
        return "".join("".join(line) + "\n" for line in grid)

    assert as_text(deduce(EXAMPLE_SMALL.split())) == EXAMPLE_SMALL_DEDUCED
    assert part1(EXAMPLE_SMALL) == 290521
    assert part1(EXAMPLE_TINY) == 50104
    assert as_text(deduce(EXAMPLE_LARGE.split())) == EXAMPLE_LARGE_DEDUCED
    assert part1(EXAMPLE_LARGE) == 1853455
    assert part2(EXAMPLE_SMALL) == 662985
    assert part2(EXAMPLE_LARGE) == 2663193
    data = read_input(9, 2026)
    print("part1:", part1(data))
    print("part2:", part2(data))
