"""2021 Day 8: Seven Segment Search - decodifica di display a sette segmenti con fili scambiati."""
from aoc import read_input

EXAMPLE = """be cfbegad cbdgef fgaecd cgeb fdcge agebfd fecdb fabcd edb | fdgacbe cefdb cefbgd gcbe
edbfga begcd cbg gc gcadebf fbgde acbgfd abcde gfcbed gfec | fcgedb cgb dgebacf gc
fgaebd cg bdaec gdafb agbcfd gdcbef bgcad gfac gcb cdgabef | cg cg fdcagb cbg
fbegcd cbd adcefb dageb afcb bc aefdc ecdab fgdeca fcdbega | efabcd cedba gadfec cb
aecbfdg fbg gf bafeg dbefa fcge gcbea fcaegb dgceab fcbdga | gecf egdcabf bgf bfgea
fgeab ca afcebg bdacfeg cfaedg gcfdb baec bfadeg bafgc acf | gebdcfa ecba ca fadegcb
dbcfg fgd bdegcaf fgec aegbdf ecdfab fbedc dacgb gdcebf gf | cefg dcbef fcge gbcadfe
bdfegc cbegaf gecbf dfcage bdacg ed bedf ced adcbefg gebcd | ed bcgafe cdgba cbgef
egadfb cdbfeg cegd fecab cgb gbdefca cg fgcdab egfdb bfceg | gbdfcae bgc cg cgb
gcafb gcf dcaebfg ecagb gf abcdeg gaef cafbge fdbac fegbdc | fgae cfgab fg bagce
"""

# Lunghezze uniche: 1 -> 2 segmenti, 4 -> 4, 7 -> 3, 8 -> 7.
UNIQUE_LENGTHS = {2, 3, 4, 7}


def parse(text):
    """Ogni riga: (10 pattern osservati, 4 cifre in uscita), come insiemi di segmenti."""
    entries = []
    for line in text.strip().splitlines():
        patterns, outputs = line.split(" | ")
        entries.append((
            [frozenset(p) for p in patterns.split()],
            [frozenset(o) for o in outputs.split()],
        ))
    return entries


def decode_patterns(patterns):
    """Associa ogni pattern alla sua cifra usando lunghezze e inclusioni tra insiemi.
    - 1, 4, 7, 8 hanno lunghezze uniche.
    - Lunghezza 6 (0, 6, 9): il 9 contiene il 4; dei restanti, lo 0 contiene l'1, altrimenti è il 6.
    - Lunghezza 5 (2, 3, 5): il 3 contiene l'1; il 5 è contenuto nel 6; altrimenti è il 2."""
    by_length = {}
    for pattern in patterns:
        by_length.setdefault(len(pattern), []).append(pattern)
    one, = by_length[2]
    four, = by_length[4]
    seven, = by_length[3]
    eight, = by_length[7]

    digits = {one: 1, four: 4, seven: 7, eight: 8}
    six = None
    for pattern in by_length[6]:
        if four <= pattern:
            digits[pattern] = 9
        elif one <= pattern:
            digits[pattern] = 0
        else:
            digits[pattern] = 6
            six = pattern
    for pattern in by_length[5]:
        if one <= pattern:
            digits[pattern] = 3
        elif pattern <= six:
            digits[pattern] = 5
        else:
            digits[pattern] = 2
    return digits


def output_value(patterns, outputs):
    digits = decode_patterns(patterns)
    value = 0
    for output in outputs:
        value = value * 10 + digits[output]
    return value


def part1(entries):
    return sum(len(o) in UNIQUE_LENGTHS for _, outputs in entries for o in outputs)


def part2(entries):
    return sum(output_value(patterns, outputs) for patterns, outputs in entries)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 26
    assert part2(parse(EXAMPLE)) == 61229
    data = parse(read_input(8, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
