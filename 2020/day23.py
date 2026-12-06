"""2020 Day 23: Crab Cups - mosse su un cerchio di tazze.

Il cerchio è una lista concatenata implicita: next_cup[c] è l'etichetta della tazza che
segue la tazza c in senso orario. Così ogni mossa costa O(1), indispensabile per i
10 milioni di mosse della parte 2.
"""
from aoc import read_input

EXAMPLE = "389125467"


def parse(text):
    return [int(ch) for ch in text.strip()]


def build_circle(cups):
    """Lista next_cup (indice 0 inutilizzato) per le tazze nell'ordine dato, chiuse a cerchio."""
    next_cup = [0] * (len(cups) + 1)
    for cup, following in zip(cups, cups[1:] + cups[:1]):
        next_cup[cup] = following
    return next_cup


def play(cups, moves):
    """Esegue le mosse e restituisce next_cup finale."""
    next_cup = build_circle(cups)
    highest = len(cups)
    current = cups[0]
    for _ in range(moves):
        # Raccoglie le tre tazze dopo quella corrente.
        first = next_cup[current]
        second = next_cup[first]
        third = next_cup[second]
        next_cup[current] = next_cup[third]

        # Destinazione: etichetta più bassa successiva (ciclica) non tra quelle raccolte.
        destination = current - 1 or highest
        while destination in (first, second, third):
            destination = destination - 1 or highest

        # Reinserisce le tre tazze subito dopo la destinazione.
        next_cup[third] = next_cup[destination]
        next_cup[destination] = first
        current = next_cup[current]
    return next_cup


def labels_after_cup_one(next_cup):
    labels = []
    cup = next_cup[1]
    while cup != 1:
        labels.append(str(cup))
        cup = next_cup[cup]
    return "".join(labels)


def part1(cups, moves=100):
    return labels_after_cup_one(play(cups, moves))



def part2(cups):
    all_cups = cups + list(range(len(cups) + 1, 1_000_000 + 1))
    next_cup = play(all_cups, 10_000_000)
    first = next_cup[1]
    return first * next_cup[first]


if __name__ == "__main__":
    assert part1(parse(EXAMPLE), moves=10) == "92658374"
    assert part1(parse(EXAMPLE)) == "67384529"
    assert part2(parse(EXAMPLE)) == 149245887792
    data = parse(read_input(23, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
