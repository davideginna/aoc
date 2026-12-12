"""2026 Day 12: Unfathomable Workshop

The input lists room types. Each has a recursive diagram (a square grid of
room names) and a mundane diagram (a square maze of walls and floor with one
door in the middle of every outer wall). The workshop is room T deployed
recursively, expanded eight times, and then every room deployed in mundane
mode. The answer is the fewest steps from any floor tile of the leftmost
column to any floor tile of the rightmost column.

The final map is 19^10 tiles wide, so it is never built. The solution works on
*blocks*: a block of level 0 is one mundane room; a block of level L is the
recursive diagram of its type filled with blocks of level L-1. The whole
workshop is room T as a block of level 9 (eight expansions plus the initial
deployment).

Seen from outside, a block only matters through its *ports*, the doors on its
outer border, and the shortest walking distance between every pair of them.
A port is written (side, offset): side is N/E/S/W and offset counts rooms
along that side. A block of level L is summarized from its sub-blocks:

  * inside each sub-block, move between its ports at the summarized cost;
  * cross from a sub-block's port into the neighbouring sub-block's facing
    port (same offset) with one step;
  * run Dijkstra from every port on the outer border and keep the distances
    to the other outer ports.

Ports that cannot reach any other port are dropped: a path entering there
could only turn back. The input's rooms block many door pairs, so few ports
survive at each level and the summaries stay small even though a side of a
level-9 block holds 19^9 doors. A summary depends only on (type, level), so
it is memoized.

At the top level the answer is the smallest distance from a W port to an
E port: starting tiles in the leftmost column are exactly the W doors of the
leftmost rooms (the mundane diagrams have floor on the border only at doors),
and similarly for the rightmost column.
"""
import heapq
import re
from collections import deque
from functools import cache

from aoc import read_input

EXPANSIONS = 8
START_ROOM = "T"

# Side -> (row step, column step) to reach the neighbouring block, and the
# side of that neighbour which faces back.
NEIGHBOUR = {"N": (-1, 0), "E": (0, 1), "S": (1, 0), "W": (0, -1)}
OPPOSITE = {"N": "S", "E": "W", "S": "N", "W": "E"}

ROOM = re.compile(r'Room "(.)":\n\n(.*?)\n\n(.*?)(?:\n\n|\n*$)', re.S)


def parse(text: str) -> dict[str, tuple[list[str], list[str]]]:
    """Room name -> (recursive diagram rows, mundane diagram rows)."""
    return {
        name: (recursive.split("\n"), mundane.split("\n"))
        for name, recursive, mundane in ROOM.findall(text)
    }


def door_cells(size: int) -> dict[str, tuple[int, int]]:
    middle = size // 2
    return {"N": (0, middle), "E": (middle, size - 1), "S": (size - 1, middle), "W": (middle, 0)}


def bfs(grid: list[str], start: tuple[int, int]) -> dict[tuple[int, int], int]:
    size = len(grid)
    distance = {start: 0}
    queue = deque([start])
    while queue:
        row, col = queue.popleft()
        for d_row, d_col in NEIGHBOUR.values():
            cell = (row + d_row, col + d_col)
            if (0 <= cell[0] < size and 0 <= cell[1] < size
                    and grid[cell[0]][cell[1]] == "." and cell not in distance):
                distance[cell] = distance[(row, col)] + 1
                queue.append(cell)
    return distance


def check_doors(grid: list[str]) -> None:
    """The method relies on floor touching the border only at the four middle doors."""
    size = len(grid)
    border_floor = {
        (row, col) for row in range(size) for col in range(size)
        if (row in (0, size - 1) or col in (0, size - 1)) and grid[row][col] == "."
    }
    if border_floor != set(door_cells(size).values()):
        raise ValueError("mundane room with floor on the border outside the doors")


# A summary maps each surviving port to {other port: fewest steps}.
Summary = dict[tuple[str, int], dict[tuple[str, int], int]]


def without_dead_ports(summary: Summary) -> Summary:
    return {port: links for port, links in summary.items() if links}


def mundane_summary(grid: list[str]) -> Summary:
    check_doors(grid)
    doors = door_cells(len(grid))
    summary = {}
    for side, cell in doors.items():
        reached = bfs(grid, cell)
        summary[(side, 0)] = {
            (other, 0): reached[other_cell]
            for other, other_cell in doors.items()
            if other != side and other_cell in reached
        }
    return without_dead_ports(summary)


class Workshop:
    def __init__(self, text: str):
        self.rooms = parse(text)
        self.size = len(next(iter(self.rooms.values()))[0])  # rooms per side of a diagram

    @cache
    def summary(self, room: str, level: int) -> Summary:
        recursive, mundane = self.rooms[room]
        if level == 0:
            return mundane_summary(mundane)

        sub_width = self.size ** (level - 1)  # rooms per side of a sub-block
        last = self.size - 1

        # Graph nodes are (row, col, port) for the ports of every sub-block.
        def edges(node):
            row, col, port = node
            sub = self.summary(recursive[row][col], level - 1)
            for other, steps in sub[port].items():
                yield (row, col, other), steps
            side, offset = port
            d_row, d_col = NEIGHBOUR[side]
            n_row, n_col = row + d_row, col + d_col
            if 0 <= n_row < self.size and 0 <= n_col < self.size:
                facing = (OPPOSITE[side], offset)
                if facing in self.summary(recursive[n_row][n_col], level - 1):
                    yield (n_row, n_col, facing), 1

        def outer_port(node):
            """The port of this block that `node` is, or None if it is inside."""
            row, col, (side, offset) = node
            on_border = {"N": row == 0, "S": row == last, "W": col == 0, "E": col == last}
            if not on_border[side]:
                return None
            position = col if side in "NS" else row
            return side, position * sub_width + offset

        border_nodes = []
        for row in range(self.size):
            for col in range(self.size):
                for port in self.summary(recursive[row][col], level - 1):
                    if outer_port((row, col, port)) is not None:
                        border_nodes.append((row, col, port))

        summary = {}
        for start in border_nodes:
            reached = dijkstra(start, edges)
            summary[outer_port(start)] = {
                outer_port(node): reached[node]
                for node in border_nodes
                if node != start and node in reached
            }
        return without_dead_ports(summary)

    def fewest_steps(self, expansions: int) -> int:
        top = self.summary(START_ROOM, expansions + 1)
        return min(
            steps
            for (side, _), links in top.items() if side == "W"
            for (other, _), steps in links.items() if other == "E"
        )


def dijkstra(start, edges) -> dict:
    distance = {start: 0}
    queue = [(0, start)]
    while queue:
        steps, node = heapq.heappop(queue)
        if steps > distance[node]:
            continue
        for neighbour, cost in edges(node):
            if steps + cost < distance.get(neighbour, float("inf")):
                distance[neighbour] = steps + cost
                heapq.heappush(queue, (steps + cost, neighbour))
    return distance


def part1(text: str) -> int:
    return Workshop(text).fewest_steps(EXPANSIONS)


EXAMPLE = """\
Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##
"""


if __name__ == "__main__":
    assert Workshop(EXAMPLE).fewest_steps(0) == 40
    assert Workshop(EXAMPLE).fewest_steps(8) == 19472200
    data = read_input(12, 2026)
    print("part1:", part1(data))
