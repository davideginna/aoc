"""2021 Day 13: Transparent Origami - piegature di un foglio di punti.

La parte 2 produce un disegno di lettere maiuscole. La griglia viene stampata (per
controllo visivo) e le lettere sono riconosciute confrontando ogni blocco largo 5 colonne
(4 di lettera + 1 di spazio, alto 6 righe) con la tabella LETTER_SHAPES, che contiene il
font usato da Advent of Code. Ipotesi: tutte le lettere del disegno sono nella tabella;
una lettera sconosciuta viene restituita come "?".
"""
from aoc import read_input

EXAMPLE = """6,10
0,14
9,10
0,3
10,4
4,11
6,0
6,12
4,1
0,13
10,12
3,4
3,0
8,4
1,10
2,14
8,10
9,0

fold along y=7
fold along x=5
"""

LETTER_WIDTH = 5  # 4 colonne di lettera + 1 di separazione
LETTER_HEIGHT = 6

# Font 4x6 di Advent of Code: ogni lettera è la concatenazione delle sue 6 righe.
LETTER_SHAPES = {
    ".##.#..##..######..##..#": "A",
    "###.#..####.#..##..####.": "B",
    ".##.#..##...#...#..#.##.": "C",
    "#####...###.#...#...####": "E",
    "#####...###.#...#...#...": "F",
    ".##.#..##...#.###..#.###": "G",
    "#..##..######..##..##..#": "H",
    ".###..#...#...#...#..###": "I",
    "..##...#...#...##..#.##.": "J",
    "#..##.#.##..#.#.#.#.#..#": "K",
    "#...#...#...#...#...####": "L",
    ".##.#..##..##..##..#.##.": "O",
    "###.#..##..####.#...#...": "P",
    "###.#..##..####.#.#.#..#": "R",
    ".####...#....##....####.": "S",
    "#..##..##..##..##..#.##.": "U",
    "#...#....#.#..#...#...#.": "Y",
    "####...#..#..#..#...####": "Z",
}


def parse(text):
    dots_block, folds_block = text.strip().split("\n\n")
    dots = {tuple(map(int, line.split(","))) for line in dots_block.splitlines()}
    folds = []
    for line in folds_block.splitlines():
        axis, value = line.removeprefix("fold along ").split("=")
        folds.append((axis, int(value)))
    return dots, folds


def fold(dots, axis, line):
    """Ribalta i punti oltre la linea di piegatura sulla parte opposta."""
    folded = set()
    for x, y in dots:
        if axis == "x" and x > line:
            x = 2 * line - x
        elif axis == "y" and y > line:
            y = 2 * line - y
        folded.add((x, y))
    return folded


def render(dots):
    width = max(x for x, _ in dots) + 1
    height = max(y for _, y in dots) + 1
    return [
        "".join("#" if (x, y) in dots else "." for x in range(width))
        for y in range(height)
    ]


def read_letters(rows):
    """Riconosce le lettere della griglia (allineata in alto a sinistra) tramite LETTER_SHAPES."""
    width = max(len(row) for row in rows)
    rows = [row.ljust(width, ".") for row in rows]
    rows += ["." * width] * (LETTER_HEIGHT - len(rows))
    letters = []
    for start in range(0, width, LETTER_WIDTH):
        shape = "".join(row[start:start + 4].ljust(4, ".") for row in rows[:LETTER_HEIGHT])
        letters.append(LETTER_SHAPES.get(shape, "?"))
    return "".join(letters)


def part1(data):
    dots, folds = data
    return len(fold(dots, *folds[0]))


def part2(data):
    """Restituisce le righe del disegno finale."""
    dots, folds = data
    for axis, line in folds:
        dots = fold(dots, axis, line)
    return render(dots)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 17
    assert part2(parse(EXAMPLE)) == ["#####", "#...#", "#...#", "#...#", "#####"]
    data = parse(read_input(13, 2021))
    print("part1:", part1(data))
    drawing = part2(data)
    print("\n".join(drawing))
    print("part2:", read_letters(drawing))
