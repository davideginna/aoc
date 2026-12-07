"""2016 Day 22: Grid Computing - spostamento di dati in una griglia di nodi.

Parte 2: in generale spostare dati tra nodi di capacità diverse è un problema enorme,
ma l'input (come l'esempio del testo) ha una struttura molto particolare, verificata
in classify_nodes():
- c'è un solo nodo vuoto;
- i nodi "normali" sono intercambiabili: i dati di ognuno stanno in qualunque altro
  nodo normale, ma solo se questo è vuoto (due nodi normali non ci stanno insieme);
- i restanti nodi ("muri") sono troppo pieni per spostarli e troppo piccoli per ricevere.
Così l'unica mossa utile è spostare nel nodo vuoto i dati di un vicino normale, cioè
"far scorrere" il buco come nel gioco del quindici. Lo stato si riduce a
(posizione del buco, posizione dei dati obiettivo) e basta una BFS.
Nel mio input la griglia è 33x31 con una riga di muri da x=1 al bordo destro (y=20).
"""
import re
from collections import deque

from aoc import read_input

NODE_PATTERN = re.compile(r"node-x(\d+)-y(\d+)\s+(\d+)T\s+(\d+)T\s+(\d+)T")


def parse(text):
    """Dizionario (x, y) -> (size, used, avail), in terabyte."""
    nodes = {}
    for x, y, size, used, avail in NODE_PATTERN.findall(text):
        nodes[int(x), int(y)] = (int(size), int(used), int(avail))
    return nodes


def viable_pairs(nodes):
    """Coppie ordinate (A, B), A != B, con A non vuoto e i dati di A che stanno in B."""
    return sum(
        1
        for a, (_, used_a, _) in nodes.items() if used_a > 0
        for b, (_, _, avail_b) in nodes.items() if a != b and used_a <= avail_b
    )


def part1(nodes):
    return viable_pairs(nodes)


def classify_nodes(nodes):
    """Restituisce (posizione del nodo vuoto, insieme delle posizioni dei muri),
    dopo aver verificato le ipotesi sull'input descritte in cima al file."""
    empty_nodes = [position for position, (_, used, _) in nodes.items() if used == 0]
    assert len(empty_nodes) == 1, "serve esattamente un nodo vuoto"
    empty = empty_nodes[0]
    empty_size = nodes[empty][0]
    walls = {position for position, (_, used, _) in nodes.items() if used > empty_size}
    normal = [nodes[position] for position in nodes if position not in walls]
    largest_used = max(used for _, used, _ in normal)
    smallest_size = min(size for size, _, _ in normal)
    smallest_used = min(used for _, used, _ in normal if used > 0)
    assert largest_used <= smallest_size, "i nodi normali devono essere intercambiabili"
    for _, used, avail in normal:
        assert used == 0 or avail < smallest_used, "due nodi normali non devono starci insieme"
    for position in walls:
        _, used, _ = nodes[position]
        assert used > smallest_size, "i muri non devono poter essere spostati"
    return empty, walls


def fewest_moves_to_origin(nodes):
    """BFS sugli stati (buco, obiettivo): una mossa porta il buco in una cella vicina
    che non sia un muro; se quella cella contiene l'obiettivo, l'obiettivo finisce
    dove stava il buco."""
    empty, walls = classify_nodes(nodes)
    width = max(x for x, _ in nodes) + 1
    start = (empty, (width - 1, 0))
    distance = {start: 0}
    queue = deque([start])
    while queue:
        state = queue.popleft()
        (hole_x, hole_y), goal = state
        if goal == (0, 0):
            return distance[state]
        for neighbour in ((hole_x + 1, hole_y), (hole_x - 1, hole_y),
                          (hole_x, hole_y + 1), (hole_x, hole_y - 1)):
            if neighbour not in nodes or neighbour in walls:
                continue
            new_goal = (hole_x, hole_y) if neighbour == goal else goal
            new_state = (neighbour, new_goal)
            if new_state not in distance:
                distance[new_state] = distance[state] + 1
                queue.append(new_state)
    raise ValueError("i dati non possono raggiungere il nodo (0, 0)")


def part2(nodes):
    return fewest_moves_to_origin(nodes)


if __name__ == "__main__":
    # Il testo non ha esempi per la parte 1: piccolo controllo costruito a mano.
    sample = parse(
        "/dev/grid/node-x0-y0   10T    8T     2T   80%\n"
        "/dev/grid/node-x0-y1   10T    0T    10T    0%\n"
        "/dev/grid/node-x1-y0   10T    3T     7T   30%\n"
    )
    # Coppie valide: x0-y0 -> x0-y1 e x1-y0 -> x0-y1 (x0-y1 è vuoto, quindi non è mai A).
    assert part1(sample) == 2
    example2 = parse(
        "/dev/grid/node-x0-y0   10T    8T     2T   80%\n"
        "/dev/grid/node-x0-y1   11T    6T     5T   54%\n"
        "/dev/grid/node-x0-y2   32T   28T     4T   87%\n"
        "/dev/grid/node-x1-y0    9T    7T     2T   77%\n"
        "/dev/grid/node-x1-y1    8T    0T     8T    0%\n"
        "/dev/grid/node-x1-y2   11T    7T     4T   63%\n"
        "/dev/grid/node-x2-y0   10T    6T     4T   60%\n"
        "/dev/grid/node-x2-y1    9T    8T     1T   88%\n"
        "/dev/grid/node-x2-y2    9T    6T     3T   66%\n"
    )
    assert part2(example2) == 7
    data = parse(read_input(22, 2016))
    assert len(data) == read_input(22, 2016).count("/dev/grid/")
    print("part1:", part1(data))
    print("part2:", part2(data))
