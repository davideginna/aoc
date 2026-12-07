"""2017 Day 22: Sporifica Virus - un carrier che si muove su una griglia infinita infettando nodi."""
from aoc import read_input

EXAMPLE = "..#\n#..\n...\n"

CLEAN, WEAKENED, INFECTED, FLAGGED = range(4)
UP = (-1, 0)


def parse(text):
    """Restituisce (nodi infetti, posizione centrale di partenza)."""
    lines = text.split()
    infected = {(r, c) for r, line in enumerate(lines) for c, ch in enumerate(line) if ch == "#"}
    return infected, (len(lines) // 2, len(lines[0]) // 2)


def turn_left(direction):
    return (-direction[1], direction[0])


def turn_right(direction):
    return (direction[1], -direction[0])


def count_infections(data, bursts, evolved):
    """Simula `bursts` passi; restituisce quanti passi hanno infettato un nodo.
    Versione base: pulito -> infetto -> pulito.
    Versione evoluta: pulito -> indebolito -> infetto -> segnalato -> pulito."""
    infected, position = data
    states = {node: INFECTED for node in infected}  # i nodi assenti sono puliti
    direction = UP
    infections = 0
    for _ in range(bursts):
        state = states.get(position, CLEAN)
        if state == CLEAN:
            direction = turn_left(direction)
        elif state == INFECTED:
            direction = turn_right(direction)
        elif state == FLAGGED:
            direction = (-direction[0], -direction[1])
        # WEAKENED: la direzione non cambia

        if evolved:
            new_state = (state + 1) % 4
        else:
            new_state = INFECTED if state == CLEAN else CLEAN
        states[position] = new_state
        if new_state == INFECTED:
            infections += 1
        position = (position[0] + direction[0], position[1] + direction[1])
    return infections


def part1(data, bursts=10_000):
    return count_infections(data, bursts, evolved=False)


def part2(data, bursts=10_000_000):
    return count_infections(data, bursts, evolved=True)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE), bursts=70) == 41
    assert part1(parse(EXAMPLE)) == 5587
    assert part2(parse(EXAMPLE), bursts=100) == 26
    data = parse(read_input(22, 2017))
    print("part1:", part1(data))
    print("part2:", part2(data))
