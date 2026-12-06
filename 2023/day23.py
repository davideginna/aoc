"""2023 Day 23: A Long Walk - cammino semplice più lungo in un labirinto.

Il cammino più lungo è NP-difficile in generale, ma il labirinto è fatto di
lunghi corridoi larghi una cella che collegano pochi incroci (celle con più di
due vicini percorribili). Si comprime quindi la griglia in un grafo pesato
tra incroci (più partenza e arrivo) e si fa una DFS esaustiva su quel grafo,
tenendo gli incroci visitati in una maschera di bit.

Ottimizzazione: l'arrivo ha un solo incrocio adiacente; una volta raggiunto
quell'incrocio bisogna andare subito all'arrivo, altrimenti la strada verso
l'arrivo resterebbe chiusa. La DFS lo tratta come destinazione.
"""
from aoc import read_input

EXAMPLE = """#.#####################
#.......#########...###
#######.#########.#.###
###.....#.>.>.###.#.###
###v#####.#v#.###.#.###
###.>...#.#.#.....#...#
###v###.#.#.#########.#
###...#.#.#.......#...#
#####.#.#.#######.#.###
#.....#.#.#.......#...#
#.#####.#.#.#########v#
#.#...#...#...###...>.#
#.#.#v#######v###.###v#
#...#.>.#...>.>.#.###.#
#####v#.#.###v#.#.###.#
#.....#...#...#.#.#...#
#.#########.###.#.#.###
#...###...#...#...#.###
###.###.#.###v#####v###
#...#...#.#.>.>.#.>.###
#.###.###.#.###.#.#v###
#.....###...###...#...#
#####################.#
"""

SLOPES = {"^": (-1, 0), "v": (1, 0), "<": (0, -1), ">": (0, 1)}


def parse(text):
    return text.split()


def neighbours(grid, row, col, follow_slopes):
    """Celle percorribili adiacenti; sui pendii (se rispettati) si può andare solo in discesa."""
    tile = grid[row][col]
    if follow_slopes and tile in SLOPES:
        moves = [SLOPES[tile]]
    else:
        moves = SLOPES.values()
    for d_row, d_col in moves:
        r, c = row + d_row, col + d_col
        if 0 <= r < len(grid) and 0 <= c < len(grid[0]) and grid[r][c] != "#":
            yield r, c


def is_junction(grid, row, col):
    return sum(1 for _ in neighbours(grid, row, col, follow_slopes=False)) > 2


def build_graph(grid, start, end, follow_slopes):
    """Grafo compresso: nodo -> lista di (nodo adiacente, lunghezza del corridoio)."""
    nodes = {start, end}
    for row, line in enumerate(grid):
        for col, tile in enumerate(line):
            if tile != "#" and is_junction(grid, row, col):
                nodes.add((row, col))
    graph = {node: [] for node in nodes}
    for node in nodes:
        for first_step in neighbours(grid, *node, follow_slopes):
            reached = follow_corridor(grid, nodes, node, first_step, follow_slopes)
            if reached is not None:
                graph[node].append(reached)
    return graph


def follow_corridor(grid, nodes, origin, first_step, follow_slopes):
    """Percorre il corridoio da 'origin' passando per 'first_step' fino al prossimo nodo.
    Restituisce (nodo, lunghezza) oppure None se il corridoio è un vicolo cieco."""
    previous, current, length = origin, first_step, 1
    while current not in nodes:
        options = [n for n in neighbours(grid, *current, follow_slopes) if n != previous]
        if not options:
            return None
        previous, current, length = current, options[0], length + 1
    return current, length


def longest_path(grid, follow_slopes):
    start = (0, grid[0].index("."))
    end = (len(grid) - 1, grid[-1].index("."))
    graph = build_graph(grid, start, end, follow_slopes)
    # numerazione dei nodi per usare una maschera di bit come insieme dei visitati
    index = {node: i for i, node in enumerate(graph)}
    edges = [[] for _ in graph]
    for node, links in graph.items():
        edges[index[node]] = [(index[other], length) for other, length in links]

    # scorciatoia: se all'arrivo porta un solo nodo, arrivati lì si va diretti all'arrivo
    goal, extra = index[end], 0
    into_end = [(index[node], length) for node, links in graph.items()
                for other, length in links if other == end]
    if len(into_end) == 1:
        goal, extra = into_end[0]

    best = -1
    stack = [(index[start], 1 << index[start], 0)]
    while stack:
        node, visited, distance = stack.pop()
        if node == goal:
            best = max(best, distance + extra)
            continue
        for other, length in edges[node]:
            if not visited & (1 << other):
                stack.append((other, visited | (1 << other), distance + length))
    return best


def part1(grid):
    return longest_path(grid, follow_slopes=True)


def part2(grid):
    return longest_path(grid, follow_slopes=False)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 94
    assert part2(parse(EXAMPLE)) == 154
    data = parse(read_input(23, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
