"""2018 Day 22: Mode Maze - tipi di regione di una caverna e percorso più rapido."""
import heapq
import re
import sys
from functools import cache

from aoc import read_input

EXAMPLE = "depth: 510\ntarget: 10,10\n"

ROCKY, WET, NARROW = 0, 1, 2
# Attrezzi numerati in modo che l'attrezzo vietato in un tipo di regione abbia lo
# stesso numero del tipo: roccia -> niente attrezzo vietato, bagnato -> torcia vietata,
# stretto -> attrezzatura da arrampicata vietata.
NEITHER, TORCH, CLIMBING_GEAR = 0, 1, 2
MOVE_MINUTES = 1
SWITCH_MINUTES = 7


def parse(text):
    depth, target_x, target_y = map(int, re.findall(r"\d+", text))
    return Cave(depth, (target_x, target_y))


class Cave:
    def __init__(self, depth, target):
        self.depth = depth
        self.target = target
        # memoizzazione per istanza: l'indice geologico dipende dalle celle a sinistra e sopra
        self.erosion_level = cache(self._erosion_level)

    def _geologic_index(self, x, y):
        if (x, y) in ((0, 0), self.target):
            return 0
        if y == 0:
            return x * 16807
        if x == 0:
            return y * 48271
        return self.erosion_level(x - 1, y) * self.erosion_level(x, y - 1)

    def _erosion_level(self, x, y):
        return (self._geologic_index(x, y) + self.depth) % 20183

    def region_type(self, x, y):
        return self.erosion_level(x, y) % 3


def fill_erosion_levels(cave, max_x, max_y):
    """Calcola i livelli riga per riga, così la memoizzazione evita ricorsioni profonde."""
    for y in range(max_y + 1):
        for x in range(max_x + 1):
            cave.erosion_level(x, y)


def part1(cave):
    target_x, target_y = cave.target
    fill_erosion_levels(cave, target_x, target_y)
    return sum(
        cave.region_type(x, y) for y in range(target_y + 1) for x in range(target_x + 1)
    )


def tool_allowed(tool, region_type):
    return tool != region_type


def part2(cave):
    """Dijkstra sugli stati (x, y, attrezzo). Da ogni stato si può muovere verso una
    regione adiacente compatibile con l'attrezzo (1 minuto) oppure cambiare attrezzo
    restando nella regione (7 minuti). La caverna non ha limite a destra e in basso:
    i livelli di erosione si calcolano su richiesta."""
    target_x, target_y = cave.target
    # precalcolo un margine attorno al bersaglio; fuori da qui la ricorsione resta corta
    # perché Dijkstra si espande per celle adiacenti a quelle già calcolate
    fill_erosion_levels(cave, target_x + 100, target_y + 100)
    sys.setrecursionlimit(10_000)
    start = (0, 0, TORCH)
    goal = (target_x, target_y, TORCH)
    best = {start: 0}
    queue = [(0, start)]
    while queue:
        minutes, state = heapq.heappop(queue)
        if state == goal:
            return minutes
        if minutes > best[state]:
            continue
        x, y, tool = state
        candidates = [
            (minutes + SWITCH_MINUTES, (x, y, other))
            for other in (NEITHER, TORCH, CLIMBING_GEAR)
            if other != tool and tool_allowed(other, cave.region_type(x, y))
        ]
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if nx >= 0 and ny >= 0 and tool_allowed(tool, cave.region_type(nx, ny)):
                candidates.append((minutes + MOVE_MINUTES, (nx, ny, tool)))
        for new_minutes, new_state in candidates:
            if new_minutes < best.get(new_state, float("inf")):
                best[new_state] = new_minutes
                heapq.heappush(queue, (new_minutes, new_state))


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 114
    assert part2(parse(EXAMPLE)) == 45
    data = parse(read_input(22, 2018))
    print("part1:", part1(data))
    print("part2:", part2(data))
