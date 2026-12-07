"""2017 Day 13: Packet Scanners - scanner che oscillano avanti e indietro.

Uno scanner di profondità `range_` torna in cima ogni 2 * (range_ - 1) picosecondi;
il pacchetto raggiunge il livello `depth` al tempo `delay + depth` e viene preso
se in quell'istante lo scanner è in cima."""
from aoc import read_input

EXAMPLE = "0: 3\n1: 2\n4: 4\n6: 4\n"


def parse(text):
    """Restituisce una lista di coppie (profondità del livello, range dello scanner)."""
    layers = []
    for line in text.strip().splitlines():
        depth, range_ = line.split(": ")
        layers.append((int(depth), int(range_)))
    return layers


def is_caught(depth, range_, delay=0):
    return (delay + depth) % (2 * (range_ - 1)) == 0


def part1(layers):
    return sum(depth * range_ for depth, range_ in layers if is_caught(depth, range_))


def part2(layers):
    """Il ritardo minimo con cui nessuno scanner prende il pacchetto (ricerca esaustiva).

    Nota: qui conta anche essere presi al livello 0, che nella parte 1 vale 0 punti."""
    delay = 0
    while any(is_caught(depth, range_, delay) for depth, range_ in layers):
        delay += 1
    return delay


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 24
    assert part2(parse(EXAMPLE)) == 10
    data = parse(read_input(13, 2017))
    print("part1:", part1(data))
    print("part2:", part2(data))
