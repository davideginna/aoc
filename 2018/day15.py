"""2018 Day 15: Beverage Bandits - combattimento a turni tra elfi e goblin su una griglia.

Le posizioni sono tuple (riga, colonna): l'ordinamento naturale delle tuple coincide
con l'"ordine di lettura" del testo, usato per risolvere tutti i pareggi.
"""
from collections import deque
from dataclasses import dataclass

from aoc import read_input

ELF, GOBLIN = "E", "G"
INITIAL_HIT_POINTS = 200
GOBLIN_ATTACK_POWER = 3

# Esempi del testo: (mappa, esito con potenza 3, esito con la potenza minima degli elfi o None)
EXAMPLES = [
    ("#######\n#.G...#\n#...EG#\n#.#.#G#\n#..G#E#\n#.....#\n#######\n", 27730, 4988),
    ("#######\n#G..#E#\n#E#E.E#\n#G.##.#\n#...#E#\n#...E.#\n#######\n", 36334, None),
    ("#######\n#E..EG#\n#.#G.E#\n#E.##E#\n#G..#.#\n#..E#.#\n#######\n", 39514, 31284),
    ("#######\n#E.G#.#\n#.#G..#\n#G.#.G#\n#G..#.#\n#...E.#\n#######\n", 27755, 3478),
    ("#######\n#.E...#\n#.#..G#\n#.###.#\n#E#G#G#\n#...#G#\n#######\n", 28944, 6474),
    (
        "#########\n#G......#\n#.E.#...#\n#..##..G#\n#...##..#\n"
        "#...#...#\n#.G...G.#\n#.....G.#\n#########\n",
        18740,
        1140,
    ),
]


@dataclass
class Unit:
    kind: str
    position: tuple
    attack_power: int
    hit_points: int = INITIAL_HIT_POINTS

    @property
    def alive(self):
        return self.hit_points > 0


def parse(text):
    """Restituisce (insieme delle caselle libere, lista di (tipo, posizione) delle unità)."""
    open_squares = set()
    units = []
    for row, line in enumerate(text.strip().splitlines()):
        for col, ch in enumerate(line):
            if ch != "#":
                open_squares.add((row, col))
            if ch in (ELF, GOBLIN):
                units.append((ch, (row, col)))
    return open_squares, units


def neighbors(position):
    """Le quattro caselle adiacenti, già in ordine di lettura."""
    row, col = position
    return [(row - 1, col), (row, col - 1), (row, col + 1), (row + 1, col)]


def distances_from(start, walkable):
    """BFS: distanza da start a ogni casella raggiungibile passando solo per walkable."""
    distances = {start: 0}
    queue = deque([start])
    while queue:
        current = queue.popleft()
        for nxt in neighbors(current):
            if nxt in walkable and nxt not in distances:
                distances[nxt] = distances[current] + 1
                queue.append(nxt)
    return distances


def choose_step(unit, enemies, free_squares):
    """Casella in cui l'unità si sposta, oppure None se non si muove.

    1. caselle "in range": libere e adiacenti a un nemico;
    2. tra quelle raggiungibili si sceglie la più vicina (pareggio: ordine di lettura);
    3. il passo è la casella adiacente all'unità più vicina alla destinazione scelta
       (pareggio: ordine di lettura). Per questo si fa una seconda BFS dalla destinazione.
    """
    in_range = {square for enemy in enemies for square in neighbors(enemy.position)} & free_squares
    distances = distances_from(unit.position, free_squares)
    reachable = [square for square in in_range if square in distances]
    if not reachable:
        return None
    destination = min(reachable, key=lambda square: (distances[square], square))
    back_distances = distances_from(destination, free_squares)
    candidate_steps = [square for square in neighbors(unit.position) if square in back_distances]
    return min(candidate_steps, key=lambda square: (back_distances[square], square))


def choose_target(unit, enemies):
    """Nemico adiacente con meno punti vita (pareggio: ordine di lettura), o None."""
    adjacent = set(neighbors(unit.position))
    targets = [enemy for enemy in enemies if enemy.position in adjacent]
    if not targets:
        return None
    return min(targets, key=lambda enemy: (enemy.hit_points, enemy.position))


def simulate(data, elf_attack_power):
    """Simula il combattimento. Restituisce (esito, elfi morti, vincitore).

    L'esito è (round completi) * (somma dei punti vita rimasti). Un round non è completo
    se qualche unità, durante il suo turno, non trova più nemici.
    """
    open_squares, unit_specs = data
    units = [
        Unit(kind, position, elf_attack_power if kind == ELF else GOBLIN_ATTACK_POWER)
        for kind, position in unit_specs
    ]
    full_rounds = 0
    while True:
        for unit in sorted(units, key=lambda u: u.position):
            if not unit.alive:
                continue
            enemies = [other for other in units if other.alive and other.kind != unit.kind]
            if not enemies:
                remaining_hit_points = sum(u.hit_points for u in units if u.alive)
                dead_elves = sum(1 for u in units if u.kind == ELF and not u.alive)
                return full_rounds * remaining_hit_points, dead_elves, unit.kind
            if choose_target(unit, enemies) is None:
                occupied = {other.position for other in units if other.alive}
                step = choose_step(unit, enemies, open_squares - occupied)
                if step is not None:
                    unit.position = step
            target = choose_target(unit, enemies)
            if target is not None:
                target.hit_points -= unit.attack_power
        full_rounds += 1


def part1(data):
    outcome, _, _ = simulate(data, GOBLIN_ATTACK_POWER)
    return outcome


def part2(data):
    """Prova potenze crescenti degli elfi finché vincono senza perdere nessun elfo.

    Una ricerca lineare basta: ogni simulazione è veloce e la potenza necessaria è bassa.
    (Una ricerca binaria non sarebbe sicura: l'esito non è garantito monotono nella potenza.)
    """
    elf_attack_power = GOBLIN_ATTACK_POWER + 1
    while True:
        outcome, dead_elves, _ = simulate(data, elf_attack_power)
        if dead_elves == 0:
            return outcome
        elf_attack_power += 1


if __name__ == "__main__":
    for example_map, expected_part1, expected_part2 in EXAMPLES:
        assert part1(parse(example_map)) == expected_part1
        if expected_part2 is not None:
            assert part2(parse(example_map)) == expected_part2
    data = parse(read_input(15, 2018))
    print("part1:", part1(data))
    print("part2:", part2(data))
