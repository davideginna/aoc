"""2023 Day 6: Wait For It - quanti tempi di carica battono il record."""
from aoc import read_input

EXAMPLE = "Time:      7  15   30\nDistance:  9  40  200\n"


def parse(text):
    """Restituisce le righe dei tempi e dei record come liste di stringhe di cifre."""
    time_line, distance_line = text.strip().splitlines()
    return time_line.split()[1:], distance_line.split()[1:]


def distance(hold, race_time):
    """Tenendo premuto `hold` ms la barca va a `hold` mm/ms per il tempo rimanente."""
    return hold * (race_time - hold)


def ways_to_win(race_time, record):
    """La distanza è una parabola simmetrica rispetto a race_time / 2 e crescente nella prima metà.
    Con una ricerca binaria si trova il primo tempo di carica che batte il record; per simmetria
    i tempi vincenti sono quelli da `first` a `race_time - first`."""
    low, high = 0, race_time // 2
    if distance(high, race_time) <= record:
        return 0  # nemmeno il tempo migliore batte il record
    while low < high:
        middle = (low + high) // 2
        if distance(middle, race_time) > record:
            high = middle
        else:
            low = middle + 1
    first = low
    return race_time - 2 * first + 1


def part1(data):
    times, records = data
    result = 1
    for race_time, record in zip(times, records):
        result *= ways_to_win(int(race_time), int(record))
    return result


def part2(data):
    """Gli spazi tra i numeri vanno ignorati: c'è un'unica gara."""
    times, records = data
    return ways_to_win(int("".join(times)), int("".join(records)))


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 288
    assert part2(parse(EXAMPLE)) == 71503
    data = parse(read_input(6, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
