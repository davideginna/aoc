"""2023 Day 19: Aplenty - workflow di regole che accettano o rifiutano pezzi.

Parte 2: invece di provare tutte le 4000^4 combinazioni si propagano intervalli
di valori (uno per categoria x, m, a, s) attraverso i workflow: ogni regola
divide l'intervallo corrente in una parte che la soddisfa (inviata alla
destinazione) e una che prosegue con la regola successiva.
"""
import math

from aoc import read_input

EXAMPLE = """px{a<2006:qkq,m>2090:A,rfg}
pv{a>1716:R,A}
lnx{m>1548:A,A}
rfg{s<537:gd,x>2440:R,A}
qs{s>3448:A,lnx}
qkq{x<1416:A,crn}
crn{x>2662:A,R}
in{s<1351:px,qqz}
qqz{s>2770:qs,m<1801:hdj,R}
gd{a>3333:R,R}
hdj{m>838:A,pv}

{x=787,m=2655,a=1222,s=2876}
{x=1679,m=44,a=2067,s=496}
{x=2036,m=264,a=79,s=2244}
{x=2461,m=1339,a=466,s=291}
{x=2127,m=1623,a=2188,s=1013}
"""


def parse(text):
    """Restituisce (workflows, parts).

    workflows: nome -> (lista di regole (categoria, operatore, valore, destinazione), destinazione finale)
    parts: lista di dizionari categoria -> valore
    """
    workflow_block, parts_block = text.strip().split("\n\n")
    workflows = {}
    for line in workflow_block.splitlines():
        name, body = line.rstrip("}").split("{")
        *rule_texts, fallback = body.split(",")
        rules = []
        for rule in rule_texts:
            condition, target = rule.split(":")
            rules.append((condition[0], condition[1], int(condition[2:]), target))
        workflows[name] = (rules, fallback)
    parts = []
    for line in parts_block.splitlines():
        fields = line.strip("{}").split(",")
        parts.append({key: int(value) for key, value in (f.split("=") for f in fields)})
    return workflows, parts


def is_accepted(workflows, part):
    name = "in"
    while name not in ("A", "R"):
        rules, name_if_no_match = workflows[name]
        name = name_if_no_match
        for category, operator, value, target in rules:
            if (part[category] < value) if operator == "<" else (part[category] > value):
                name = target
                break
    return name == "A"


def split_range(low, high, operator, value):
    """Divide l'intervallo chiuso [low, high] in (parte che soddisfa, parte che non soddisfa).
    Una parte vuota vale None."""
    if operator == "<":
        matching, rest = (low, min(high, value - 1)), (max(low, value), high)
    else:
        matching, rest = (max(low, value + 1), high), (low, min(high, value))
    return (matching if matching[0] <= matching[1] else None,
            rest if rest[0] <= rest[1] else None)


def count_accepted(workflows, name, ranges):
    """Numero di combinazioni in 'ranges' (categoria -> (min, max)) accettate partendo da 'name'."""
    if name == "R":
        return 0
    if name == "A":
        return math.prod(high - low + 1 for low, high in ranges.values())
    rules, fallback = workflows[name]
    total = 0
    for category, operator, value, target in rules:
        matching, rest = split_range(*ranges[category], operator, value)
        if matching:
            total += count_accepted(workflows, target, {**ranges, category: matching})
        if not rest:
            return total
        ranges = {**ranges, category: rest}
    return total + count_accepted(workflows, fallback, ranges)


def part1(data):
    workflows, parts = data
    return sum(sum(part.values()) for part in parts if is_accepted(workflows, part))


def part2(data):
    workflows, _ = data
    return count_accepted(workflows, "in", {category: (1, 4000) for category in "xmas"})


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 19114
    assert part2(parse(EXAMPLE)) == 167409079868000
    data = parse(read_input(19, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
