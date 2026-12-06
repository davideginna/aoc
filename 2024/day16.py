"""2024 Day 16: Reindeer Maze - cammino minimo con costo di rotazione (Dijkstra su (posizione, direzione)).

Parte 2: si esegue Dijkstra due volte, in avanti dalla partenza e "all'indietro"
dall'arrivo. Percorrere un cammino al contrario equivale a percorrerlo in avanti con
la direzione invertita, quindi la seconda ricerca parte da (arrivo, d) per ogni
direzione d. Uno stato (p, d) sta su un cammino ottimo se
costo_avanti[(p, d)] + costo_indietro[(p, -d)] == punteggio migliore.
"""
import heapq

from aoc import read_input

EXAMPLE_1 = """###############
#.......#....E#
#.#.###.#.###.#
#.....#.#...#.#
#.###.#####.#.#
#.#.#.......#.#
#.#.#####.###.#
#...........#.#
###.#.#####.#.#
#...#.....#.#.#
#.#.#.###.#.#.#
#.....#...#.#.#
#.###.#.#.#.#.#
#S..#.....#...#
###############
"""

EXAMPLE_2 = """#################
#...#...#...#..E#
#.#.#.#.#.#.#.#.#
#.#.#.#...#...#.#
#.#.#.#.###.#.#.#
#...#.#.#.....#.#
#.#.#.#.#.#####.#
#.#...#.#.#.....#
#.#.#####.#.###.#
#.#.#.......#...#
#.#.###.#####.###
#.#.#...#.....#.#
#.#.#.#####.###.#
#.#.#.........#.#
#.#.#.#########.#
#S#.............#
#################
"""

EAST = (0, 1)
ALL_DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]
STEP_COST = 1
TURN_COST = 1000


def parse(text):
    """Restituisce (insieme delle celle libere, partenza, arrivo)."""
    open_cells = set()
    for r, line in enumerate(text.strip().splitlines()):
        for c, ch in enumerate(line):
            if ch != "#":
                open_cells.add((r, c))
            if ch == "S":
                start = (r, c)
            elif ch == "E":
                end = (r, c)
    return open_cells, start, end


def neighbours(state, open_cells):
    """Stati raggiungibili da `state` con il relativo costo: avanti di una cella o rotazione di 90°."""
    (r, c), (dr, dc) = state
    ahead = (r + dr, c + dc)
    if ahead in open_cells:
        yield (ahead, (dr, dc)), STEP_COST
    yield ((r, c), (dc, -dr)), TURN_COST
    yield ((r, c), (-dc, dr)), TURN_COST


def shortest_costs(open_cells, start_states):
    """Dijkstra: costo minimo per raggiungere ogni stato (posizione, direzione)."""
    costs = {state: 0 for state in start_states}
    queue = [(0, state) for state in start_states]
    heapq.heapify(queue)
    while queue:
        cost, state = heapq.heappop(queue)
        if cost > costs[state]:
            continue
        for next_state, step in neighbours(state, open_cells):
            next_cost = cost + step
            if next_cost < costs.get(next_state, float("inf")):
                costs[next_state] = next_cost
                heapq.heappush(queue, (next_cost, next_state))
    return costs


def best_score(costs, end):
    return min(cost for (position, _), cost in costs.items() if position == end)


def part1(data):
    open_cells, start, end = data
    return best_score(shortest_costs(open_cells, [(start, EAST)]), end)



def part2(data):
    open_cells, start, end = data
    forward = shortest_costs(open_cells, [(start, EAST)])
    backward = shortest_costs(open_cells, [(end, direction) for direction in ALL_DIRECTIONS])
    best = best_score(forward, end)
    tiles_on_best_paths = set()
    for (position, (dr, dc)), cost in forward.items():
        reversed_state = (position, (-dr, -dc))
        if cost + backward.get(reversed_state, float("inf")) == best:
            tiles_on_best_paths.add(position)
    return len(tiles_on_best_paths)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE_1)) == 7036
    assert part1(parse(EXAMPLE_2)) == 11048
    assert part2(parse(EXAMPLE_1)) == 45
    assert part2(parse(EXAMPLE_2)) == 64
    data = parse(read_input(16, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
