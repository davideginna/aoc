"""2020 Day 16: Ticket Translation - validazione dei biglietti e deduzione dei campi."""
import re

from aoc import read_input

EXAMPLE = """class: 1-3 or 5-7
row: 6-11 or 33-44
seat: 13-40 or 45-50

your ticket:
7,1,14

nearby tickets:
7,3,47
40,4,50
55,2,20
38,6,12
"""
EXAMPLE_PART2 = """class: 0-1 or 4-19
row: 0-5 or 8-19
seat: 0-13 or 16-19

your ticket:
11,12,13

nearby tickets:
3,9,18
15,1,5
5,14,9
"""

RULE_PATTERN = re.compile(r"(.+): (\d+)-(\d+) or (\d+)-(\d+)")


def parse_ticket(line):
    return [int(value) for value in line.split(",")]


def parse(text):
    """Restituisce (regole, il mio biglietto, biglietti vicini).
    Le regole sono un dizionario nome -> lista di intervalli (inclusivi)."""
    rules_block, mine_block, nearby_block = text.strip().split("\n\n")
    rules = {}
    for line in rules_block.splitlines():
        name, low1, high1, low2, high2 = RULE_PATTERN.fullmatch(line).groups()
        rules[name] = [(int(low1), int(high1)), (int(low2), int(high2))]
    mine = parse_ticket(mine_block.splitlines()[1])
    nearby = [parse_ticket(line) for line in nearby_block.splitlines()[1:]]
    return rules, mine, nearby


def satisfies(value, ranges):
    return any(low <= value <= high for low, high in ranges)


def invalid_values(ticket, rules):
    """Valori che non rispettano nessuna regola."""
    return [value for value in ticket if not any(satisfies(value, r) for r in rules.values())]


def part1(data):
    rules, _, nearby = data
    return sum(sum(invalid_values(ticket, rules)) for ticket in nearby)


def field_positions(rules, tickets):
    """Associa ogni campo alla sua posizione sul biglietto.
    Per ogni campo si calcolano le posizioni compatibili con tutti i biglietti validi;
    poi si fissa ripetutamente un campo che ha una sola posizione possibile e la si
    toglie agli altri. Ipotesi (vera per esempio e input): questa eliminazione basta
    sempre a risolvere tutto senza dover tentare combinazioni."""
    columns = list(zip(*tickets))
    candidates = {
        name: {i for i, column in enumerate(columns) if all(satisfies(v, ranges) for v in column)}
        for name, ranges in rules.items()
    }
    positions = {}
    while candidates:
        name = next(n for n, options in candidates.items() if len(options) == 1)
        position = candidates.pop(name).pop()
        positions[name] = position
        for options in candidates.values():
            options.discard(position)
    return positions


def valid_tickets(rules, nearby):
    return [ticket for ticket in nearby if not invalid_values(ticket, rules)]


def part2(data):
    rules, mine, nearby = data
    positions = field_positions(rules, valid_tickets(rules, nearby))
    product = 1
    for name, position in positions.items():
        if name.startswith("departure"):
            product *= mine[position]
    return product


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 71
    # L'esempio non ha campi "departure": si verifica direttamente l'associazione.
    rules, _, nearby = parse(EXAMPLE_PART2)
    assert field_positions(rules, valid_tickets(rules, nearby)) == {"row": 0, "class": 1, "seat": 2}
    data = parse(read_input(16, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
