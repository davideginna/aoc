"""2020 Day 7: Handy Haversacks - regole di contenimento tra borse colorate."""
import re

from aoc import read_input

EXAMPLE = """light red bags contain 1 bright white bag, 2 muted yellow bags.
dark orange bags contain 3 bright white bags, 4 muted yellow bags.
bright white bags contain 1 shiny gold bag.
muted yellow bags contain 2 shiny gold bags, 9 faded blue bags.
shiny gold bags contain 1 dark olive bag, 2 vibrant plum bags.
dark olive bags contain 3 faded blue bags, 4 dotted black bags.
vibrant plum bags contain 5 faded blue bags, 6 dotted black bags.
faded blue bags contain no other bags.
dotted black bags contain no other bags.
"""

DEEP_EXAMPLE = """shiny gold bags contain 2 dark red bags.
dark red bags contain 2 dark orange bags.
dark orange bags contain 2 dark yellow bags.
dark yellow bags contain 2 dark green bags.
dark green bags contain 2 dark blue bags.
dark blue bags contain 2 dark violet bags.
dark violet bags contain no other bags.
"""

MY_BAG = "shiny gold"
CONTENT_PATTERN = re.compile(r"(\d+) (\w+ \w+) bags?")


def parse(text):
    """Restituisce {colore: {colore contenuto: quantità}}."""
    rules = {}
    for line in text.strip().splitlines():
        outer, contents = line.split(" bags contain ")
        rules[outer] = {color: int(count) for count, color in CONTENT_PATTERN.findall(contents)}
    return rules


def can_contain(rules, outer, target, memo):
    """True se la borsa outer contiene (anche indirettamente) target. memo evita di ricalcolare."""
    if outer not in memo:
        memo[outer] = any(
            inner == target or can_contain(rules, inner, target, memo) for inner in rules[outer]
        )
    return memo[outer]


def part1(rules):
    memo = {}
    return sum(can_contain(rules, color, MY_BAG, memo) for color in rules)


def count_inside(rules, outer):
    """Numero totale di borse contenute in outer (esclusa outer stessa).
    Le regole formano un grafo aciclico, quindi la ricorsione termina."""
    return sum(count * (1 + count_inside(rules, inner)) for inner, count in rules[outer].items())


def part2(rules):
    return count_inside(rules, MY_BAG)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 4
    assert part2(parse(EXAMPLE)) == 32
    assert part2(parse(DEEP_EXAMPLE)) == 126
    data = parse(read_input(7, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
