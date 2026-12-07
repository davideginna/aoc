"""2016 Day 8: Two-Factor Authentication - schermo 50x6 con rettangoli e rotazioni."""
import re

from aoc import read_input

EXAMPLE = "rect 3x2\nrotate column x=1 by 1\nrotate row y=0 by 4\nrotate column x=1 by 1\n"

WIDTH, HEIGHT = 50, 6
LETTER_WIDTH = 5  # 4 colonne di disegno + 1 colonna vuota di separazione

# Font delle lettere sullo schermo (5x6, ultima colonna sempre spenta), righe unite da "/".
# Contiene solo le lettere viste finora nel mio input: se ne compare un'altra,
# letters() solleva KeyError e va aggiunta qui guardando l'output di render().
FONT = {
    "###../#..#./###../#..#./#..#./###..": "B",
    ".##../#..#./#..../#..../#..#./.##..": "C",
    "####./#..../###../#..../#..../####.": "E",
    "####./#..../###../#..../#..../#....": "F",
    "..##./...#./...#./...#./#..#./.##..": "J",
    "#..../#..../#..../#..../#..../####.": "L",
    ".##../#..#./#..#./#..#./#..#./.##..": "O",
    "###../#..#./#..#./###../#..../#....": "P",
    "#..#./#..#./#..#./#..#./#..#./.##..": "U",
    "####./...#./..#../.#.../#..../####.": "Z",
}


def parse(text):
    """Ogni istruzione è (operazione, a, b) con operazione in "rect", "row", "column"."""
    instructions = []
    for line in text.strip().splitlines():
        a, b = map(int, re.findall(r"\d+", line))
        operation = "rect" if line.startswith("rect") else line.split()[1]
        instructions.append((operation, a, b))
    return instructions


def run(instructions, width=WIDTH, height=HEIGHT):
    """Esegue le istruzioni e restituisce lo schermo come lista di righe di booleani."""
    screen = [[False] * width for _ in range(height)]
    for operation, a, b in instructions:
        if operation == "rect":  # a = larghezza, b = altezza
            for y in range(b):
                for x in range(a):
                    screen[y][x] = True
        elif operation == "row":  # riga a ruotata a destra di b
            row = screen[a]
            screen[a] = row[-b % width:] + row[:-b % width]
        elif operation == "column":  # colonna a ruotata in basso di b
            column = [screen[y][a] for y in range(height)]
            for y in range(height):
                screen[(y + b) % height][a] = column[y]
    return screen


def render(screen):
    return "\n".join("".join("#" if pixel else "." for pixel in row) for row in screen)


def part1(instructions):
    return sum(map(sum, run(instructions)))


def letters(screen):
    """Legge le lettere disegnate sullo schermo (testo di render()) usando FONT."""
    rows = screen.splitlines()
    text = ""
    for left in range(0, len(rows[0]), LETTER_WIDTH):
        glyph = "/".join(row[left:left + LETTER_WIDTH] for row in rows)
        text += FONT[glyph]
    return text


def part2(instructions):
    return letters(render(run(instructions)))


if __name__ == "__main__":
    assert render(run(parse(EXAMPLE), 7, 3)) == ".#..#.#\n#.#....\n.#....."
    assert sum(map(sum, run(parse(EXAMPLE), 7, 3))) == 6
    data = parse(read_input(8, 2016))
    print("part1:", part1(data))
    print(render(run(data)))
    print("part2:", part2(data))
