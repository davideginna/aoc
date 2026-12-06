"""2018 Day 5: Alchemical Reduction - reazioni tra unità di polarità opposta."""
from aoc import read_input

EXAMPLE = "dabAcCaCBAcCcaDA"


def parse(text):
    return text.strip()


def react(polymer):
    """Riduce completamente il polimero con uno stack: ogni unità annulla la precedente se è la
    stessa lettera con maiuscola/minuscola opposta. Lineare invece di ripetere le scansioni."""
    stack = []
    for unit in polymer:
        if stack and stack[-1] != unit and stack[-1].lower() == unit.lower():
            stack.pop()
        else:
            stack.append(unit)
    return "".join(stack)


def part1(polymer):
    return len(react(polymer))


def part2(polymer):
    """Prova a eliminare ogni tipo di unità. Si parte dal polimero già ridotto: le reazioni
    avvenute non dipendono dalle unità rimosse, quindi il risultato è lo stesso ma più veloce."""
    reduced = react(polymer)
    unit_types = set(reduced.lower())
    return min(
        len(react(reduced.replace(unit, "").replace(unit.upper(), "")))
        for unit in unit_types
    )


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 10
    assert part2(parse(EXAMPLE)) == 4
    data = parse(read_input(5, 2018))
    print("part1:", part1(data))
    print("part2:", part2(data))
