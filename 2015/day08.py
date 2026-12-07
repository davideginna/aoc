"""2015 Day 8: Matchsticks - lunghezza dei letterali stringa rispetto al loro contenuto."""
import ast

from aoc import read_input

EXAMPLE = r'''""
"abc"
"aaa\"aaa"
"\x27"
'''


def parse(text):
    return text.split()


def decoded_length(literal):
    """Numero di caratteri in memoria. Gli escape ammessi (\\\\, \\" e \\xNN) hanno
    lo stesso significato che in Python, quindi si usa ast.literal_eval."""
    return len(ast.literal_eval(literal))


def encoded_length(literal):
    """Lunghezza del letterale ricodificato: virgolette esterne in più, e
    ogni " e \\ preceduto da un backslash."""
    return len(literal) + literal.count('"') + literal.count("\\") + 2


def part1(literals):
    return sum(len(literal) - decoded_length(literal) for literal in literals)


def part2(literals):
    return sum(encoded_length(literal) - len(literal) for literal in literals)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 12
    assert part2(parse(EXAMPLE)) == 19
    data = parse(read_input(8, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
