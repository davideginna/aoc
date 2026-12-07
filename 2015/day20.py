"""2015 Day 20: Infinite Elves and Infinite Houses - primo numero di casa con abbastanza regali.

L'elfo k porta regali alle case multiple di k: si usa un crivello (come quello di Eratostene)
che accumula i regali per tutte le case fino a un limite. La casa n riceve almeno 10 * n regali
(dall'elfo n), quindi la risposta è sicuramente <= obiettivo / 10 (o / 11 nella parte 2).
"""
from aoc import read_input


def parse(text):
    return int(text)


def presents_per_house(limit, presents_per_elf, houses_per_elf=None):
    """Regali ricevuti da ogni casa da 0 a limit (la casa 0 non esiste e resta a 0).
    Se `houses_per_elf` è indicato, ogni elfo si ferma dopo quel numero di case."""
    presents = [0] * (limit + 1)
    for elf in range(1, limit + 1):
        last_house = limit if houses_per_elf is None else min(limit, elf * houses_per_elf)
        for house in range(elf, last_house + 1, elf):
            presents[house] += elf * presents_per_elf
    return presents


def first_house_with(target, presents):
    return next(house for house, count in enumerate(presents) if count >= target)


def part1(target):
    return first_house_with(target, presents_per_house(target // 10, 10))


def part2(target):
    """Ogni elfo visita solo 50 case ma porta 11 regali ciascuna."""
    return first_house_with(target, presents_per_house(target // 11, 11, houses_per_elf=50))


if __name__ == "__main__":
    assert presents_per_house(9, 10)[1:] == [10, 30, 40, 70, 60, 120, 80, 150, 130]
    assert part1(130) == 8
    data = parse(read_input(20, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
