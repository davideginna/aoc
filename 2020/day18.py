"""2020 Day 18: Operation Order - espressioni con regole di precedenza insolite."""
import re

from aoc import read_input

EXAMPLES = {
    "2 * 3 + (4 * 5)": (26, 46),
    "5 + (8 * 3 + 9 + 3 * 4 * 3)": (437, 1445),
    "5 * 9 * (7 * 3 * 3 + 9 * 3 + (8 + 6 * 4))": (12240, 669060),
    "((2 + 4 * 9) * (6 + 9 * 8 + 6) + 6) + 2 + 4 * 2": (13632, 23340),
}

SAME_PRECEDENCE = {"+": 1, "*": 1}
ADDITION_FIRST = {"+": 2, "*": 1}


def parse(text):
    return text.strip().splitlines()


def tokenize(expression):
    return re.findall(r"\d+|[+*()]", expression)


def apply(operator, left, right):
    return left + right if operator == "+" else left * right


def evaluate(expression, precedence):
    """Valuta l'espressione con l'algoritmo shunting-yard (operatori associativi a sinistra).

    `precedence` associa a ogni operatore la sua priorità: valori uguali = da sinistra a destra.
    """
    values, operators = [], []

    def reduce_top():
        right, left = values.pop(), values.pop()
        values.append(apply(operators.pop(), left, right))

    for token in tokenize(expression):
        if token.isdigit():
            values.append(int(token))
        elif token == "(":
            operators.append(token)
        elif token == ")":
            while operators[-1] != "(":
                reduce_top()
            operators.pop()  # rimuove "("
        else:
            while operators and operators[-1] != "(" and precedence[operators[-1]] >= precedence[token]:
                reduce_top()
            operators.append(token)
    while operators:
        reduce_top()
    return values[0]


def part1(expressions):
    return sum(evaluate(e, SAME_PRECEDENCE) for e in expressions)


def part2(expressions):
    return sum(evaluate(e, ADDITION_FIRST) for e in expressions)


if __name__ == "__main__":
    for example, (expected1, expected2) in EXAMPLES.items():
        assert evaluate(example, SAME_PRECEDENCE) == expected1
        assert evaluate(example, ADDITION_FIRST) == expected2
    data = parse(read_input(18, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
