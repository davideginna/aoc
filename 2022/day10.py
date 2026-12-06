"""2022 Day 10: Cathode-Ray Tube - CPU con un registro X e intensità del segnale."""
from aoc import read_input

# Esempio lungo del testo (146 istruzioni).
EXAMPLE = """addx 15
addx -11
addx 6
addx -3
addx 5
addx -1
addx -8
addx 13
addx 4
noop
addx -1
addx 5
addx -1
addx 5
addx -1
addx 5
addx -1
addx 5
addx -1
addx -35
addx 1
addx 24
addx -19
addx 1
addx 16
addx -11
noop
noop
addx 21
addx -15
noop
noop
addx -3
addx 9
addx 1
addx -3
addx 8
addx 1
addx 5
noop
noop
noop
noop
noop
addx -36
noop
addx 1
addx 7
noop
noop
noop
addx 2
addx 6
noop
noop
noop
noop
noop
addx 1
noop
noop
addx 7
addx 1
noop
addx -13
addx 13
addx 7
noop
addx 1
addx -33
noop
noop
noop
addx 2
noop
noop
noop
addx 8
noop
addx -1
addx 2
addx 1
noop
addx 17
addx -9
addx 1
addx 1
addx -3
addx 11
noop
noop
addx 1
noop
addx 1
noop
noop
addx -13
addx -19
addx 1
addx 3
addx 26
addx -30
addx 12
addx -1
addx 3
addx 1
noop
noop
noop
addx -9
addx 18
addx 1
addx 2
noop
noop
addx 9
noop
noop
noop
addx -1
addx 2
addx -37
addx 1
addx 3
noop
addx 15
addx -21
addx 22
addx -6
addx 1
noop
addx 2
addx 1
noop
addx -10
noop
noop
addx 20
addx 1
addx 2
addx 2
addx -6
addx -11
noop
noop
noop
"""


def parse(text):
    return [line.split() for line in text.strip().splitlines()]


def register_values(program):
    """Valore di X *durante* ogni ciclo: values[i] è X durante il ciclo i + 1.
    noop dura 1 ciclo, addx V dura 2 cicli e modifica X solo alla fine del secondo."""
    x = 1
    values = []
    for instruction in program:
        if instruction[0] == "noop":
            values.append(x)
        else:
            values += [x, x]
            x += int(instruction[1])
    return values


def part1(program):
    values = register_values(program)
    return sum(cycle * values[cycle - 1] for cycle in range(20, 221, 40))


SCREEN_WIDTH = 40
LETTER_WIDTH = 5  # 4 colonne di lettera + 1 di spazio

# Font delle lettere sullo schermo (4x6), righe unite da "/".
# Contiene solo le lettere viste finora nel mio input: se ne compare un'altra,
# letters() solleva KeyError e va aggiunta qui guardando l'output di render().
FONT = {
    ".##./#..#/#..#/####/#..#/#..#": "A",
    ".##./#..#/#.../#.../#..#/.##.": "C",
    "####/#.../###./#.../#.../####": "E",
    "####/#.../###./#.../#.../#...": "F",
    "..##/...#/...#/...#/#..#/.##.": "J",
    "###./#..#/#..#/###./#.../#...": "P",
    "###./#..#/#..#/###./#.#./#..#": "R",
}

EXAMPLE_SCREEN = """##..##..##..##..##..##..##..##..##..##..
###...###...###...###...###...###...###.
####....####....####....####....####....
#####.....#####.....#####.....#####.....
######......######......######......####
#######.......#######.......#######....."""


def render(program):
    """Disegna lo schermo 40x6: il pixel in colonna c è acceso se lo sprite
    (largo 3, centrato in X) copre c nel ciclo in cui il pixel viene disegnato."""
    values = register_values(program)
    rows = []
    for start in range(0, len(values), SCREEN_WIDTH):
        row_values = values[start:start + SCREEN_WIDTH]
        rows.append("".join("#" if abs(x - column) <= 1 else "." for column, x in enumerate(row_values)))
    return "\n".join(rows)


def letters(screen):
    """Legge le lettere disegnate sullo schermo usando FONT."""
    rows = screen.splitlines()
    text = ""
    for left in range(0, SCREEN_WIDTH, LETTER_WIDTH):
        glyph = "/".join(row[left:left + 4] for row in rows)
        text += FONT[glyph]
    return text


def part2(program):
    return letters(render(program))


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 13140
    assert render(parse(EXAMPLE)) == EXAMPLE_SCREEN
    data = parse(read_input(10, 2022))
    print("part1:", part1(data))
    print(render(data))
    print("part2:", part2(data))
