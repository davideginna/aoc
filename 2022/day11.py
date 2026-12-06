"""2022 Day 11: Monkey in the Middle - scimmie che si lanciano oggetti."""
import math
import re

from aoc import read_input

EXAMPLE = """Monkey 0:
  Starting items: 79, 98
  Operation: new = old * 19
  Test: divisible by 23
    If true: throw to monkey 2
    If false: throw to monkey 3

Monkey 1:
  Starting items: 54, 65, 75, 74
  Operation: new = old + 6
  Test: divisible by 19
    If true: throw to monkey 2
    If false: throw to monkey 0

Monkey 2:
  Starting items: 79, 60, 97
  Operation: new = old * old
  Test: divisible by 13
    If true: throw to monkey 1
    If false: throw to monkey 3

Monkey 3:
  Starting items: 74
  Operation: new = old + 3
  Test: divisible by 17
    If true: throw to monkey 0
    If false: throw to monkey 1
"""


class Monkey:
    def __init__(self, items, operator, operand, divisor, target_if_true, target_if_false):
        self.items = items
        self.operator = operator      # "+" oppure "*"
        self.operand = operand        # un intero oppure "old"
        self.divisor = divisor
        self.target_if_true = target_if_true
        self.target_if_false = target_if_false

    def new_worry(self, old):
        value = old if self.operand == "old" else int(self.operand)
        return old + value if self.operator == "+" else old * value

    def target(self, worry):
        return self.target_if_true if worry % self.divisor == 0 else self.target_if_false


def parse(text):
    monkeys = []
    for block in text.strip().split("\n\n"):
        lines = block.splitlines()
        items = [int(n) for n in re.findall(r"\d+", lines[1])]
        operator, operand = lines[2].split()[-2:]
        divisor, if_true, if_false = (int(line.split()[-1]) for line in lines[3:6])
        monkeys.append(Monkey(items, operator, operand, divisor, if_true, if_false))
    return monkeys


def monkey_business(monkeys, rounds, relief):
    """Simula `rounds` turni e restituisce il prodotto delle due scimmie più attive.
    `relief` è una funzione applicata alla preoccupazione dopo ogni ispezione."""
    items = [list(m.items) for m in monkeys]  # copia: parse() può essere riusato
    inspections = [0] * len(monkeys)
    for _ in range(rounds):
        for i, monkey in enumerate(monkeys):
            for worry in items[i]:
                worry = relief(monkey.new_worry(worry))
                items[monkey.target(worry)].append(worry)
            inspections[i] += len(items[i])
            items[i] = []
    top_two = sorted(inspections)[-2:]
    return top_two[0] * top_two[1]


def part1(monkeys):
    return monkey_business(monkeys, 20, lambda worry: worry // 3)


def part2(monkeys):
    """Senza divisione per 3 i numeri esplodono. Ogni scimmia guarda solo il resto
    modulo il proprio divisore, e somma/moltiplicazione rispettano l'aritmetica
    modulare: basta tenere la preoccupazione modulo il mcm dei divisori."""
    modulus = math.lcm(*(m.divisor for m in monkeys))
    return monkey_business(monkeys, 10_000, lambda worry: worry % modulus)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 10605
    assert part2(parse(EXAMPLE)) == 2713310158
    data = parse(read_input(11, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
