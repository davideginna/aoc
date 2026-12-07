"""2018 Day 23: Experimental Emergency Teleportation - nanobot con raggio di Manhattan.

Parte 2: le coordinate sono dell'ordine di 10^8, quindi non si possono provare i
punti uno a uno. Si usa una ricerca "best-first" con suddivisione dello spazio
(octree):
- si parte da un cubo che contiene tutti i nanobot;
- per ogni cubo si conta quanti nanobot raggiungono almeno un suo punto: è un limite
  superiore al numero di nanobot che raggiungono un singolo punto del cubo;
- in una coda di priorità si estrae il cubo con il conteggio più alto (a parità, il
  più vicino all'origine, poi il più piccolo) e lo si divide in 8 sottocubi;
- il primo cubo di lato 1 estratto è la risposta: nessun altro cubo in coda può
  contenere un punto raggiunto da più nanobot, né un punto con lo stesso conteggio
  ma più vicino all'origine (sia il conteggio sia la distanza sono stime ottimistiche).
L'algoritmo è esatto; il tempo dipende dall'input (sugli input reali è rapido perché i
conteggi dei cubi scendono in fretta lontano dalla zona migliore).
"""
import heapq
import re

from aoc import read_input

EXAMPLE = """pos=<0,0,0>, r=4
pos=<1,0,0>, r=1
pos=<4,0,0>, r=3
pos=<0,2,0>, r=1
pos=<0,5,0>, r=3
pos=<0,0,3>, r=1
pos=<1,1,1>, r=1
pos=<1,1,2>, r=1
pos=<1,3,1>, r=1
"""

EXAMPLE_PART2 = """pos=<10,12,12>, r=2
pos=<12,14,12>, r=2
pos=<16,12,12>, r=4
pos=<14,14,14>, r=6
pos=<50,50,50>, r=200
pos=<10,10,10>, r=5
"""


def parse(text):
    """Lista di nanobot ((x, y, z), raggio)."""
    bots = []
    for line in text.strip().splitlines():
        x, y, z, radius = map(int, re.findall(r"-?\d+", line))
        bots.append(((x, y, z), radius))
    return bots


def manhattan(a, b):
    return sum(abs(p - q) for p, q in zip(a, b))


def part1(bots):
    strongest_pos, strongest_radius = max(bots, key=lambda bot: bot[1])
    return sum(manhattan(strongest_pos, pos) <= strongest_radius for pos, _ in bots)


def distance_to_box(point, low, size):
    """Distanza di Manhattan da un punto al punto più vicino del cubo
    [low, low + size - 1] (0 se il punto è dentro)."""
    distance = 0
    for coord, box_low in zip(point, low):
        box_high = box_low + size - 1
        if coord < box_low:
            distance += box_low - coord
        elif coord > box_high:
            distance += coord - box_high
    return distance


def bots_reaching_box(bots, low, size):
    return sum(distance_to_box(pos, low, size) <= radius for pos, radius in bots)


def part2(bots):
    origin = (0, 0, 0)
    coords = [c for pos, _ in bots for c in pos]
    low = (min(coords),) * 3
    size = 1
    while low[0] + size - 1 < max(coords):
        size *= 2
    # elementi della coda: (-nanobot che raggiungono il cubo, distanza dall'origine, lato, angolo)
    queue = [(-len(bots), distance_to_box(origin, low, size), size, low)]
    while queue:
        _, distance, size, low = heapq.heappop(queue)
        if size == 1:
            return distance
        half = size // 2
        for dx in (0, half):
            for dy in (0, half):
                for dz in (0, half):
                    sub_low = (low[0] + dx, low[1] + dy, low[2] + dz)
                    count = bots_reaching_box(bots, sub_low, half)
                    if count > 0:
                        heapq.heappush(
                            queue, (-count, distance_to_box(origin, sub_low, half), half, sub_low)
                        )


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 7
    assert part2(parse(EXAMPLE_PART2)) == 36
    data = parse(read_input(23, 2018))
    print("part1:", part1(data))
    print("part2:", part2(data))
