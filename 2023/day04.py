"""2023 Day 4: Scratchcards - numeri vincenti dei gratta e vinci."""
from aoc import read_input

EXAMPLE = """Card 1: 41 48 83 86 17 | 83 86  6 31 17  9 48 53
Card 2: 13 32 20 16 61 | 61 30 68 82 17 32 24 19
Card 3:  1 21 53 59 44 | 69 82 63 72 16 21 14  1
Card 4: 41 92 73 84 69 | 59 84 76 51 58  5 54 83
Card 5: 87 83 26 28 32 | 88 30 70 12 93 22 82 36
Card 6: 31 18 13 56 72 | 74 77 10 23 35 67 36 11
"""


def parse(text):
    """Restituisce, per ogni carta in ordine, quanti dei suoi numeri sono vincenti."""
    match_counts = []
    for line in text.strip().splitlines():
        winning, mine = line.split(":")[1].split("|")
        match_counts.append(len(set(winning.split()) & set(mine.split())))
    return match_counts


def part1(match_counts):
    return sum(2 ** (n - 1) for n in match_counts if n > 0)


def part2(match_counts):
    """Si scorrono le carte in ordine: ogni copia di una carta vinta si aggiunge solo
    a carte successive, quindi quando arriviamo a una carta il suo numero di copie è definitivo."""
    copies = [1] * len(match_counts)
    for i, matches in enumerate(match_counts):
        for j in range(i + 1, i + 1 + matches):
            copies[j] += copies[i]
    return sum(copies)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 13
    assert part2(parse(EXAMPLE)) == 30
    data = parse(read_input(4, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
