"""2021 Day 23: Amphipod - riordinare gli anfipodi nelle stanze con energia minima.

Ricerca del cammino minimo (Dijkstra) sugli stati del cunicolo. Le mosse ammesse sono:
- un anfipode in cima a una stanza va in un punto del corridoio (non davanti a una porta);
- un anfipode nel corridoio entra nella propria stanza, solo se questa contiene
  esclusivamente anfipodi del suo tipo, scendendo fino in fondo.
Lo spostamento diretto stanza -> stanza equivale a due mosse consecutive passando dal
corridoio (stesso costo), quindi non serve trattarlo a parte.
"""
import heapq

from aoc import read_input

EXAMPLE = """#############
#...........#
###B#C#B#D###
  #A#D#C#A#
  #########
"""

# Righe da inserire nella parte 2 tra la prima e la seconda riga delle stanze.
PART2_EXTRA_LINES = ["  #D#C#B#A#", "  #D#B#A#C#"]

ENERGY_PER_STEP = {"A": 1, "B": 10, "C": 100, "D": 1000}
ROOM_TYPES = "ABCD"
DOOR_POSITIONS = (2, 4, 6, 8)  # indici del corridoio sopra le stanze
HALLWAY_LENGTH = 11
EMPTY = "."


def parse(text):
    """Stato = (corridoio, stanze). Ogni stanza è una stringa dall'alto verso il basso."""
    lines = text.rstrip("\n").splitlines()
    room_lines = lines[2:-1]
    rooms = tuple("".join(line[3 + 2 * i] for line in room_lines) for i in range(4))
    hallway = EMPTY * HALLWAY_LENGTH
    return hallway, rooms


def unfold(text):
    lines = text.rstrip("\n").splitlines()
    return "\n".join(lines[:3] + PART2_EXTRA_LINES + lines[3:]) + "\n"


def hallway_path_is_clear(hallway, start, end):
    """True se le caselle tra start (escluso) ed end (incluso) sono libere."""
    step = 1 if end > start else -1
    return all(hallway[i] == EMPTY for i in range(start + step, end + step, step))


def possible_moves(state):
    """Genera (costo, nuovo stato) per ogni mossa valida."""
    hallway, rooms = state

    # Dal corridoio alla propria stanza.
    for position, kind in enumerate(hallway):
        if kind == EMPTY:
            continue
        room_index = ROOM_TYPES.index(kind)
        room = rooms[room_index]
        if any(c not in (EMPTY, kind) for c in room):
            continue
        door = DOOR_POSITIONS[room_index]
        if not hallway_path_is_clear(hallway, position, door):
            continue
        slot = room.rfind(EMPTY)  # la casella libera più in basso
        steps = abs(position - door) + slot + 1
        new_hallway = hallway[:position] + EMPTY + hallway[position + 1:]
        new_room = room[:slot] + kind + room[slot + 1:]
        new_rooms = rooms[:room_index] + (new_room,) + rooms[room_index + 1:]
        yield steps * ENERGY_PER_STEP[kind], (new_hallway, new_rooms)

    # Dalla cima di una stanza al corridoio.
    for room_index, room in enumerate(rooms):
        own_kind = ROOM_TYPES[room_index]
        if all(c in (EMPTY, own_kind) for c in room):
            continue  # stanza già "a posto": nessuno deve uscire
        slot = next(i for i, c in enumerate(room) if c != EMPTY)
        kind = room[slot]
        door = DOOR_POSITIONS[room_index]
        new_room = room[:slot] + EMPTY + room[slot + 1:]
        new_rooms = rooms[:room_index] + (new_room,) + rooms[room_index + 1:]
        for position in range(HALLWAY_LENGTH):
            if position in DOOR_POSITIONS or not hallway_path_is_clear(hallway, door, position):
                continue
            steps = slot + 1 + abs(position - door)
            new_hallway = hallway[:position] + kind + hallway[position + 1:]
            yield steps * ENERGY_PER_STEP[kind], (new_hallway, new_rooms)


def minimum_energy(start):
    depth = len(start[1][0])
    goal = (EMPTY * HALLWAY_LENGTH, tuple(kind * depth for kind in ROOM_TYPES))
    best = {start: 0}
    queue = [(0, start)]
    while queue:
        energy, state = heapq.heappop(queue)
        if state == goal:
            return energy
        if energy > best[state]:
            continue  # voce obsoleta nella coda
        for cost, next_state in possible_moves(state):
            new_energy = energy + cost
            if new_energy < best.get(next_state, float("inf")):
                best[next_state] = new_energy
                heapq.heappush(queue, (new_energy, next_state))
    raise ValueError("nessuna soluzione")


def part1(text):
    return minimum_energy(parse(text))


def part2(text):
    return minimum_energy(parse(unfold(text)))


if __name__ == "__main__":
    assert part1(EXAMPLE) == 12521
    assert part2(EXAMPLE) == 44169
    text = read_input(23, 2021)
    print("part1:", part1(text))
    print("part2:", part2(text))
