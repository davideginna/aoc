"""2022 Day 22: Monkey Map - camminare su una mappa che si "riavvolge" ai bordi.

Parte 2 (cubo): la piegatura NON è codificata a mano per la forma dell'input; viene
calcolata in modo generale per qualsiasi sviluppo (net) del cubo, quindi funziona sia
con l'esempio (facce 4x4) sia con l'input reale (facce 50x50, forma diversa).

Idea: a ogni faccia si associa un sistema di riferimento 3D
  - `normal`: direzione verso l'esterno del cubo,
  - `right`:  direzione 3D corrispondente a "colonna +1" sulla mappa,
  - `down`:   direzione 3D corrispondente a "riga +1" sulla mappa.
Partendo da una faccia qualsiasi, una visita in ampiezza delle facce adiacenti
sulla mappa "piega" il foglio: passando alla faccia a destra, la nuova normale è
il vecchio `right` e il nuovo `right` è la vecchia normale cambiata di segno (e così via).

Ogni cella ha poi una posizione 3D (coordinate raddoppiate per restare negli interi:
il cubo va da -N a N, i centri delle celle sono sui dispari). Uscendo da una faccia
con normale n muovendosi nella direzione 3D v, la cella di arrivo è in p + v - n,
sulla faccia con normale v, e la nuova direzione di marcia è -n.
"""
import re
from collections import deque
from math import isqrt

from aoc import read_input

EXAMPLE = """        ...#
        .#..
        #...
        ....
...#.......#
........#...
..#....#....
..........#.
        ...#....
        .....#..
        .#......
        ......#.

10R5L5R10L4R5L5
"""

# Direzioni (riga, colonna) nell'ordine dei punteggi del testo: destra, giù, sinistra, su.
DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]


def parse(text):
    """Restituisce (mappa {(riga, colonna): '.' o '#'}, lista di passi e rotazioni 'L'/'R')."""
    map_text, path_text = text.rstrip("\n").split("\n\n")
    board = {
        (row, col): ch
        for row, line in enumerate(map_text.splitlines())
        for col, ch in enumerate(line)
        if ch in ".#"
    }
    path = [int(token) if token.isdigit() else token for token in re.findall(r"\d+|[LR]", path_text)]
    return board, path


def flat_wrap(board, position, facing):
    """Parte 1: uscendo da un bordo si rientra dal lato opposto della stessa riga/colonna."""
    d_row, d_col = DIRECTIONS[facing]
    row, col = position
    while (row - d_row, col - d_col) in board:
        row, col = row - d_row, col - d_col
    return (row, col), facing


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def negate(a):
    return tuple(-x for x in a)


def scale(k, a):
    return tuple(k * x for x in a)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


class CubeFolding:
    """Piegatura della mappa in un cubo; `wrap` ha la stessa interfaccia di `flat_wrap`."""

    def __init__(self, board):
        self.size = isqrt(len(board) // 6)
        self.frames = self._fold_faces(board)  # (riga, colonna) della faccia -> (normal, right, down)

    def _fold_faces(self, board):
        n = self.size
        faces = {(row // n, col // n) for row, col in board}
        start = min(faces)
        frames = {start: ((0, 0, -1), (1, 0, 0), (0, 1, 0))}
        queue = deque([start])
        while queue:
            face = queue.popleft()
            normal, right, down = frames[face]
            neighbours = {
                (face[0], face[1] + 1): (right, negate(normal), down),
                (face[0], face[1] - 1): (negate(right), normal, down),
                (face[0] + 1, face[1]): (down, right, negate(normal)),
                (face[0] - 1, face[1]): (negate(down), right, normal),
            }
            for neighbour, frame in neighbours.items():
                if neighbour in faces and neighbour not in frames:
                    frames[neighbour] = frame
                    queue.append(neighbour)
        return frames

    def _direction_3d(self, frame, facing):
        _, right, down = frame
        return [right, down, negate(right), negate(down)][facing]

    def _to_3d(self, position):
        n = self.size
        face = (position[0] // n, position[1] // n)
        normal, right, down = self.frames[face]
        local_row, local_col = position[0] % n, position[1] % n
        point = add(scale(n, normal), scale(2 * local_col + 1 - n, right))
        return add(point, scale(2 * local_row + 1 - n, down))

    def wrap(self, board, position, facing):
        n = self.size
        frame = self.frames[(position[0] // n, position[1] // n)]
        normal = frame[0]
        travel = self._direction_3d(frame, facing)
        point = add(self._to_3d(position), add(travel, negate(normal)))
        new_travel = negate(normal)
        new_face = next(face for face, f in self.frames.items() if f[0] == travel)
        new_frame = self.frames[new_face]
        _, right, down = new_frame
        local_col = (dot(point, right) + n - 1) // 2
        local_row = (dot(point, down) + n - 1) // 2
        new_position = (new_face[0] * n + local_row, new_face[1] * n + local_col)
        new_facing = next(f for f in range(4) if self._direction_3d(new_frame, f) == new_travel)
        return new_position, new_facing


def walk(board, path, wrap):
    """Segue il percorso; `wrap(board, posizione, direzione)` dice dove si arriva uscendo dalla mappa."""
    position = min(cell for cell in board if cell[0] == 0)
    facing = 0
    for step in path:
        if step == "R":
            facing = (facing + 1) % 4
        elif step == "L":
            facing = (facing - 1) % 4
        else:
            for _ in range(step):
                d_row, d_col = DIRECTIONS[facing]
                next_position = (position[0] + d_row, position[1] + d_col)
                next_facing = facing
                if next_position not in board:
                    next_position, next_facing = wrap(board, position, facing)
                if board[next_position] == "#":
                    break
                position, facing = next_position, next_facing
    row, col = position
    return 1000 * (row + 1) + 4 * (col + 1) + facing


def part1(data):
    board, path = data
    return walk(board, path, flat_wrap)


def part2(data):
    board, path = data
    return walk(board, path, CubeFolding(board).wrap)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 6032
    assert part2(parse(EXAMPLE)) == 5031
    data = parse(read_input(22, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
