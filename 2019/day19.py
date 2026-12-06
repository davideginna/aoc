"""2019 Day 19: Tractor Beam - sondare con un drone Intcode i punti attratti dal raggio."""
from aoc import read_input

from .intcode import Intcode, parse_program

# Esempio della parte 1: 27 punti attratti nell'area 10x10.
EXAMPLE = """\
#.........
.#........
..##......
...###....
....###...
.....####.
......####
......####
.......###
........##
"""

# Esempio della parte 2 (le "O" sono il quadrato 10x10 più vicino, anch'esse nel raggio).
EXAMPLE_PART2 = """\
#.......................................
.#......................................
..##....................................
...###..................................
....###.................................
.....####...............................
......#####.............................
......######............................
.......#######..........................
........########........................
.........#########......................
..........#########.....................
...........##########...................
...........############.................
............############................
.............#############..............
..............##############............
...............###############..........
................###############.........
................#################.......
.................########OOOOOOOOOO.....
..................#######OOOOOOOOOO#....
...................######OOOOOOOOOO###..
....................#####OOOOOOOOOO#####
.....................####OOOOOOOOOO#####
.....................####OOOOOOOOOO#####
......................###OOOOOOOOOO#####
.......................##OOOOOOOOOO#####
........................#OOOOOOOOOO#####
.........................OOOOOOOOOO#####
..........................##############
..........................##############
...........................#############
............................############
.............................###########
"""


def drone_probe(program):
    """Restituisce una funzione is_pulled(x, y) che interroga il programma del drone.
    Il programma termina dopo ogni risposta, quindi serve un computer nuovo per ogni punto."""

    def is_pulled(x, y):
        [status] = Intcode(program, inputs=[x, y]).run()
        return status == 1

    return is_pulled


def grid_probe(text):
    """Come drone_probe, ma legge una mappa disegnata (per gli esempi)."""
    rows = text.strip().splitlines()

    def is_pulled(x, y):
        return y < len(rows) and x < len(rows[y]) and rows[y][x] in "#O"

    return is_pulled


def count_pulled(is_pulled, size):
    return sum(is_pulled(x, y) for y in range(size) for x in range(size))


def part1(program):
    return count_pulled(drone_probe(program), 50)


def closest_square(is_pulled, size):
    """Angolo in alto a sinistra (x, y) del primo quadrato size x size interamente nel raggio.

    Si segue il bordo sinistro del raggio riga per riga: per ogni riga y si trova la prima
    x attratta (non decresce mai scendendo, perché il raggio è un cono che si allarga);
    se è attratto anche l'angolo opposto (x + size - 1, y - size + 1), il quadrato con
    angolo in basso a sinistra (x, y) è tutto nel raggio, dato che il raggio è convesso.

    Ipotesi: si parte dalla riga `size`, dove ogni riga contiene almeno un punto del
    raggio (vicino all'emettitore invece alcune righe sono vuote)."""
    x = 0
    y = size
    while True:
        while not is_pulled(x, y):
            x += 1
        top = y - size + 1
        if is_pulled(x + size - 1, top):
            return x, top
        y += 1


def part2(program):
    x, y = closest_square(drone_probe(program), 100)
    return x * 10000 + y


if __name__ == "__main__":
    assert count_pulled(grid_probe(EXAMPLE), 10) == 27
    assert closest_square(grid_probe(EXAMPLE_PART2), 10) == (25, 20)
    data = parse_program(read_input(19, 2019))
    print("part1:", part1(data))
    print("part2:", part2(data))
