"""2015 Day 13: Knights of the Dinner Table - disposizione ottimale attorno a un tavolo rotondo.

Gli ospiti sono pochi (8): si fissa il primo ospite (il tavolo è circolare, le rotazioni
sono equivalenti) e si provano tutte le permutazioni degli altri.
"""
from itertools import permutations

from aoc import read_input

EXAMPLE = """Alice would gain 54 happiness units by sitting next to Bob.
Alice would lose 79 happiness units by sitting next to Carol.
Alice would lose 2 happiness units by sitting next to David.
Bob would gain 83 happiness units by sitting next to Alice.
Bob would lose 7 happiness units by sitting next to Carol.
Bob would lose 63 happiness units by sitting next to David.
Carol would lose 62 happiness units by sitting next to Alice.
Carol would gain 60 happiness units by sitting next to Bob.
Carol would gain 55 happiness units by sitting next to David.
David would gain 46 happiness units by sitting next to Alice.
David would lose 7 happiness units by sitting next to Bob.
David would gain 41 happiness units by sitting next to Carol.
"""


def parse(text):
    """Restituisce {(persona, vicino): variazione di felicità}."""
    happiness = {}
    for line in text.strip().splitlines():
        words = line.rstrip(".").split()
        person, sign, amount, neighbour = words[0], words[2], int(words[3]), words[-1]
        happiness[person, neighbour] = amount if sign == "gain" else -amount
    return happiness


def total_happiness(table, happiness):
    """Somma delle variazioni per ogni coppia di vicini, in entrambe le direzioni."""
    pairs = zip(table, table[1:] + table[:1])
    return sum(happiness[a, b] + happiness[b, a] for a, b in pairs)


def best_arrangement(happiness):
    first, *others = sorted({person for person, _ in happiness})
    return max(total_happiness((first,) + rest, happiness) for rest in permutations(others))


def part1(happiness):
    return best_arrangement(happiness)


def part2(happiness):
    """Si aggiunge "me stesso", con variazione 0 verso chiunque e da chiunque."""
    guests = {person for person, _ in happiness}
    with_me = dict(happiness)
    for guest in guests:
        with_me["me", guest] = with_me[guest, "me"] = 0
    return best_arrangement(with_me)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 330
    data = parse(read_input(13, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
