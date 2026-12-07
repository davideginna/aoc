"""2018 Day 14: Chocolate Charts - tabellone di ricette generato da due elfi."""
from aoc import read_input

# (numero di ricette, dieci cifre successive) dal testo
EXAMPLES_PART1 = [(9, "5158916779"), (5, "0124515891"), (18, "9251071085"), (2018, "5941429882")]


def parse(text):
    return text.strip()


def generate_scores():
    """Genera all'infinito i punteggi del tabellone, una cifra alla volta.

    Ogni passo: si sommano i punteggi delle ricette correnti dei due elfi, si aggiungono
    le cifre della somma (una o due) e ogni elfo avanza di 1 + il proprio punteggio.
    """
    scores = [3, 7]
    yield 3
    yield 7
    elf1, elf2 = 0, 1
    while True:
        total = scores[elf1] + scores[elf2]
        new_digits = [1, total - 10] if total >= 10 else [total]
        for digit in new_digits:
            scores.append(digit)
            yield digit
        elf1 = (elf1 + 1 + scores[elf1]) % len(scores)
        elf2 = (elf2 + 1 + scores[elf2]) % len(scores)


def part1(puzzle_input):
    recipes = int(puzzle_input)
    digits = []
    for digit in generate_scores():
        digits.append(digit)
        if len(digits) == recipes + 10:
            return "".join(map(str, digits[recipes:]))


def part2(puzzle_input):
    """Quante ricette precedono la prima comparsa della sequenza di cifre dell'input.

    Si confrontano le ultime cifre generate dopo ogni nuova cifra, così non si perde una
    comparsa che termina con la prima delle due cifre aggiunte in un passo.
    """
    target = [int(ch) for ch in puzzle_input]
    length = len(target)
    recent = []
    count = 0
    for digit in generate_scores():
        recent.append(digit)
        count += 1
        if len(recent) > length:
            recent.pop(0)
        if recent == target:
            return count - length


if __name__ == "__main__":
    for example_recipes, expected in EXAMPLES_PART1:
        assert part1(str(example_recipes)) == expected
    assert part2("51589") == 9
    assert part2("01245") == 5
    assert part2("92510") == 18
    assert part2("59414") == 2018
    data = parse(read_input(14, 2018))
    print("part1:", part1(data))
    print("part2:", part2(data))
