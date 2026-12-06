"""2019 Day 4: Secure Container - password a 6 cifre in un intervallo.

L'intervallo è piccolo (centinaia di migliaia di numeri): basta provarli tutti.
"""
from aoc import read_input


def parse(text):
    low, high = text.strip().split("-")
    return int(low), int(high)


def is_non_decreasing(password):
    return all(a <= b for a, b in zip(password, password[1:]))


def group_lengths(password):
    """Lunghezze dei gruppi di cifre uguali consecutive, es. "112333" -> [2, 1, 3]."""
    lengths = [1]
    for previous, current in zip(password, password[1:]):
        if current == previous:
            lengths[-1] += 1
        else:
            lengths.append(1)
    return lengths


def is_valid(password):
    return is_non_decreasing(password) and max(group_lengths(password)) >= 2


def is_valid_strict(password):
    """Come is_valid, ma serve almeno un gruppo di esattamente due cifre uguali."""
    return is_non_decreasing(password) and 2 in group_lengths(password)


def part1(bounds):
    low, high = bounds
    return sum(is_valid(str(n)) for n in range(low, high + 1))


def part2(bounds):
    low, high = bounds
    return sum(is_valid_strict(str(n)) for n in range(low, high + 1))


if __name__ == "__main__":
    assert is_valid("111111") and not is_valid("223450") and not is_valid("123789")
    assert is_valid_strict("112233") and not is_valid_strict("123444") and is_valid_strict("111122")
    data = parse(read_input(4, 2019))
    print("part1:", part1(data))
    print("part2:", part2(data))
