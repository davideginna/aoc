"""2017 Day 24: Electromagnetic Moat - ponti di componenti con porte compatibili."""
from aoc import read_input

EXAMPLE = "0/2\n2/2\n2/3\n3/4\n3/5\n0/1\n10/1\n9/10\n"


def parse(text):
    return [tuple(map(int, line.split("/"))) for line in text.strip().splitlines()]


def all_bridges(components, port=0, used=frozenset()):
    """Genera (lunghezza, forza) di ogni ponte che parte dalla porta `port`.
    Ricerca in profondità esaustiva: con circa 50 componenti è abbastanza veloce.
    `used` contiene gli indici dei componenti già nel ponte: si usano gli indici e non le
    tuple perché l'input può contenere componenti identici, ognuno utilizzabile una volta."""
    yield 0, 0
    for index, (a, b) in enumerate(components):
        if index in used or port not in (a, b):
            continue
        other_port = b if port == a else a
        for length, strength in all_bridges(components, other_port, used | {index}):
            yield length + 1, strength + a + b


def part1(components):
    return max(strength for _, strength in all_bridges(components))


def part2(components):
    """Il ponte più lungo; a parità di lunghezza il più forte (confronto tra tuple)."""
    return max(all_bridges(components))[1]


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 31
    assert part2(parse(EXAMPLE)) == 19
    data = parse(read_input(24, 2017))
    print("part1:", part1(data))
    print("part2:", part2(data))
