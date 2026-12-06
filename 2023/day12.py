"""2023 Day 12: Hot Springs - numero di disposizioni delle molle compatibili con i gruppi
(parte 2: record 'srotolati' cinque volte, gestiti grazie alla memoizzazione)."""
from functools import cache

from aoc import read_input

DAY = 12
EXAMPLE = """???.### 1,1,3
.??..??...?##. 1,1,3
?#?#?#?#?#?#?#? 1,3,1,6
????.#...#... 4,1,1
????.######..#####. 1,6,5
?###???????? 3,2,1
"""


def parse(text):
    records = []
    for line in text.strip().splitlines():
        springs, groups = line.split()
        records.append((springs, tuple(map(int, groups.split(",")))))
    return records


@cache
def count_arrangements(springs, groups):
    """Programmazione dinamica (memoizzata) sul primo carattere:
    - '.' si salta;
    - '#' deve iniziare il primo gruppo: servono `groups[0]` caratteri non '.' seguiti
      da un carattere non '#' (o dalla fine della stringa);
    - '?' è la somma dei due casi precedenti."""
    if not springs:
        return 1 if not groups else 0
    first = springs[0]
    total = 0
    if first in ".?":
        total += count_arrangements(springs[1:], groups)
    if first in "#?" and groups:
        size = groups[0]
        fits = len(springs) >= size and "." not in springs[:size]
        if fits and (len(springs) == size or springs[size] != "#"):
            total += count_arrangements(springs[size + 1:], groups[1:])
    return total


def part1(records):
    return sum(count_arrangements(springs, groups) for springs, groups in records)


def unfold(springs, groups):
    """Cinque copie delle molle separate da '?' e cinque copie dei gruppi."""
    return "?".join([springs] * 5), groups * 5


def part2(records):
    return sum(count_arrangements(*unfold(springs, groups)) for springs, groups in records)


if __name__ == "__main__":
    assert [count_arrangements(s, g) for s, g in parse(EXAMPLE)] == [1, 4, 1, 1, 4, 10]
    assert part1(parse(EXAMPLE)) == 21
    assert part2(parse(EXAMPLE)) == 525152
    data = parse(read_input(DAY, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
