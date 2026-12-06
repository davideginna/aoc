"""2020 Day 11: Seating System - automa cellulare sui posti a sedere fino alla stabilità."""
from aoc import read_input

EXAMPLE = """L.LL.LL.LL
LLLLLLL.LL
L.L.L..L..
LLLL.LL.LL
L.LL.LL.LL
L.LLLLL.LL
..L.L.....
LLLLLLLLLL
L.LLLLLL.L
L.LLLLL.LL
"""

EMPTY, OCCUPIED, FLOOR = "L", "#", "."
DIRECTIONS = [(dr, dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if (dr, dc) != (0, 0)]


def parse(text):
    """Dizionario (riga, colonna) -> stato, solo per i posti (il pavimento non cambia mai)."""
    return {
        (r, c): ch
        for r, line in enumerate(text.split())
        for c, ch in enumerate(line)
        if ch != FLOOR
    }


def adjacent_neighbours(seats):
    """Per ogni posto, i posti nelle 8 celle adiacenti."""
    return {
        (r, c): [(r + dr, c + dc) for dr, dc in DIRECTIONS if (r + dr, c + dc) in seats]
        for r, c in seats
    }


def first_visible_seat(seats, start, direction, limit):
    """Primo posto visibile da `start` lungo `direction`, o None se non ce ne sono.
    `limit` è la coordinata massima di un posto: oltre non può esserci nulla."""
    (r, c), (dr, dc) = start, direction
    while True:
        r, c = r + dr, c + dc
        if not (0 <= r <= limit and 0 <= c <= limit):
            return None
        if (r, c) in seats:
            return r, c


def visible_neighbours(seats):
    """Per ogni posto, il primo posto visibile in ciascuna delle 8 direzioni."""
    limit = max(max(r, c) for r, c in seats)
    neighbours = {}
    for seat in seats:
        visible = (first_visible_seat(seats, seat, d, limit) for d in DIRECTIONS)
        neighbours[seat] = [n for n in visible if n is not None]
    return neighbours


def stabilize(seats, neighbours, tolerance):
    """Applica le regole finché nulla cambia; restituisce il numero di posti occupati.
    Un posto vuoto si occupa se nessun vicino è occupato; uno occupato si libera
    se almeno `tolerance` vicini sono occupati."""
    state = dict(seats)
    while True:
        new_state = {}
        for seat, status in state.items():
            occupied = sum(state[n] == OCCUPIED for n in neighbours[seat])
            if status == EMPTY and occupied == 0:
                new_state[seat] = OCCUPIED
            elif status == OCCUPIED and occupied >= tolerance:
                new_state[seat] = EMPTY
            else:
                new_state[seat] = status
        if new_state == state:
            return sum(status == OCCUPIED for status in state.values())
        state = new_state


def part1(seats):
    return stabilize(seats, adjacent_neighbours(seats), tolerance=4)


def part2(seats):
    return stabilize(seats, visible_neighbours(seats), tolerance=5)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 37
    assert part2(parse(EXAMPLE)) == 26
    data = parse(read_input(11, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
