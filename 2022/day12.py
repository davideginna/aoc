"""2022 Day 12: Hill Climbing Algorithm - cammino minimo su una mappa di altezze."""
from collections import deque

from aoc import read_input

EXAMPLE = "Sabqponm\nabcryxxl\naccszExk\nacctuvwj\nabdefghi\n"


def parse(text):
    """Restituisce (altezze come dict posizione -> 0..25, start, end)."""
    heights = {}
    start = end = None
    for r, line in enumerate(text.split()):
        for c, ch in enumerate(line):
            if ch == "S":
                start, ch = (r, c), "a"
            elif ch == "E":
                end, ch = (r, c), "z"
            heights[(r, c)] = ord(ch) - ord("a")
    return heights, start, end


def distances_from_end(heights, end):
    """BFS all'indietro da E: dalla cella `here` si può arrivare da `there` se
    salire da `there` a `here` richiede al massimo +1 di altezza.
    Restituisce la distanza minima di ogni cella da E."""
    distance = {end: 0}
    queue = deque([end])
    while queue:
        here = queue.popleft()
        r, c = here
        for there in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if there in heights and there not in distance and heights[here] - heights[there] <= 1:
                distance[there] = distance[here] + 1
                queue.append(there)
    return distance


def part1(data):
    heights, start, end = data
    return distances_from_end(heights, end)[start]


def part2(data):
    """Una sola BFS da E dà la distanza da tutte le celle: si prende la minima
    tra quelle ad altezza 'a' (alcune possono non raggiungere E)."""
    heights, _, end = data
    distance = distances_from_end(heights, end)
    return min(d for cell, d in distance.items() if heights[cell] == 0)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 31
    assert part2(parse(EXAMPLE)) == 29
    data = parse(read_input(12, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
