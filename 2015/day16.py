"""2015 Day 16: Aunt Sue - quale zia corrisponde all'analisi del regalo."""
from aoc import read_input

ANALYSIS = {
    "children": 3, "cats": 7, "samoyeds": 2, "pomeranians": 3, "akitas": 0,
    "vizslas": 0, "goldfish": 5, "trees": 3, "cars": 2, "perfumes": 1,
}


def parse(text):
    """Restituisce {numero zia: {oggetto: quantità}} con i soli oggetti ricordati."""
    aunts = {}
    for line in text.strip().splitlines():
        name, things = line.split(": ", 1)
        number = int(name.split()[1])
        aunts[number] = {key: int(value)
                         for key, value in (item.split(": ") for item in things.split(", "))}
    return aunts


def matches_exactly(things):
    return all(ANALYSIS[key] == value for key, value in things.items())


def matches_with_ranges(things):
    """Per cats e trees l'analisi indica un minimo (escluso), per pomeranians e
    goldfish un massimo (escluso); gli altri valori sono esatti."""
    for key, value in things.items():
        if key in ("cats", "trees"):
            ok = value > ANALYSIS[key]
        elif key in ("pomeranians", "goldfish"):
            ok = value < ANALYSIS[key]
        else:
            ok = value == ANALYSIS[key]
        if not ok:
            return False
    return True


def find_aunt(aunts, matches):
    """Unica zia i cui oggetti ricordati sono compatibili con l'analisi."""
    candidates = [number for number, things in aunts.items() if matches(things)]
    assert len(candidates) == 1, candidates
    return candidates[0]


def part1(aunts):
    return find_aunt(aunts, matches_exactly)


def part2(aunts):
    return find_aunt(aunts, matches_with_ranges)


if __name__ == "__main__":
    # Il testo non fornisce esempi con risposta: l'assert in find_aunt verifica l'unicità.
    assert matches_exactly({"cats": 7, "cars": 2}) and not matches_exactly({"cats": 6})
    assert matches_with_ranges({"cats": 8, "goldfish": 4}) and not matches_with_ranges({"cats": 7})
    data = parse(read_input(16, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
