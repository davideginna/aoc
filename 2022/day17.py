"""2022 Day 17: Pyroclastic Flow - Tetris con getti di gas in una camera larga 7."""
from aoc import read_input

EXAMPLE = ">>><<><>><<<>><>>><<<>>><<<><<<>><>><<>>\n"

WIDTH = 7

# Forme dei sassi come celle (x, y) relative all'angolo in basso a sinistra; y cresce verso l'alto.
ROCKS = [
    [(0, 0), (1, 0), (2, 0), (3, 0)],          # -
    [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)],  # +
    [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)],  # L rovesciata
    [(0, 0), (0, 1), (0, 2), (0, 3)],          # |
    [(0, 0), (1, 0), (0, 1), (1, 1)],          # quadrato
]


def parse(text):
    return [1 if ch == ">" else -1 for ch in text.strip()]


class Chamber:
    """Stato della camera: celle occupate, altezza della torre e indici del prossimo sasso/getto."""

    def __init__(self, jets):
        self.jets = jets
        self.occupied = set()
        self.height = 0
        self.rock_index = 0
        self.jet_index = 0

    def fits(self, rock, x, y):
        return all(
            0 <= x + dx < WIDTH and y + dy >= 0 and (x + dx, y + dy) not in self.occupied
            for dx, dy in rock
        )

    def drop_rock(self):
        """Fa cadere il prossimo sasso finché si ferma, aggiornando l'altezza."""
        rock = ROCKS[self.rock_index % len(ROCKS)]
        self.rock_index += 1
        x, y = 2, self.height + 3
        while True:
            push = self.jets[self.jet_index % len(self.jets)]
            self.jet_index += 1
            if self.fits(rock, x + push, y):
                x += push
            if not self.fits(rock, x, y - 1):
                break
            y -= 1
        for dx, dy in rock:
            self.occupied.add((x + dx, y + dy))
            self.height = max(self.height, y + dy + 1)


def tower_height(jets, rock_count):
    chamber = Chamber(jets)
    for _ in range(rock_count):
        chamber.drop_rock()
    return chamber.height


def surface_profile(chamber, depth=30):
    """Forma delle ultime `depth` righe della torre, relativa alla cima.
    Euristica: si assume che i sassi non scendano mai più in basso di così,
    quindi due stati con lo stesso profilo evolvono allo stesso modo."""
    top = chamber.height
    return frozenset(
        (x, top - y) for x, y in chamber.occupied if top - y <= depth
    )


def tower_height_with_cycle(jets, rock_count):
    """Simula finché lo stato (forma, getto, profilo della cima) si ripete,
    poi salta in avanti di un numero intero di cicli e completa i sassi rimanenti."""
    chamber = Chamber(jets)
    seen = {}  # stato -> (sassi caduti, altezza)
    skipped_height = 0
    while chamber.rock_index < rock_count:
        chamber.drop_rock()
        state = (
            chamber.rock_index % len(ROCKS),
            chamber.jet_index % len(jets),
            surface_profile(chamber),
        )
        if state in seen and skipped_height == 0:
            previous_rocks, previous_height = seen[state]
            cycle_rocks = chamber.rock_index - previous_rocks
            cycle_height = chamber.height - previous_height
            cycles = (rock_count - chamber.rock_index) // cycle_rocks
            skipped_height = cycles * cycle_height
            chamber.rock_index += cycles * cycle_rocks
        seen[state] = (chamber.rock_index, chamber.height)
    return chamber.height + skipped_height


def part1(jets):
    return tower_height(jets, 2022)


def part2(jets):
    return tower_height_with_cycle(jets, 1_000_000_000_000)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 3068
    assert tower_height_with_cycle(parse(EXAMPLE), 2022) == 3068
    assert part2(parse(EXAMPLE)) == 1514285714288
    data = parse(read_input(17, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
