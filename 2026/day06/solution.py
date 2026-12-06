"""Advent of Code 2026 - Day 6: Obscured Airfield.

The input describes the wires of a square grid of lights as an undirected
adjacency list ("7-8,6" = light 7 is wired to lights 8 and 6).

Part 1: find the ID of the light exactly in the middle of the grid.
Part 2: lay the grid out on the plane so that lights 1, 2 and 3 land on given
coordinates (the grid may be rotated, flipped and scaled), then report where
light 2026 ends up.

Usage: python3 solution.py [input_file]   (default: input.txt next to this file)
"""

import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path


def parse_wires(text: str) -> dict[int, set[int]]:
    """Build an undirected graph: light ID -> set of wired neighbour IDs.

    Each line is "<id>-<id>,<id>,...". A connection may be listed on either
    end (or both), so every edge is added in both directions.
    """
    neighbours: dict[int, set[int]] = defaultdict(set)
    for line in text.splitlines():
        if not line.strip():
            continue
        light, others = line.split("-")
        light_id = int(light)
        neighbours[light_id]  # make sure lights with no listed wires still exist
        for other in others.split(","):
            other_id = int(other)
            neighbours[light_id].add(other_id)
            neighbours[other_id].add(light_id)
    return dict(neighbours)


def part1(neighbours: dict[int, set[int]]) -> int:
    # Peel the grid like an onion: in a grid, a light is on the outer ring
    # exactly when it has fewer than 4 neighbours among the remaining lights.
    # Removing the ring leaves a smaller square grid; repeat until one light
    # is left. This assumes an odd side length (otherwise there is no single
    # middle light, and the last peel leaves 4 lights or none).
    remaining = set(neighbours)
    while len(remaining) > 1:
        outer_ring = {
            light for light in remaining
            if len(neighbours[light] & remaining) < 4
        }
        remaining -= outer_ring
    if len(remaining) != 1:
        raise ValueError("grid has no single middle light (even side length?)")
    return remaining.pop()


# Where the puzzle says lights 1, 2 and 3 must go, and which light to locate.
PUZZLE_ANCHORS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
PUZZLE_TARGET = 2026


def grid_positions(neighbours: dict[int, set[int]]) -> dict[int, tuple[int, int]]:
    """Unfold the graph into (row, col) grid positions.

    The result is one of the 8 possible orientations of the grid (which one
    depends on the corner picked); part2 corrects the orientation afterwards.
    Assumes the side length is at least 3, so that corners have exactly 2
    neighbours and edge lights exactly 3.
    """
    corner = min(light for light, wired in neighbours.items() if len(wired) == 2)

    # Row 0: walk along the border from the corner until the next corner.
    first_row = [corner, min(neighbours[corner])]
    while len(neighbours[first_row[-1]]) != 2:
        current, previous = first_row[-1], first_row[-2]
        next_on_border = [
            light for light in neighbours[current]
            if light != previous and len(neighbours[light]) < 4
        ]
        first_row.append(next_on_border[0])
    rows = [first_row]

    # Each following row: once a row is complete, the only neighbour of
    # rows[r][c] that is not placed yet is the light directly below it.
    placed = set(first_row)
    while len(placed) < len(neighbours):
        next_row = []
        for light in rows[-1]:
            (below,) = neighbours[light] - placed
            next_row.append(below)
        placed.update(next_row)
        rows.append(next_row)

    return {
        light: (row_index, col_index)
        for row_index, row in enumerate(rows)
        for col_index, light in enumerate(row)
    }


def part2(
    neighbours: dict[int, set[int]],
    anchors: dict[int, tuple[int, int]] = PUZZLE_ANCHORS,
    target: int = PUZZLE_TARGET,
) -> str:
    """Return "x,y" of `target` once the three `anchors` are placed as given.

    Rotating, flipping and scaling the grid is a linear map M on grid
    vectors, followed by a translation. Using the first anchor as origin, the
    other two anchors give two vector equations M @ grid_vec = world_vec, i.e.
    a 2x2 linear system that fixes M. Fractions keep the arithmetic exact.
    """
    positions = grid_positions(neighbours)
    (origin_id, origin_xy), (id_a, xy_a), (id_b, xy_b) = anchors.items()

    def grid_vector(light: int) -> tuple[int, int]:
        return (positions[light][0] - positions[origin_id][0],
                positions[light][1] - positions[origin_id][1])

    # Columns of G are the grid vectors, columns of W the wanted world vectors.
    (g11, g21), (g12, g22) = grid_vector(id_a), grid_vector(id_b)
    (w11, w21) = (xy_a[0] - origin_xy[0], xy_a[1] - origin_xy[1])
    (w12, w22) = (xy_b[0] - origin_xy[0], xy_b[1] - origin_xy[1])
    det = Fraction(g11 * g22 - g12 * g21)
    if det == 0:
        raise ValueError("anchor lights are collinear: orientation is ambiguous")
    # M = W @ inverse(G)
    m11 = (w11 * g22 - w12 * g21) / det
    m12 = (w12 * g11 - w11 * g12) / det
    m21 = (w21 * g22 - w22 * g21) / det
    m22 = (w22 * g11 - w21 * g12) / det
    # Sanity check: M must be a scaled rotation/reflection, or the anchors
    # are inconsistent with a square grid.
    if m11 * m12 + m21 * m22 != 0 or m11**2 + m21**2 != m12**2 + m22**2:
        raise ValueError("anchors do not describe a rotated/flipped square grid")

    dr, dc = grid_vector(target)
    x = origin_xy[0] + m11 * dr + m12 * dc
    y = origin_xy[1] + m21 * dr + m22 * dc
    if x.denominator != 1 or y.denominator != 1:
        raise ValueError(f"target lands on non-integer coordinates {x},{y}")
    return f"{x},{y}"


def main() -> None:
    default_input = Path(__file__).with_name("input.txt")
    input_path = Path(sys.argv[1]) if len(sys.argv) > 1 else default_input
    neighbours = parse_wires(input_path.read_text())
    print("Part 1:", part1(neighbours))
    print("Part 2:", part2(neighbours))


if __name__ == "__main__":
    main()
