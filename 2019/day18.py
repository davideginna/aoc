"""2019 Day 18: Many-Worlds Interpretation - raccogliere tutte le chiavi nel minor numero di passi.

Idea: il labirinto viene ridotto a un grafo tra "punti di interesse" (posizioni iniziali e
chiavi). Con una BFS da ogni punto si calcola, per ogni chiave raggiungibile, la distanza e
l'insieme delle porte attraversate (cioè le chiavi necessarie per passare). Poi Dijkstra
sugli stati (posizioni dei robot, chiavi raccolte), con le chiavi rappresentate come bitmask.

Ipotesi sull'input: tra due punti la BFS sceglie un solo cammino minimo e si usano le porte
di quel cammino. Questo è esatto se il labirinto è un albero (corridoi senza cicli
alternativi), come negli input reali del puzzle.

Parte 2: il centro della mappa viene sostituito in modo da creare quattro sezioni con un robot
ciascuno; lo stesso Dijkstra gestisce più robot (a ogni passo un robot va a prendere una chiave).
"""
import heapq
from collections import deque

from aoc import read_input

EXAMPLE_SMALL = """########################
#f.D.E.e.C.b.A.@.a.B.c.#
######################.#
#d.....................#
########################
"""

EXAMPLE_MANY_PATHS = """#################
#i.G..c...e..H.p#
########.########
#j.A..b...f..D.o#
########@########
#k.E..a...g..B.n#
########.########
#l.F..d...h..C.m#
#################
"""

DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def parse(text):
    return [list(line) for line in text.strip().splitlines()]


def key_bit(letter):
    """Bit della chiave (o porta) corrispondente a una lettera, es. 'a'/'A' -> 1."""
    return 1 << (ord(letter.lower()) - ord("a"))


def find_points(grid):
    """Restituisce {nome: posizione}: le chiavi con la loro lettera, i robot come "@0", "@1"...
    (tutti stringhe, così gli stati restano confrontabili nella coda di priorità)."""
    points = {}
    robot_count = 0
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "@":
                points[f"@{robot_count}"] = (r, c)
                robot_count += 1
            elif ch.islower():
                points[ch] = (r, c)
    return points


def reachable_keys(grid, start):
    """BFS da start: {chiave: (distanza, bitmask delle porte sul percorso)}."""
    result = {}
    queue = deque([(start, 0, 0)])
    seen = {start}
    while queue:
        (r, c), distance, doors = queue.popleft()
        ch = grid[r][c]
        if ch.islower() and (r, c) != start:
            result[ch] = (distance, doors)
        if ch.isupper():
            doors |= key_bit(ch)
        for dr, dc in DIRECTIONS:
            neighbour = (r + dr, c + dc)
            if neighbour not in seen and grid[neighbour[0]][neighbour[1]] != "#":
                seen.add(neighbour)
                queue.append((neighbour, distance + 1, doors))
    return result


def shortest_collection(grid):
    """Dijkstra su (posizioni dei robot, chiavi raccolte)."""
    points = find_points(grid)
    edges = {name: reachable_keys(grid, position) for name, position in points.items()}
    all_keys = 0
    for name in points:
        if not name.startswith("@"):
            all_keys |= key_bit(name)

    robots = tuple(name for name in points if name.startswith("@"))
    start = (robots, 0)
    best = {start: 0}
    queue = [(0, robots, 0)]
    while queue:
        steps, robots, keys = heapq.heappop(queue)
        if keys == all_keys:
            return steps
        if steps > best[(robots, keys)]:
            continue
        for index, robot in enumerate(robots):
            for key, (distance, doors) in edges[robot].items():
                if keys & key_bit(key) or doors & ~keys:
                    continue  # chiave già presa oppure porta ancora chiusa
                new_robots = robots[:index] + (key,) + robots[index + 1:]
                new_state = (new_robots, keys | key_bit(key))
                new_steps = steps + distance
                if new_steps < best.get(new_state, float("inf")):
                    best[new_state] = new_steps
                    heapq.heappush(queue, (new_steps, new_robots, new_state[1]))
    raise ValueError("impossibile raccogliere tutte le chiavi")


EXAMPLE_FOUR_VAULTS = """#############
#g#f.D#..h#l#
#F###e#E###.#
#dCba@#@BcIJ#
#############
#nK.L@#@G...#
#M###N#H###.#
#o#m..#i#jk.#
#############
"""

CENTER_REPLACEMENT = ["@#@", "###", "@#@"]


def split_into_four_vaults(grid):
    """Sostituisce il 3x3 attorno all'unico '@' con quattro entrate separate da muri.
    Una mappa che ha già più entrate (come gli esempi della parte 2) resta invariata."""
    entrances = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "@"]
    if len(entrances) != 1:
        return grid
    r, c = entrances[0]
    new_grid = [row[:] for row in grid]
    for dr in range(3):
        for dc in range(3):
            new_grid[r - 1 + dr][c - 1 + dc] = CENTER_REPLACEMENT[dr][dc]
    return new_grid


def part1(grid):
    return shortest_collection(grid)


def part2(grid):
    return shortest_collection(split_into_four_vaults(grid))


if __name__ == "__main__":
    assert part1(parse(EXAMPLE_SMALL)) == 86
    assert part1(parse(EXAMPLE_MANY_PATHS)) == 136
    assert part2(parse(EXAMPLE_FOUR_VAULTS)) == 72
    data = parse(read_input(18, 2019))
    print("part1:", part1(data))
    print("part2:", part2(data))
