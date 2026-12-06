"""2017 Day 17: Spinlock - buffer circolare con inserimenti a passo fisso."""
from aoc import read_input


def parse(text):
    return int(text.strip())


def part1(step):
    buffer = [0]
    position = 0
    for value in range(1, 2018):
        position = (position + step) % len(buffer) + 1
        buffer.insert(position, value)
    return buffer[(position + 1) % len(buffer)]


def part2(step):
    """Lo 0 resta sempre in posizione 0, quindi il valore che lo segue è l'ultimo
    inserito in posizione 1: basta simulare solo la posizione, senza costruire il buffer."""
    position = 0
    value_after_zero = None
    for value in range(1, 50_000_001):
        position = (position + step) % value + 1  # il buffer contiene `value` elementi
        if position == 1:
            value_after_zero = value
    return value_after_zero


if __name__ == "__main__":
    assert part1(3) == 638
    step = parse(read_input(17, 2017))
    print("part1:", part1(step))
    print("part2:", part2(step))
