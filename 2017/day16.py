"""2017 Day 16: Permutation Promenade - una danza di spin, scambi di posizione e di nome."""
from aoc import read_input

PROGRAMS = "abcdefghijklmnop"
TOTAL_DANCES = 1_000_000_000


def parse(text):
    return text.strip().split(",")


def dance(programs, moves):
    """Esegue una volta la danza e restituisce la nuova disposizione come stringa."""
    line = list(programs)
    for move in moves:
        kind, argument = move[0], move[1:]
        if kind == "s":
            size = int(argument)
            line = line[-size:] + line[:-size]
        elif kind == "x":
            a, b = (int(n) for n in argument.split("/"))
            line[a], line[b] = line[b], line[a]
        elif kind == "p":
            a, b = (line.index(name) for name in argument.split("/"))
            line[a], line[b] = line[b], line[a]
        else:
            raise ValueError(f"mossa sconosciuta: {move}")
    return "".join(line)


def part1(moves, programs=PROGRAMS):
    return dance(programs, moves)


def repeated_dance(programs, moves, times):
    """Disposizione dopo `times` danze.

    La danza dipende solo dalla disposizione corrente, quindi prima o poi una disposizione
    si ripete: da lì in poi la sequenza è periodica e si salta direttamente alla fine."""
    first_seen = {}
    history = []
    line = programs
    while line not in first_seen:
        if len(history) == times:
            return line
        first_seen[line] = len(history)
        history.append(line)
        line = dance(line, moves)
    cycle_start = first_seen[line]
    cycle_length = len(history) - cycle_start
    return history[cycle_start + (times - cycle_start) % cycle_length]


def part2(moves, programs=PROGRAMS, times=TOTAL_DANCES):
    return repeated_dance(programs, moves, times)


if __name__ == "__main__":
    example_moves = parse("s1,x3/4,pe/b")
    assert part1(example_moves, "abcde") == "baedc"
    assert part2(example_moves, "abcde", times=2) == "ceadb"
    data = parse(read_input(16, 2017))
    print("part1:", part1(data))
    print("part2:", part2(data))
