"""2019 Day 17: Set and Forget - mappa ASCII delle impalcature prodotta da un programma Intcode."""
from aoc import read_input

from .intcode import Intcode, parse_program

# Esempio della parte 1: somma dei parametri di allineamento = 76.
EXAMPLE = """\
..#..........
..#..........
#######...###
#.#...#...#.#
#############
..#...#...#..
..#####...^..
"""

# Esempio della parte 2: percorso "dritto finché si può" atteso.
EXAMPLE_PART2 = """\
#######...#####
#.....#...#...#
#.....#...#...#
......#...#...#
......#...###.#
......#.....#.#
^########...#.#
......#.#...#.#
......#########
........#...#..
....#########..
....#...#......
....#...#......
....#...#......
....#####......
"""
EXAMPLE_PART2_PATH = "R,8,R,8,R,4,R,4,R,8,L,6,L,2,R,4,R,4,R,8,R,8,R,8,L,6,L,2"

SCAFFOLD = "#"
ROBOT_SYMBOLS = "^v<>"
# Direzioni (dx, dy) del robot; y cresce verso il basso.
DIRECTIONS = {"^": (0, -1), "v": (0, 1), "<": (-1, 0), ">": (1, 0)}
MAX_ROUTINE_LENGTH = 20
FUNCTION_NAMES = "ABC"


def read_camera(program):
    """Esegue il programma e restituisce la mappa come testo."""
    return "".join(map(chr, Intcode(program).run()))


def parse_map(text):
    """Restituisce l'insieme delle celle (x, y) con impalcatura (robot compreso)."""
    return {
        (x, y)
        for y, line in enumerate(text.strip().splitlines())
        for x, char in enumerate(line)
        if char == SCAFFOLD or char in ROBOT_SYMBOLS
    }


def intersections(scaffold):
    """Celle di impalcatura con impalcatura in tutte e quattro le direzioni."""
    return [
        (x, y)
        for x, y in scaffold
        if all(n in scaffold for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
    ]


def alignment_sum(map_text):
    return sum(x * y for x, y in intersections(parse_map(map_text)))


def part1(program):
    return alignment_sum(read_camera(program))


def find_robot(map_text):
    """Restituisce ((x, y), (dx, dy)) del robot."""
    for y, line in enumerate(map_text.strip().splitlines()):
        for x, char in enumerate(line):
            if char in DIRECTIONS:
                return (x, y), DIRECTIONS[char]
    raise ValueError("robot non trovato nella mappa")


def straight_path(map_text):
    """Percorso che va sempre dritto finché c'è impalcatura (anche negli incroci)
    e gira solo quando è obbligato. Restituisce la lista di token, es. ["R", "8", "L", "6"].

    Le impalcature dei puzzle sono un unico percorso senza vicoli ciechi in cui gli
    incroci si attraversano sempre dritti, quindi questo percorso le visita tutte."""
    scaffold = parse_map(map_text)
    (x, y), (dx, dy) = find_robot(map_text)
    tokens = []
    while True:
        # Ruotare a destra con y verso il basso: (dx, dy) -> (-dy, dx).
        right, left = (-dy, dx), (dy, -dx)
        if (x + right[0], y + right[1]) in scaffold:
            tokens.append("R")
            dx, dy = right
        elif (x + left[0], y + left[1]) in scaffold:
            tokens.append("L")
            dx, dy = left
        else:
            return tokens
        steps = 0
        while (x + dx, y + dy) in scaffold:
            x, y = x + dx, y + dy
            steps += 1
        tokens.append(str(steps))


def compress(moves):
    """Divide la lista di mosse (coppie "R,8") in una routine principale e tre funzioni
    A, B, C, ciascuna di al massimo 20 caratteri.

    Ricerca con backtracking: si scorre il percorso da sinistra; nel punto corrente o si
    usa una funzione già definita che combacia, oppure (se ne restano da definire) si
    definisce la prossima funzione con un prefisso di lunghezza crescente.
    Restituisce (main, [A, B, C]) come stringhe, oppure None."""

    def search(position, functions, calls):
        if len(",".join(calls)) > MAX_ROUTINE_LENGTH:
            return None
        if position == len(moves):
            return ",".join(calls), [",".join(f) for f in functions]
        for index, function in enumerate(functions):
            if moves[position:position + len(function)] == function:
                found = search(position + len(function), functions, calls + [FUNCTION_NAMES[index]])
                if found:
                    return found
        if len(functions) < len(FUNCTION_NAMES):
            end = position + 1
            while end <= len(moves) and len(",".join(moves[position:end])) <= MAX_ROUTINE_LENGTH:
                new_function = moves[position:end]
                found = search(end, functions + [new_function], calls + [FUNCTION_NAMES[len(functions)]])
                if found:
                    return found
                end += 1
        return None

    found = search(0, [], [])
    if found is None:
        return None
    main, functions = found
    while len(functions) < len(FUNCTION_NAMES):
        functions.append("")  # funzioni non usate: vanno comunque fornite
    return main, functions


def path_to_moves(tokens):
    """Raggruppa i token a coppie (svolta, passi): una funzione non spezza mai una coppia."""
    return [f"{tokens[i]},{tokens[i + 1]}" for i in range(0, len(tokens), 2)]


def expand(main, functions):
    """Ricostruisce il percorso completo da routine principale e funzioni (per verifica)."""
    return ",".join(functions[FUNCTION_NAMES.index(name)] for name in main.split(","))


def part2(program):
    map_text = read_camera(program)
    main, functions = compress(path_to_moves(straight_path(map_text)))
    robot = Intcode(program)
    robot.memory[0] = 2  # sveglia il robot
    for line in [main, *functions, "n"]:  # "n": niente video continuo
        robot.add_ascii_input(line + "\n")
    return robot.run()[-1]  # l'ultimo output (non ASCII) è la polvere raccolta


if __name__ == "__main__":
    assert alignment_sum(EXAMPLE) == 76
    example_path = straight_path(EXAMPLE_PART2)
    assert ",".join(example_path) == EXAMPLE_PART2_PATH
    example_main, example_functions = compress(path_to_moves(example_path))
    assert expand(example_main, example_functions) == EXAMPLE_PART2_PATH
    assert all(len(r) <= MAX_ROUTINE_LENGTH for r in [example_main, *example_functions])
    data = parse_program(read_input(17, 2019))
    print("part1:", part1(data))
    print("part2:", part2(data))
