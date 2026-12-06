"""2021 Day 18: Snailfish - somma di numeri annidati con riduzione (explode/split).

Un numero snailfish è rappresentato come lista Python annidata [sinistra, destra],
dove ogni elemento è un int o un'altra coppia. Le funzioni non modificano l'input:
restituiscono sempre nuove strutture.
"""
import json
from functools import reduce
from itertools import permutations

from aoc import read_input

EXAMPLE = """[[[0,[5,8]],[[1,7],[9,6]]],[[4,[1,2]],[[1,4],2]]]
[[[5,[2,8]],4],[5,[[9,9],0]]]
[6,[[[6,2],[5,6]],[[7,6],[4,7]]]]
[[[6,[0,7]],[0,9]],[4,[9,[9,0]]]]
[[[7,[6,4]],[3,[1,3]]],[[[5,5],1],9]]
[[6,[[7,3],[3,2]]],[[[3,8],[5,7]],4]]
[[[[5,4],[7,7]],8],[[8,3],8]]
[[9,3],[[9,9],[6,[4,9]]]]
[[2,[[7,7],7]],[[5,8],[[9,3],[0,2]]]]
[[[[5,2],5],[8,[3,7]]],[[5,[7,5]],[4,4]]]
"""


def parse(text):
    return [json.loads(line) for line in text.strip().splitlines()]


def add_to_leftmost(number, value):
    """Somma value al numero regolare più a sinistra di number."""
    if isinstance(number, int):
        return number + value
    left, right = number
    return [add_to_leftmost(left, value), right]


def add_to_rightmost(number, value):
    """Somma value al numero regolare più a destra di number."""
    if isinstance(number, int):
        return number + value
    left, right = number
    return [left, add_to_rightmost(right, value)]


def explode(number, depth=0):
    """Fa esplodere la prima coppia annidata dentro 4 coppie (se c'è).

    Restituisce (esploso?, nuovo numero, valore da propagare a sinistra, valore da propagare a destra).
    I valori da propagare vengono consumati risalendo la ricorsione, appena esiste
    un fratello dal lato giusto in cui aggiungerli.
    """
    if isinstance(number, int):
        return False, number, 0, 0
    left, right = number
    if depth == 4:
        # Nel testo le coppie a profondità 4 sono sempre fatte di due numeri regolari.
        return True, 0, left, right
    exploded, new_left, carry_left, carry_right = explode(left, depth + 1)
    if exploded:
        return True, [new_left, add_to_leftmost(right, carry_right)], carry_left, 0
    exploded, new_right, carry_left, carry_right = explode(right, depth + 1)
    if exploded:
        return True, [add_to_rightmost(left, carry_left), new_right], 0, carry_right
    return False, number, 0, 0


def split(number):
    """Divide il primo numero regolare >= 10 in una coppia. Restituisce (diviso?, nuovo numero)."""
    if isinstance(number, int):
        if number >= 10:
            return True, [number // 2, (number + 1) // 2]
        return False, number
    left, right = number
    was_split, new_left = split(left)
    if was_split:
        return True, [new_left, right]
    was_split, new_right = split(right)
    return was_split, [left, new_right]


def reduce_number(number):
    """Applica explode finché possibile, poi un singolo split, e ricomincia."""
    while True:
        exploded, number, _, _ = explode(number)
        if exploded:
            continue
        was_split, number = split(number)
        if not was_split:
            return number


def add(a, b):
    return reduce_number([a, b])


def magnitude(number):
    if isinstance(number, int):
        return number
    left, right = number
    return 3 * magnitude(left) + 2 * magnitude(right)


def part1(numbers):
    return magnitude(reduce(add, numbers))


def part2(numbers):
    """La somma non è commutativa: si provano tutte le coppie ordinate di numeri distinti."""
    return max(magnitude(add(a, b)) for a, b in permutations(numbers, 2))


if __name__ == "__main__":
    assert reduce(add, parse("[[[[4,3],4],4],[7,[[8,4],9]]]\n[1,1]")) == json.loads(
        "[[[[0,7],4],[[7,8],[6,0]]],[8,1]]"
    )
    assert part1(parse(EXAMPLE)) == 4140
    assert part2(parse(EXAMPLE)) == 3993
    data = parse(read_input(18, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
