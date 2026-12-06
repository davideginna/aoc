"""2016 Day 17: Two Steps Forward - labirinto 4x4 con porte decise dall'MD5 del percorso.

Lo stato è il percorso stesso (la posizione si ricava dal percorso), quindi la ricerca
in ampiezza (BFS) visita i percorsi in ordine di lunghezza: il primo che arriva al
vault è il più corto.
"""
from collections import deque
from hashlib import md5

from aoc import read_input

SIZE = 4
OPEN_CHARS = "bcdef"
# Ordine delle prime quattro cifre dell'hash: su, giù, sinistra, destra.
MOVES = (("U", 0, -1), ("D", 0, 1), ("L", -1, 0), ("R", 1, 0))


def parse(text):
    return text.strip()


def next_steps(passcode, path, x, y):
    """Mosse possibili (percorso, x, y) dalla stanza corrente."""
    doors = md5((passcode + path).encode()).hexdigest()[:4]
    for (letter, dx, dy), door in zip(MOVES, doors):
        nx, ny = x + dx, y + dy
        if door in OPEN_CHARS and 0 <= nx < SIZE and 0 <= ny < SIZE:
            yield path + letter, nx, ny


def paths_to_vault(passcode):
    """Tutti i percorsi che raggiungono il vault, in ordine di lunghezza crescente.
    Arrivati al vault ci si ferma: il percorso non può proseguire."""
    queue = deque([("", 0, 0)])
    while queue:
        path, x, y = queue.popleft()
        if (x, y) == (SIZE - 1, SIZE - 1):
            yield path
            continue
        queue.extend(next_steps(passcode, path, x, y))


def part1(passcode):
    return next(paths_to_vault(passcode))


def part2(passcode):
    """Esplorazione esaustiva: i percorsi sono finiti perché prima o poi tutte le porte
    si chiudono. L'ultimo percorso prodotto dalla BFS è il più lungo."""
    longest = 0
    for path in paths_to_vault(passcode):
        longest = len(path)
    return longest


if __name__ == "__main__":
    assert part1("ihgpwlah") == "DDRRRD"
    assert part1("kglvqrro") == "DDUDRLRRUDRD"
    assert part1("ulqzkmiv") == "DRURDRUDDLLDLUURRDULRLDUUDDDRR"
    assert part2("ihgpwlah") == 370
    assert part2("kglvqrro") == 492
    assert part2("ulqzkmiv") == 830
    data = parse(read_input(17, 2016))
    print("part1:", part1(data))
    print("part2:", part2(data))
