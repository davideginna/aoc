"""2017 Day 15: Dueling Generators - due generatori congruenziali confrontati sui 16 bit bassi.

Simulazione diretta: decine di milioni di passi, quindi è il giorno più lento (decine di secondi).
Per contenere i tempi, l'esempio completo da 40 milioni di coppie non viene ricalcolato:
si verificano le prime 5 coppie mostrate nel testo (una sola corrispondenza, la terza).
L'esempio della parte 2 (5 milioni di coppie) invece è verificato per intero."""
import re

from aoc import read_input

FACTOR_A = 16807
FACTOR_B = 48271
MODULUS = 2147483647
LOW_16_BITS = 0xFFFF


def parse(text):
    start_a, start_b = (int(n) for n in re.findall(r"\d+", text))
    return start_a, start_b


def generator(value, factor, multiple_of=1):
    """Genera i valori successivi, consegnando solo quelli multipli di `multiple_of` (parte 2)."""
    while True:
        value = value * factor % MODULUS
        if value % multiple_of == 0:
            yield value


def count_matches(values_a, values_b, pairs):
    """Conta quante delle prime `pairs` coppie hanno gli stessi 16 bit bassi."""
    matches = 0
    for _ in range(pairs):
        if next(values_a) & LOW_16_BITS == next(values_b) & LOW_16_BITS:
            matches += 1
    return matches


def part1(starts):
    start_a, start_b = starts
    return count_matches(generator(start_a, FACTOR_A), generator(start_b, FACTOR_B), 40_000_000)


def part2(starts):
    """Come la parte 1, ma A consegna solo multipli di 4, B solo multipli di 8, su 5 milioni di coppie."""
    start_a, start_b = starts
    values_a = generator(start_a, FACTOR_A, multiple_of=4)
    values_b = generator(start_b, FACTOR_B, multiple_of=8)
    return count_matches(values_a, values_b, 5_000_000)


if __name__ == "__main__":
    example_a, example_b = generator(65, FACTOR_A), generator(8921, FACTOR_B)
    assert count_matches(example_a, example_b, 5) == 1
    picky_a, picky_b = generator(65, FACTOR_A, multiple_of=4), generator(8921, FACTOR_B, multiple_of=8)
    assert count_matches(picky_a, picky_b, 1055) == 0  # la prima corrispondenza è la coppia 1056
    assert part2((65, 8921)) == 309
    data = parse(read_input(15, 2017))
    print("part1:", part1(data))
    print("part2:", part2(data))
