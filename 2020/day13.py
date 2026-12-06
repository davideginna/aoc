"""2020 Day 13: Shuttle Search - prossimo autobus in partenza."""
from aoc import read_input

EXAMPLE = "939\n7,13,x,x,59,x,31,19\n"


def parse(text):
    """Restituisce (orario di arrivo, lista di (posizione, id autobus)) ignorando le 'x'."""
    first_line, second_line = text.split()
    buses = [(offset, int(bus)) for offset, bus in enumerate(second_line.split(",")) if bus != "x"]
    return int(first_line), buses


def part1(data):
    arrival, buses = data
    # Attesa per un autobus con periodo `bus`: quanto manca al prossimo multiplo.
    wait, bus = min((-arrival % bus, bus) for _, bus in buses)
    return wait * bus


def earliest_aligned_timestamp(buses):
    """Minimo t tale che (t + posizione) sia multiplo dell'id di ogni autobus.
    Setaccio (teorema cinese del resto): trovato un t valido per i primi autobus,
    si avanza di passi pari al prodotto dei loro id, così i vincoli già soddisfatti
    restano veri. Ipotesi: gli id sono a due a due coprimi (nell'input sono numeri
    primi), altrimenti il passo andrebbe calcolato con il minimo comune multiplo."""
    timestamp, step = 0, 1
    for offset, bus in buses:
        while (timestamp + offset) % bus != 0:
            timestamp += step
        step *= bus
    return timestamp


def part2(data):
    _, buses = data
    return earliest_aligned_timestamp(buses)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 295
    assert part2(parse(EXAMPLE)) == 1068781
    assert part2(parse("0\n17,x,13,19")) == 3417
    assert part2(parse("0\n67,7,59,61")) == 754018
    assert part2(parse("0\n67,x,7,59,61")) == 779210
    assert part2(parse("0\n67,7,x,59,61")) == 1261476
    assert part2(parse("0\n1789,37,47,1889")) == 1202161486
    data = parse(read_input(13, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
