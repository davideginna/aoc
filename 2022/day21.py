"""2022 Day 21: Monkey Math - albero di espressioni definito dalle scimmie.

Parte 2: si assume (vero per l'input) che le scimmie formino un albero, quindi `humn`
compare in uno solo dei due rami di ogni nodo. Si scende da `root` verso `humn`
invertendo un'operazione alla volta: il ramo senza `humn` si calcola normalmente.
"""
import operator

from aoc import read_input

EXAMPLE = """root: pppw + sjmn
dbpl: 5
cczh: sllz + lgvd
zczc: 2
ptdq: humn - dvpt
dvpt: 3
lfqf: 4
humn: 5
ljgn: 2
sjmn: drzm * dbpl
sllz: 4
pppw: cczh / lfqf
lgvd: ljgn * ptdq
drzm: hmdt - zczc
hmdt: 32
"""

HUMAN = "humn"

OPERATIONS = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.floordiv}


def parse(text):
    """Ogni scimmia diventa un intero oppure una tupla (sinistra, operatore, destra)."""
    monkeys = {}
    for line in text.strip().splitlines():
        name, job = line.split(": ")
        parts = job.split()
        monkeys[name] = int(parts[0]) if len(parts) == 1 else tuple(parts)
    return monkeys


def evaluate(monkeys, name):
    job = monkeys[name]
    if isinstance(job, int):
        return job
    left, symbol, right = job
    return OPERATIONS[symbol](evaluate(monkeys, left), evaluate(monkeys, right))


def part1(monkeys):
    return evaluate(monkeys, "root")


def depends_on_human(monkeys, name):
    if name == HUMAN:
        return True
    job = monkeys[name]
    if isinstance(job, int):
        return False
    left, _, right = job
    return depends_on_human(monkeys, left) or depends_on_human(monkeys, right)


def solve_for_human(monkeys, name, target):
    """Valore che `humn` deve gridare perché la scimmia `name` dia `target`."""
    if name == HUMAN:
        return target
    left, symbol, right = monkeys[name]
    if depends_on_human(monkeys, left):
        known = evaluate(monkeys, right)
        # target = x <op> known
        if symbol == "+":
            new_target = target - known
        elif symbol == "-":
            new_target = target + known
        elif symbol == "*":
            assert target % known == 0
            new_target = target // known
        else:
            new_target = target * known
        return solve_for_human(monkeys, left, new_target)
    known = evaluate(monkeys, left)
    # target = known <op> x
    if symbol == "+":
        new_target = target - known
    elif symbol == "-":
        new_target = known - target
    elif symbol == "*":
        assert target % known == 0
        new_target = target // known
    else:
        assert known % target == 0
        new_target = known // target
    return solve_for_human(monkeys, right, new_target)


def part2(monkeys):
    left, _, right = monkeys["root"]
    if depends_on_human(monkeys, left):
        return solve_for_human(monkeys, left, evaluate(monkeys, right))
    return solve_for_human(monkeys, right, evaluate(monkeys, left))


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 152
    assert part2(parse(EXAMPLE)) == 301
    data = parse(read_input(21, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
