"""2018 Day 10: The Stars Align - punti in moto rettilineo che per un istante formano un messaggio.

Idea: i punti convergono e poi si allontanano; il messaggio compare nell'istante in cui
l'altezza del riquadro che li contiene è minima. Si avanza un secondo alla volta finché
l'altezza diminuisce (l'altezza in funzione del tempo è convessa: è il massimo meno il
minimo di funzioni lineari).

La parte 1 chiede di leggere il messaggio: oltre a stampare l'immagine, le lettere vengono
riconosciute con una tabella del font (FONT, sotto). La parte 2 chiede l'istante.
"""
import re

from aoc import read_input

EXAMPLE = """position=< 9,  1> velocity=< 0,  2>
position=< 7,  0> velocity=<-1,  0>
position=< 3, -2> velocity=<-1,  1>
position=< 6, 10> velocity=<-2, -1>
position=< 2, -4> velocity=< 2,  2>
position=<-6, 10> velocity=< 2, -2>
position=< 1,  8> velocity=< 1, -1>
position=< 1,  7> velocity=< 1,  0>
position=<-3, 11> velocity=< 1, -2>
position=< 7,  6> velocity=<-1, -1>
position=<-2,  3> velocity=< 1,  0>
position=<-4,  3> velocity=< 2,  0>
position=<10, -3> velocity=<-1,  1>
position=< 5, 11> velocity=< 1, -2>
position=< 4,  7> velocity=< 0, -1>
position=< 8, -2> velocity=< 0,  1>
position=<15,  0> velocity=<-2,  0>
position=< 1,  6> velocity=< 1,  0>
position=< 8,  9> velocity=< 0, -1>
position=< 3,  3> velocity=<-1,  1>
position=< 0,  5> velocity=< 0, -1>
position=<-2,  2> velocity=< 2,  0>
position=< 5, -2> velocity=< 1,  2>
position=< 1,  4> velocity=< 2,  1>
position=<-2,  7> velocity=< 2, -2>
position=< 3,  6> velocity=<-1, -1>
position=< 5,  0> velocity=< 1,  0>
position=<-6,  0> velocity=< 2,  0>
position=< 5,  9> velocity=< 1, -2>
position=<14,  7> velocity=<-2,  0>
position=<-3,  6> velocity=< 2, -1>
"""

# Tabella del font: ogni lettera è la tupla delle sue righe ('#' acceso, '.' spento),
# ritagliata alle sole colonne occupate dalla lettera.
# Il font del puzzle è alto 10 righe e largo 6 colonne; la tabella contiene le lettere
# comparse nell'input reale (C, E, J, K, R), più H e I del font più piccolo (8 righe)
# usato nell'esempio del testo. Se compare una lettera non in tabella viene restituito
# '?': basta guardare l'immagine stampata e aggiungere qui la lettera mancante.
FONT = {
    ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#", "#...#"): "H",
    ("###", ".#.", ".#.", ".#.", ".#.", ".#.", ".#.", "###"): "I",
    (
        ".####.",
        "#....#",
        "#.....",
        "#.....",
        "#.....",
        "#.....",
        "#.....",
        "#.....",
        "#....#",
        ".####.",
    ): "C",
    (
        "######",
        "#.....",
        "#.....",
        "#.....",
        "#####.",
        "#.....",
        "#.....",
        "#.....",
        "#.....",
        "######",
    ): "E",
    (
        "...###",
        "....#.",
        "....#.",
        "....#.",
        "....#.",
        "....#.",
        "....#.",
        "#...#.",
        "#...#.",
        ".###..",
    ): "J",
    (
        "#....#",
        "#...#.",
        "#..#..",
        "#.#...",
        "##....",
        "##....",
        "#.#...",
        "#..#..",
        "#...#.",
        "#....#",
    ): "K",
    (
        "#####.",
        "#....#",
        "#....#",
        "#....#",
        "#####.",
        "#..#..",
        "#...#.",
        "#...#.",
        "#....#",
        "#....#",
    ): "R",
}


def parse(text):
    """Ogni stella è (x, y, vx, vy)."""
    return [tuple(map(int, re.findall(r"-?\d+", line))) for line in text.strip().splitlines()]


def positions_at(stars, time):
    return {(x + vx * time, y + vy * time) for x, y, vx, vy in stars}


def height_at(stars, time):
    ys = [y + vy * time for _, y, _, vy in stars]
    return max(ys) - min(ys)


def message_time(stars):
    """Primo istante in cui l'altezza del riquadro smette di diminuire."""
    time = 0
    while height_at(stars, time + 1) < height_at(stars, time):
        time += 1
    return time


def render(points):
    """Righe dell'immagine ('#'/'.') ritagliata al riquadro dei punti."""
    xs = [x for x, _ in points]
    ys = [y for _, y in points]
    return [
        "".join("#" if (x, y) in points else "." for x in range(min(xs), max(xs) + 1))
        for y in range(min(ys), max(ys) + 1)
    ]


def read_letters(image):
    """Divide l'immagine in lettere separate da colonne vuote e le cerca nel FONT."""
    width = len(image[0])
    empty_columns = [all(row[c] == "." for row in image) for c in range(width)]
    letters = []
    column = 0
    while column < width:
        if empty_columns[column]:
            column += 1
            continue
        start = column
        while column < width and not empty_columns[column]:
            column += 1
        glyph = tuple(row[start:column] for row in image)
        letters.append(FONT.get(glyph, "?"))
    return "".join(letters)


def part1(stars):
    image = render(positions_at(stars, message_time(stars)))
    print("\n".join(image))
    return read_letters(image)


def part2(stars):
    return message_time(stars)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == "HI"
    assert part2(parse(EXAMPLE)) == 3
    data = parse(read_input(10, 2018))
    print("part1:", part1(data))
    print("part2:", part2(data))
