"""2026 Day 8: Word Pass

The input gives a seed string and the position/length of the password.

The seed is extended step by step: on step N (N = 1, 2, ...) the N letters
starting at the N-th letter (1-based) are appended to the end in reverse order.

Part 1: extend the seed until it contains the password, then read it.
Part 2: same, but the start is shifted by 10^14: too long to build, so each
letter is traced back through the copies to its origin in the seed.
"""
from math import isqrt

from aoc import read_input


def parse_parameters(text: str) -> tuple[str, int, int]:
    """Return (seed, password start (1-based), password length)."""
    values = {}
    for line in text.splitlines():
        if line.strip():
            key, value = line.split(":")
            values[key.strip()] = value.strip()
    return values["Seed"], int(values["Password start"]), int(values["Password length"])


def extend(seed: str, min_length: int) -> str:
    """Apply the extension steps until the string has at least min_length letters.

    The input is small enough that a plain list simulation is instant: each
    step N adds N letters, so roughly sqrt(2 * min_length) steps are needed.
    """
    letters = list(seed)
    step = 1
    while len(letters) < min_length:
        # Letters step..2*step-1 in 1-based terms = indices step-1..2*step-2.
        start = step - 1
        letters.extend(reversed(letters[start:start + step]))
        step += 1
    return "".join(letters)


def part1(seed: str, start: int, length: int) -> str:
    end = start - 1 + length
    return extend(seed, end)[start - 1:end]


def length_before_step(seed_length: int, step: int) -> int:
    """Length of the string just before step `step` runs (steps 1..step-1 done)."""
    return seed_length + (step - 1) * step // 2


def letter_at(seed: str, index: int) -> str:
    """Letter at 0-based `index` of the extended string, without building it.

    Step N appends the reverse of indices N-1 .. 2N-2, so a letter appended
    by step N at offset j (0-based, within that step's block) is a copy of
    the letter at index 2N-2-j. That index is far smaller (about sqrt(2 *
    index)), so following copies back reaches the seed in a few hops.
    """
    while index >= len(seed):
        # Find the step N whose appended block contains `index`:
        # the largest N with length_before_step(N) <= index.
        step = (isqrt(8 * (index - len(seed)) + 1) + 1) // 2
        while length_before_step(len(seed), step + 1) <= index:
            step += 1
        while length_before_step(len(seed), step) > index:
            step -= 1
        offset = index - length_before_step(len(seed), step)
        index = 2 * step - 2 - offset
    return seed[index]


PART2_START_SHIFT = 100_000_000_000_000


def part2(seed: str, start: int, length: int) -> str:
    first = start + PART2_START_SHIFT - 1
    return "".join(letter_at(seed, i) for i in range(first, first + length))


EXAMPLE = """\
Seed: abcde
Password start: 60
Password length: 8
"""


if __name__ == "__main__":
    assert extend("abcde", 71) == (
        "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc"
    )
    assert part1(*parse_parameters(EXAMPLE)) == "dceacbed"
    long_example = extend("abcde", 5000)
    assert all(letter_at("abcde", i) == long_example[i] for i in range(5000))
    assert part2(*parse_parameters(EXAMPLE)) == "edebcaac"
    data = parse_parameters(read_input(8, 2026))
    print("part1:", part1(*data))
    print("part2:", part2(*data))
