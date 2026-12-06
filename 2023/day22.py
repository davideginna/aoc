"""2023 Day 22: Sand Slabs - mattoni che cadono e si appoggiano uno sull'altro.

I mattoni vengono fatti cadere in ordine di quota iniziale usando una mappa
delle altezze (per ogni colonna (x, y): quota massima occupata e mattone che la
occupa). Da qui si ricava, per ogni mattone, l'insieme dei mattoni che lo
sostengono direttamente; il resto dei calcoli lavora solo su questo grafo.
"""
from aoc import read_input

EXAMPLE = """1,0,1~1,2,1
0,0,2~2,0,2
0,2,3~2,2,3
0,0,4~0,2,4
2,0,5~2,2,5
0,1,6~2,1,6
1,1,8~1,1,9
"""


def parse(text):
    """Ogni mattone è una coppia di estremi ((x1, y1, z1), (x2, y2, z2))."""
    bricks = []
    for line in text.strip().splitlines():
        first, second = line.split("~")
        bricks.append((tuple(map(int, first.split(","))), tuple(map(int, second.split(",")))))
    return bricks


def settle(bricks):
    """Fa cadere i mattoni. Restituisce, per ogni mattone (indice nell'ordine per quota),
    l'insieme degli indici dei mattoni su cui poggia direttamente."""
    bricks = sorted(bricks, key=lambda brick: min(brick[0][2], brick[1][2]))
    top = {}  # (x, y) -> (quota massima occupata, indice del mattone)
    supporters = []
    for index, ((x1, y1, z1), (x2, y2, z2)) in enumerate(bricks):
        columns = [(x, y) for x in range(min(x1, x2), max(x1, x2) + 1)
                   for y in range(min(y1, y2), max(y1, y2) + 1)]
        floor = max((top[c][0] for c in columns if c in top), default=0)
        below = {top[c][1] for c in columns if c in top and top[c][0] == floor}
        supporters.append(below)
        new_top = floor + abs(z2 - z1) + 1
        for column in columns:
            top[column] = (new_top, index)
    return supporters


def part1(bricks):
    """Un mattone si può togliere se non è l'unico sostegno di nessun altro."""
    supporters = settle(bricks)
    sole_supporters = {next(iter(below)) for below in supporters if len(below) == 1}
    return len(bricks) - len(sole_supporters)


def count_falling(supporters, removed):
    """Quanti altri mattoni cadono togliendo 'removed'. Basta scorrere i mattoni in
    ordine di quota: un mattone cade se tutti i suoi sostegni sono già caduti."""
    fallen = {removed}
    for index in range(removed + 1, len(supporters)):
        below = supporters[index]
        if below and below <= fallen:
            fallen.add(index)
    return len(fallen) - 1


def part2(bricks):
    supporters = settle(bricks)
    return sum(count_falling(supporters, index) for index in range(len(supporters)))


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 5
    assert part2(parse(EXAMPLE)) == 7
    data = parse(read_input(22, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
