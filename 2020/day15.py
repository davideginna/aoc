"""2020 Day 15: Rambunctious Recitation - gioco della memoria (sequenza di Van Eck)."""
from aoc import read_input

EXAMPLES = {"0,3,6": 436, "1,3,2": 1, "2,1,3": 10, "1,2,3": 27, "2,3,1": 78, "3,2,1": 438, "3,1,2": 1836}


def parse(text):
    return [int(value) for value in text.strip().split(",")]


def spoken_number(starting, turns):
    """Numero pronunciato al turno `turns`.
    Si ricorda per ogni numero l'ultimo turno in cui è stato detto (escluso il turno
    corrente): il prossimo numero è la distanza da quella volta, oppure 0 se è nuovo.
    Ogni numero detto è minore di `turns`, quindi basta una lista indicizzata per
    numero (0 = mai detto): per i 30 milioni di turni della parte 2 è molto più
    veloce di un dizionario."""
    last_turn = [0] * turns
    for turn, number in enumerate(starting[:-1], start=1):
        last_turn[number] = turn
    current = starting[-1]
    for turn in range(len(starting), turns):
        previous = last_turn[current]
        last_turn[current] = turn
        current = turn - previous if previous else 0
    return current


def part1(starting):
    return spoken_number(starting, 2020)


def part2(starting):
    return spoken_number(starting, 30_000_000)


if __name__ == "__main__":
    for example, expected in EXAMPLES.items():
        assert part1(parse(example)) == expected
    # Un solo esempio per la parte 2: ognuno richiede diversi secondi.
    assert part2(parse("0,3,6")) == 175594
    data = parse(read_input(15, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
