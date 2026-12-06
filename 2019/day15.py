"""2019 Day 15: Oxygen System - esplorazione di un labirinto con un droide Intcode."""
from collections import deque

from aoc import read_input

from .intcode import Intcode, parse_program

# Comandi di movimento del droide e relativo spostamento (x, y).
MOVES = {1: (0, -1), 2: (0, 1), 3: (-1, 0), 4: (1, 0)}
OPPOSITE = {1: 2, 2: 1, 3: 4, 4: 3}
HIT_WALL, MOVED, FOUND_OXYGEN = 0, 1, 2

# Esempio della parte 2: l'ossigeno riempie l'area in 4 minuti.
EXAMPLE_PART2 = """\
 ##   
#..## 
#.#..#
#.O.# 
 ###  
"""


def explore(program):
    """Mappa l'intero labirinto con una visita in profondità: il droide è uno solo,
    quindi dopo aver esplorato una cella torna indietro col movimento opposto.
    Restituisce (insieme delle celle libere, posizione dell'ossigeno)."""
    droid = Intcode(program)
    open_cells = {(0, 0)}
    oxygen = None

    def visit(position):
        nonlocal oxygen
        for command, (dx, dy) in MOVES.items():
            neighbor = (position[0] + dx, position[1] + dy)
            if neighbor in open_cells:
                continue
            [status] = droid.run(inputs=[command])
            if status == HIT_WALL:
                continue
            open_cells.add(neighbor)
            if status == FOUND_OXYGEN:
                oxygen = neighbor
            visit(neighbor)
            droid.run(inputs=[OPPOSITE[command]])  # torna indietro

    visit((0, 0))
    return open_cells, oxygen


def parse_map(text):
    """Legge una mappa disegnata come nel testo ('.', 'D' e 'O' sono celle libere)."""
    cells = {(x, y): ch for y, line in enumerate(text.splitlines()) for x, ch in enumerate(line)}
    open_cells = {p for p, ch in cells.items() if ch in ".DO"}
    oxygen = next(p for p, ch in cells.items() if ch == "O")
    return open_cells, oxygen


def distances_from(open_cells, start):
    """BFS: numero minimo di passi da `start` a ogni cella libera raggiungibile."""
    distances = {start: 0}
    queue = deque([start])
    while queue:
        x, y = queue.popleft()
        for dx, dy in MOVES.values():
            neighbor = (x + dx, y + dy)
            if neighbor in open_cells and neighbor not in distances:
                distances[neighbor] = distances[(x, y)] + 1
                queue.append(neighbor)
    return distances


def part1(maze):
    open_cells, oxygen = maze
    return distances_from(open_cells, (0, 0))[oxygen]


def part2(maze):
    """L'ossigeno si espande di una cella al minuto: il tempo è la distanza massima."""
    open_cells, oxygen = maze
    return max(distances_from(open_cells, oxygen).values())


if __name__ == "__main__":
    assert part2(parse_map(EXAMPLE_PART2)) == 4
    data = explore(parse_program(read_input(15, 2019)))
    print("part1:", part1(data))
    print("part2:", part2(data))
