"""2021 Day 10: Syntax Scoring - righe di parentesi corrotte o incomplete (con uno stack)."""
from statistics import median

from aoc import read_input

EXAMPLE = """[({(<(())[]>[[{[]{<()<>>
[(()[<>])]({[<{<<[]>>(
{([(<{}[<>[]}>{[]{[(<()>
(((({<>}<{<{<>}{[]{[]{}
[[<[([]))<([[{}[[()]]]
[{[{({}]{}}([{[{{{}}([]
{<[[]]>}<{[{[{[]{()[[[]
[<(<(<(<{}))><([]([]()
<{([([[(<>()){}]>(<<{{
<{([{{}}[<[[[<>{}]]]>[]]
"""

CLOSING = {"(": ")", "[": "]", "{": "}", "<": ">"}
ERROR_SCORE = {")": 3, "]": 57, "}": 1197, ">": 25137}
COMPLETION_SCORE = {")": 1, "]": 2, "}": 3, ">": 4}


def parse(text):
    return text.split()


def check_line(line):
    """Restituisce (primo carattere errato o None, parentesi da chiudere ancora aperte)."""
    expected = []  # stack delle chiusure attese
    for ch in line:
        if ch in CLOSING:
            expected.append(CLOSING[ch])
        elif ch != expected.pop():
            return ch, []
    return None, expected


def completion_score(expected):
    score = 0
    for ch in reversed(expected):
        score = score * 5 + COMPLETION_SCORE[ch]
    return score


def part1(lines):
    total = 0
    for line in lines:
        wrong, _ = check_line(line)
        if wrong:
            total += ERROR_SCORE[wrong]
    return total


def part2(lines):
    """Il testo garantisce un numero dispari di righe incomplete: la mediana è un elemento."""
    scores = []
    for line in lines:
        wrong, expected = check_line(line)
        if wrong is None:
            scores.append(completion_score(expected))
    return median(scores)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 26397
    assert part2(parse(EXAMPLE)) == 288957
    data = parse(read_input(10, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
