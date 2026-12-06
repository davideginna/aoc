"""2018 Day 20: A Regular Map - mappa di stanze descritta da una regex, poi BFS.

La regex viene percorsa una volta sola tenendo l'insieme delle stanze in cui ci si
può trovare: a '(' si salva l'insieme corrente, a '|' si riparte da quello salvato
(accumulando le stanze finali dell'alternativa appena chiusa), a ')' l'insieme
corrente diventa l'unione delle stanze finali di tutte le alternative.
Ogni passo N/S/E/W registra una porta tra due stanze; poi una BFS dalla stanza
iniziale dà la distanza (in porte) di ogni stanza.
"""
from collections import defaultdict, deque

from aoc import read_input

EXAMPLES = {
    "^WNE$": 3,
    "^ENWWW(NEEE|SSE(EE|N))$": 10,
    "^ENNWSWW(NEWS|)SSSEEN(WNSE|)EE(SWEN|)NNN$": 18,
    "^ESSWWN(E|NNENN(EESS(WNSE|)SSS|WWWSSSSE(SW|NNNE)))$": 23,
    "^WSSEESWWWNW(S|NENNEEEENN(ESSSSW(NWSW|SSEN)|WSWWN(E|WWS(E|SS))))$": 31,
}

MOVES = {"N": (0, -1), "S": (0, 1), "E": (1, 0), "W": (-1, 0)}


def parse(text):
    return text.strip()


def build_doors(regex):
    """Restituisce il grafo stanza -> stanze adiacenti attraverso una porta."""
    doors = defaultdict(set)
    current = {(0, 0)}
    stack = []  # per ogni gruppo aperto: (stanze di partenza, stanze finali accumulate)
    for char in regex.strip("^$"):
        if char in MOVES:
            dx, dy = MOVES[char]
            moved = set()
            for x, y in current:
                destination = (x + dx, y + dy)
                doors[(x, y)].add(destination)
                doors[destination].add((x, y))
                moved.add(destination)
            current = moved
        elif char == "(":
            stack.append((current, set()))
        elif char == "|":
            starts, ends = stack[-1]
            ends |= current
            current = starts
        elif char == ")":
            _, ends = stack.pop()
            current = ends | current
    return doors


def distances(regex):
    """Distanza minima (in porte) dalla stanza iniziale a ogni stanza."""
    doors = build_doors(regex)
    distance = {(0, 0): 0}
    queue = deque([(0, 0)])
    while queue:
        room = queue.popleft()
        for neighbour in doors[room]:
            if neighbour not in distance:
                distance[neighbour] = distance[room] + 1
                queue.append(neighbour)
    return distance


def part1(regex):
    return max(distances(regex).values())


def part2(regex, min_doors=1000):
    return sum(d >= min_doors for d in distances(regex).values())


if __name__ == "__main__":
    for example, expected in EXAMPLES.items():
        assert part1(parse(example)) == expected
    # ^WNE$: le stanze a distanza 2 e 3 richiedono almeno 2 porte
    assert part2(parse("^WNE$"), min_doors=2) == 2
    data = parse(read_input(20, 2018))
    print("part1:", part1(data))
    print("part2:", part2(data))
