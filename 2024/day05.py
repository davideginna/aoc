"""2024 Day 5: Print Queue - aggiornamenti che rispettano regole di precedenza."""
from functools import cmp_to_key

from aoc import read_input

EXAMPLE = """47|53
97|13
97|61
97|47
75|29
61|13
75|53
29|13
97|29
53|29
61|53
97|53
61|29
47|13
75|47
97|75
47|61
75|61
47|29
75|13
53|13

75,47,61,53,29
97,61,53,29,13
75,29,13
75,97,47,61,53
61,13,29
97,13,75,29,47
"""


def parse(text):
    rules_block, updates_block = text.strip().split("\n\n")
    rules = {tuple(map(int, line.split("|"))) for line in rules_block.splitlines()}
    updates = [list(map(int, line.split(","))) for line in updates_block.splitlines()]
    return rules, updates


def sort_by_rules(update, rules):
    """Le regole coprono tutte le coppie di pagine di un aggiornamento,
    quindi si possono usare direttamente come comparatore."""
    def compare(a, b):
        if (a, b) in rules:
            return -1
        if (b, a) in rules:
            return 1
        return 0
    return sorted(update, key=cmp_to_key(compare))


def part1(data):
    rules, updates = data
    return sum(u[len(u) // 2] for u in updates if sort_by_rules(u, rules) == u)


def part2(data):
    rules, updates = data
    total = 0
    for update in updates:
        ordered = sort_by_rules(update, rules)
        if ordered != update:
            total += ordered[len(ordered) // 2]
    return total


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 143
    assert part2(parse(EXAMPLE)) == 123
    data = parse(read_input(5, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
