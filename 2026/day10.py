"""2026 Day 10: Icy Expanse

The input is a list of regions separated by blank lines. Each region is a
grid of paths (.), crystals (#), robots (@) and shelters (S); robots move one
tile per instruction and may not share a tile.

Observation on the input (and the examples): walls split every region into
separate areas, each containing exactly one robot and one shelter. Robots can
therefore never meet, and the fewest instructions for a region is the sum of
the BFS distances robot -> shelter of its areas. `region_cost` checks this
assumption and fails loudly if an area holds a different number of robots or
shelters, rather than returning a wrong answer.

Part 1: product of the per-region minima.

Part 2 (broadcast mode): every instruction moves all robots of a region in the
same direction; a robot facing a crystal stays put. Since each robot lives in
its own area, a region's state is the tuple of robot positions, and the answer
is the shortest path from the start tuple to the tuple of shelters. The full
state space is too large to explore (one region has 12 areas of 17 tiles), so
the search is A* with an admissible heuristic: for every pair of robots, the
exact number of broadcasts that bring that pair alone into its shelters
(precomputed by a backward BFS on the pair's state graph); the heuristic is
the maximum over all pairs. Any solution for the whole region is also a
solution for each pair, so the bound never overestimates.
"""
import heapq
from collections import deque
from dataclasses import dataclass
from itertools import combinations
from math import prod

from aoc import read_input

DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def open_neighbours(grid: list[str], cell):
    """Adjacent tiles inside the grid that are not crystals."""
    row, col = cell
    for d_row, d_col in DIRECTIONS:
        n_row, n_col = row + d_row, col + d_col
        if 0 <= n_row < len(grid) and 0 <= n_col < len(grid[0]) and grid[n_row][n_col] != "#":
            yield n_row, n_col


def bfs_distances(grid: list[str], start) -> dict:
    """Distance from `start` to every reachable tile (the tile's whole area)."""
    distances = {start: 0}
    queue = deque([start])
    while queue:
        cell = queue.popleft()
        for neighbour in open_neighbours(grid, cell):
            if neighbour not in distances:
                distances[neighbour] = distances[cell] + 1
                queue.append(neighbour)
    return distances


def region_cost(grid: list[str]) -> int:
    """Fewest instructions to bring every robot of the region into a shelter."""
    total = 0
    for row, line in enumerate(grid):
        for col, tile in enumerate(line):
            if tile != "@":
                continue
            distances = bfs_distances(grid, (row, col))
            robots = [cell for cell in distances if grid[cell[0]][cell[1]] == "@"]
            shelters = [cell for cell in distances if grid[cell[0]][cell[1]] == "S"]
            if len(robots) != 1 or len(shelters) != 1:
                raise ValueError(
                    f"area of robot {(row, col)} has {len(robots)} robots and "
                    f"{len(shelters)} shelters: robots may interfere, not supported"
                )
            total += distances[shelters[0]]
    return total


def part1(data: str) -> int:
    return prod(region_cost(region.split("\n")) for region in data.strip().split("\n\n"))


@dataclass
class Area:
    """The tiles reachable by one robot, numbered 0..size-1.

    moves[k][tile] is the tile reached from `tile` with DIRECTIONS[k]
    (the tile itself when the move is blocked).
    """
    start: int
    shelter: int
    size: int
    moves: list[list[int]]


def find_areas(grid: list[str]) -> list[Area]:
    areas = []
    for row, line in enumerate(grid):
        for col, tile in enumerate(line):
            if tile != "@":
                continue
            cells = sorted(bfs_distances(grid, (row, col)))
            index = {cell: number for number, cell in enumerate(cells)}
            moves = [
                [index.get((r + d_row, c + d_col), number) for number, (r, c) in enumerate(cells)]
                for d_row, d_col in DIRECTIONS
            ]
            shelters = [index[cell] for cell in cells if grid[cell[0]][cell[1]] == "S"]
            if len(shelters) != 1:
                raise ValueError(f"area of robot {(row, col)} has {len(shelters)} shelters")
            areas.append(Area(index[row, col], shelters[0], len(cells), moves))
    return areas


def pair_distances(first: Area, second: Area) -> list[int]:
    """Broadcasts needed to bring both robots into their shelters, for every
    pair state (p, q) encoded as p * second.size + q. Unreachable: a huge value."""
    unreachable = 10**9
    predecessors = [[] for _ in range(first.size * second.size)]
    for p in range(first.size):
        for q in range(second.size):
            for k in range(len(DIRECTIONS)):
                target = first.moves[k][p] * second.size + second.moves[k][q]
                predecessors[target].append(p * second.size + q)
    goal = first.shelter * second.size + second.shelter
    distances = [unreachable] * len(predecessors)
    distances[goal] = 0
    queue = deque([goal])
    while queue:
        state = queue.popleft()
        for previous in predecessors[state]:
            if distances[previous] == unreachable:
                distances[previous] = distances[state] + 1
                queue.append(previous)
    return distances


def broadcast_cost(grid: list[str]) -> int:
    """Fewest broadcast instructions to have every robot in its shelter (A*)."""
    areas = find_areas(grid)
    pair_tables = [
        (i, j, areas[j].size, pair_distances(areas[i], areas[j]))
        for i, j in combinations(range(len(areas)), 2)
    ]

    def lower_bound(state: tuple) -> int:
        return max((table[state[i] * size_j + state[j]] for i, j, size_j, table in pair_tables),
                   default=0)

    start = tuple(area.start for area in areas)
    goal = tuple(area.shelter for area in areas)
    best = {start: 0}
    queue = [(lower_bound(start), 0, start)]
    while queue:
        _, steps, state = heapq.heappop(queue)
        if state == goal:
            return steps
        if steps > best[state]:  # stale queue entry
            continue
        for k in range(len(DIRECTIONS)):
            successor = tuple(area.moves[k][tile] for area, tile in zip(areas, state))
            if steps + 1 < best.get(successor, steps + 2):
                best[successor] = steps + 1
                heapq.heappush(queue, (steps + 1 + lower_bound(successor), steps + 1, successor))
    raise ValueError("the robots can never all reach their shelters")


def part2(data: str) -> int:
    return prod(broadcast_cost(region.split("\n")) for region in data.strip().split("\n\n"))


EXAMPLE = """\
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""


if __name__ == "__main__":
    assert [region_cost(r.split("\n")) for r in EXAMPLE.strip().split("\n\n")] == [28, 36, 48]
    assert part1(EXAMPLE) == 48384
    assert [broadcast_cost(r.split("\n")) for r in EXAMPLE.strip().split("\n\n")] == [21, 16, 34]
    assert part2(EXAMPLE) == 11424
    data = read_input(10, 2026)
    print("part1:", part1(data))
    print("part2:", part2(data))
