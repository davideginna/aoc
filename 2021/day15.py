"""2021 Day 15: Chiton - percorso di rischio minimo con Dijkstra.

Nella parte 2 la mappa è ripetuta 5x5 volte: la tessera (i, j) ha i valori aumentati di
i + j, e i valori oltre 9 ripartono da 1. Il valore di una cella si calcola al volo
invece di costruire la mappa grande.
"""
import heapq

from aoc import read_input

EXAMPLE = """1163751742
1381373672
2136511328
3694931569
7463417111
1319128137
1359912421
3125421639
1293138521
2311944581
"""


def parse(text):
    return [list(map(int, line)) for line in text.split()]


def risk_at(grid, r, c):
    """Rischio della cella (r, c) nella mappa eventualmente ripetuta."""
    height, width = len(grid), len(grid[0])
    tile_r, row = divmod(r, height)
    tile_c, col = divmod(c, width)
    return (grid[row][col] + tile_r + tile_c - 1) % 9 + 1


def lowest_total_risk(grid, repeat):
    """Dijkstra dall'angolo in alto a sinistra a quello in basso a destra.
    Il rischio della cella di partenza non conta."""
    height, width = len(grid) * repeat, len(grid[0]) * repeat
    target = (height - 1, width - 1)
    best = {(0, 0): 0}
    queue = [(0, (0, 0))]
    while queue:
        risk, cell = heapq.heappop(queue)
        if cell == target:
            return risk
        if risk > best[cell]:
            continue  # voce superata da un percorso migliore
        r, c = cell
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= nr < height and 0 <= nc < width:
                new_risk = risk + risk_at(grid, nr, nc)
                if new_risk < best.get((nr, nc), float("inf")):
                    best[(nr, nc)] = new_risk
                    heapq.heappush(queue, (new_risk, (nr, nc)))
    raise ValueError("destinazione irraggiungibile")


def part1(grid):
    return lowest_total_risk(grid, repeat=1)


def part2(grid):
    return lowest_total_risk(grid, repeat=5)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 40
    assert part2(parse(EXAMPLE)) == 315
    data = parse(read_input(15, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
