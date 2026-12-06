"""2017 Day 9: Stream Processing - gruppi annidati e spazzatura in uno stream di caratteri."""
from aoc import read_input

EXAMPLES_SCORE = {
    "{}": 1,
    "{{{}}}": 6,
    "{{},{}}": 5,
    "{{{},{},{{}}}}": 16,
    "{<a>,<a>,<a>,<a>}": 1,
    "{{<ab>},{<ab>},{<ab>},{<ab>}}": 9,
    "{{<!!>},{<!!>},{<!!>},{<!!>}}": 9,
    "{{<a!>},{<a!>},{<a!>},{<ab>}}": 3,
}

EXAMPLES_GARBAGE = {
    "<>": 0,
    "<random characters>": 17,
    "<<<<>": 3,
    "<{!>}>": 2,
    "<!!>": 0,
    "<!!!>>": 0,
    '<{o"i!a,<{i<a>': 10,
}


def scan(stream):
    """Legge lo stream una volta sola e restituisce (punteggio totale dei gruppi, caratteri di spazzatura).

    Ogni gruppo vale quanto la sua profondità di annidamento. Dentro la spazzatura '!' annulla
    il carattere successivo; i caratteri annullati e i delimitatori '<' '>' non si contano."""
    score = 0
    depth = 0
    garbage_count = 0
    in_garbage = False
    skip_next = False
    for char in stream:
        if skip_next:
            skip_next = False
        elif in_garbage:
            if char == "!":
                skip_next = True
            elif char == ">":
                in_garbage = False
            else:
                garbage_count += 1
        elif char == "<":
            in_garbage = True
        elif char == "{":
            depth += 1
            score += depth
        elif char == "}":
            depth -= 1
    return score, garbage_count


def part1(stream):
    return scan(stream)[0]


def part2(stream):
    return scan(stream)[1]


if __name__ == "__main__":
    for example, expected in EXAMPLES_SCORE.items():
        assert part1(example) == expected, example
    for example, expected in EXAMPLES_GARBAGE.items():
        assert part2(example) == expected, example
    data = read_input(9, 2017).strip()
    print("part1:", part1(data))
    print("part2:", part2(data))
