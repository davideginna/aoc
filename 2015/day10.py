"""2015 Day 10: Elves Look, Elves Say - sequenza look-and-say."""
from itertools import groupby

from aoc import read_input


def look_and_say(digits):
    """Sostituisce ogni gruppo di cifre uguali con (lunghezza del gruppo, cifra)."""
    return "".join(f"{len(list(group))}{digit}" for digit, group in groupby(digits))


def apply_times(digits, times):
    for _ in range(times):
        digits = look_and_say(digits)
    return digits


def part1(digits):
    return len(apply_times(digits, 40))


def part2(digits):
    return len(apply_times(digits, 50))


if __name__ == "__main__":
    assert [look_and_say(s) for s in ["1", "11", "21", "1211", "111221"]] == [
        "11", "21", "1211", "111221", "312211"]
    data = read_input(10, 2015).strip()
    print("part1:", part1(data))
    print("part2:", part2(data))
