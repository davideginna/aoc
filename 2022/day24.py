"""2022 Day 24: Blizzard Basin - attraversare una valle piena di bufere che si muovono.

Le bufere si muovono in linea retta e si riavvolgono, quindi la loro posizione al minuto t
si calcola direttamente: una cella (r, c) è occupata al minuto t da una bufera '>' se
all'inizio c'era una '>' in (r, (c - t) mod larghezza), e così via per le altre direzioni.
La ricerca avanza minuto per minuto tenendo l'insieme di tutte le posizioni raggiungibili
(BFS a livelli), quindi il primo minuto in cui si raggiunge l'obiettivo è il minimo.
"""
from aoc import read_input

EXAMPLE = """#.######
#>>.<^<#
#.<..<<#
#>v.><>#
#<^v^^>#
######.#
"""

# Spostamenti possibili, compreso restare fermi.
MOVES = [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]


class Valley:
    """Valle con coordinate interne (senza i muri): righe 0..height-1, colonne 0..width-1.
    L'ingresso è in (-1, 0) e l'uscita in (height, width - 1)."""

    def __init__(self, text):
        lines = text.split()
        self.inner = [line[1:-1] for line in lines[1:-1]]
        self.height = len(self.inner)
        self.width = len(self.inner[0])
        self.start = (-1, lines[0].index(".") - 1)
        self.goal = (self.height, lines[-1].index(".") - 1)

    def is_free(self, position, minute):
        row, col = position
        if position in (self.start, self.goal):
            return True
        if not (0 <= row < self.height and 0 <= col < self.width):
            return False
        return not (
            self.inner[row][(col - minute) % self.width] == ">"
            or self.inner[row][(col + minute) % self.width] == "<"
            or self.inner[(row - minute) % self.height][col] == "v"
            or self.inner[(row + minute) % self.height][col] == "^"
        )

    def travel(self, start, goal, minute):
        """Primo minuto in cui si può arrivare a `goal` partendo da `start` al minuto `minute`."""
        positions = {start}
        while goal not in positions:
            minute += 1
            positions = {
                (row + d_row, col + d_col)
                for row, col in positions
                for d_row, d_col in MOVES
                if self.is_free((row + d_row, col + d_col), minute)
            }
        return minute


def parse(text):
    return Valley(text)


def part1(valley):
    return valley.travel(valley.start, valley.goal, 0)


def part2(valley):
    """Andata, ritorno e di nuovo andata. Arrivare prima a ogni tappa non è mai
    svantaggioso, perché ingresso e uscita sono sempre liberi e lì si può aspettare."""
    minute = valley.travel(valley.start, valley.goal, 0)
    minute = valley.travel(valley.goal, valley.start, minute)
    return valley.travel(valley.start, valley.goal, minute)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 18
    assert part2(parse(EXAMPLE)) == 54
    data = parse(read_input(24, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
