"""2019 Day 11: Space Police - robot pittore guidato da un programma Intcode."""
from aoc import read_input

from .intcode import Intcode, parse_program

BLACK, WHITE = 0, 1
TURN_LEFT = 0
UP = (0, -1)  # (x, y) con y che cresce verso il basso

# Esempio del testo tradotto in un piccolo programma Intcode: per ogni passo legge il
# colore sotto il robot (ignorandolo) ed emette le coppie (colore, svolta) del testo.
EXAMPLE_STEPS = [(1, 0), (0, 0), (1, 0), (1, 0), (0, 1), (1, 0), (1, 0)]
EXAMPLE = ",".join(f"3,100,104,{color},104,{turn}" for color, turn in EXAMPLE_STEPS) + ",99"


def paint(program, starting_color):
    """Esegue il robot e restituisce il dizionario {(x, y): colore} dei pannelli dipinti.
    A ogni passo il programma riceve il colore corrente e risponde (colore, svolta)."""
    brain = Intcode(program)
    panels = {(0, 0): starting_color}
    position, direction = (0, 0), UP
    while True:
        outputs = brain.run(inputs=[panels.get(position, BLACK)])
        if brain.halted and not outputs:
            return panels
        color, turn = outputs
        panels[position] = color
        dx, dy = direction
        direction = (dy, -dx) if turn == TURN_LEFT else (-dy, dx)
        position = (position[0] + direction[0], position[1] + direction[1])


def render(panels):
    white = [p for p, color in panels.items() if color == WHITE]
    xs = [x for x, _ in white]
    ys = [y for _, y in white]
    return "\n".join(
        "".join("#" if (x, y) in white else " " for x in range(min(xs), max(xs) + 1))
        for y in range(min(ys), max(ys) + 1)
    )


# Font 4x6 delle lettere di Advent of Code: solo le lettere comparse nel nostro output.
# Una lettera sconosciuta diventa "?" (va letta a occhio dal disegno stampato).
LETTER_WIDTH, LETTER_SPACING = 4, 5
FONT = {
    "###.#..##..####.#.#.#..#": "R",
    "###.#..##..####.#...#...": "P",
    "..##...#...#...##..#.##.": "J",
    ".##.#..##...#...#..#.##.": "C",
    "#####...###.#...#...#...": "F",
    "####...#..#..#..#...####": "Z",
    "#..##.#.##..#.#.#.#.#..#": "K",
}


def read_letters(drawing):
    """Riconosce le lettere di un disegno di 6 righe (colonne di 4 pixel + 1 di spazio)."""
    rows = [row.ljust(len(max(drawing.splitlines(), key=len))) for row in drawing.splitlines()]
    letters = []
    for start in range(0, len(rows[0]), LETTER_SPACING):
        key = "".join(row[start:start + LETTER_WIDTH].ljust(LETTER_WIDTH) for row in rows)
        letters.append(FONT.get(key.replace(" ", "."), "?"))
    return "".join(letters)


def part1(program):
    """Il pannello di partenza è sempre dipinto al primo passo, quindi contare le chiavi
    del dizionario dà il numero di pannelli dipinti almeno una volta."""
    return len(paint(program, BLACK))


def part2(program):
    """Restituisce il disegno: le lettere vanno lette a occhio."""
    return render(paint(program, WHITE))


if __name__ == "__main__":
    assert part1(parse_program(EXAMPLE)) == 6
    data = parse_program(read_input(11, 2019))
    print("part1:", part1(data))
    drawing = part2(data)
    print(drawing)
    print("part2:", read_letters(drawing))
