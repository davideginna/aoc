"""2019 Day 13: Care Package - il gioco del breakout su Intcode."""
from aoc import read_input

from .intcode import Intcode, parse_program

EMPTY, WALL, BLOCK, PADDLE, BALL = 0, 1, 2, 3, 4
SCORE_POSITION = (-1, 0)
FREE_PLAY_ADDRESS, FREE_PLAY = 0, 2

# Programma di prova: disegna una racchetta in (1, 2), una palla in (6, 5) e due blocchi.
EXAMPLE = "104,1,104,2,104,3,104,6,104,5,104,4,104,0,104,0,104,2,104,3,104,0,104,2,99"


def draw(outputs, screen):
    """Gli output arrivano a terne (x, y, valore); aggiorna lo schermo {(x, y): valore}."""
    for i in range(0, len(outputs), 3):
        x, y, value = outputs[i:i + 3]
        screen[(x, y)] = value


def find_tile(screen, tile):
    return next(position for position, value in screen.items() if value == tile)


def part1(program):
    screen = {}
    draw(Intcode(program).run(), screen)
    return sum(value == BLOCK for value in screen.values())


def part2(program):
    """Gioca da solo: a ogni richiesta di input sposta la racchetta verso la colonna
    della palla (-1, 0, +1). Restituisce il punteggio quando il programma termina."""
    game = Intcode(program)
    game.memory[FREE_PLAY_ADDRESS] = FREE_PLAY
    screen = {}
    joystick = []
    while not game.halted:
        draw(game.run(inputs=joystick), screen)
        ball_x, _ = find_tile(screen, BALL)
        paddle_x, _ = find_tile(screen, PADDLE)
        joystick = [(ball_x > paddle_x) - (ball_x < paddle_x)]
    assert BLOCK not in screen.values(), "partita persa"
    return screen[SCORE_POSITION]


if __name__ == "__main__":
    assert part1(parse_program(EXAMPLE)) == 2
    data = parse_program(read_input(13, 2019))
    print("part1:", part1(data))
    print("part2:", part2(data))
