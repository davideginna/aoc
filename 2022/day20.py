"""2022 Day 20: Grove Positioning System - "mescolare" una lista circolare di numeri.

La lista contiene valori duplicati, quindi si mescolano gli *indici originali* e non i valori.
Spostare un elemento di `value` posizioni in una lista circolare di n elementi equivale
a spostarlo di `value % (n - 1)`, perché l'elemento stesso viene tolto prima di reinserirlo.
"""
from aoc import read_input

EXAMPLE = "1\n2\n-3\n3\n-2\n0\n4\n"

DECRYPTION_KEY = 811589153


def parse(text):
    return [int(line) for line in text.split()]


def mix(numbers, rounds=1):
    """Restituisce i numeri nell'ordine finale dopo `rounds` mescolamenti."""
    order = list(range(len(numbers)))  # order[posizione] = indice originale
    for _ in range(rounds):
        for original_index, value in enumerate(numbers):
            position = order.index(original_index)
            order.pop(position)
            new_position = (position + value) % len(order)
            order.insert(new_position, original_index)
    return [numbers[i] for i in order]


def grove_coordinates(mixed):
    zero = mixed.index(0)
    return sum(mixed[(zero + offset) % len(mixed)] for offset in (1000, 2000, 3000))


def part1(numbers):
    return grove_coordinates(mix(numbers))


def part2(numbers):
    decrypted = [n * DECRYPTION_KEY for n in numbers]
    return grove_coordinates(mix(decrypted, rounds=10))


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 3
    assert part2(parse(EXAMPLE)) == 1623178306
    data = parse(read_input(20, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
