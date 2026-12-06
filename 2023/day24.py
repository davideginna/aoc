"""2023 Day 24: Never Tell Me The Odds - traiettorie rettilinee di chicchi di grandine.

Parte 1: intersezione di due rette nel piano XY risolvendo un sistema 2x2
(regola di Cramer) con aritmetica esatta (Fraction).

Parte 2: cerchiamo posizione P e velocità V del sasso tali che per ogni chicco
i (posizione p_i, velocità v_i) esista un tempo t con P + V t = p_i + v_i t.
Questo equivale a dire che P - p_i e V - v_i sono paralleli:
    (P - p_i) x (V - v_i) = 0
Espandendo: P x V - P x v_i - p_i x V + p_i x v_i = 0. Il termine P x V,
l'unico non lineare, è uguale per tutti i chicchi: sottraendo l'equazione del
chicco j da quella del chicco i si ottengono 3 equazioni lineari in P e V:
    P x (v_j - v_i) + (p_j - p_i) x V = p_j x v_j - p_i x v_i
Due coppie di chicchi danno 6 equazioni nelle 6 incognite, risolte con
l'eliminazione di Gauss in aritmetica esatta. Se il sistema scelto è singolare
(chicchi paralleli) si prova con la terna successiva.
"""
from fractions import Fraction
from itertools import combinations

from aoc import read_input

EXAMPLE = """19, 13, 30 @ -2,  1, -2
18, 19, 22 @ -1, -1, -2
20, 25, 34 @ -2, -2, -4
12, 31, 28 @ -1, -2, -1
20, 19, 15 @  1, -5, -3
"""


def parse(text):
    """Ogni chicco è una coppia (posizione, velocità) di triple di interi."""
    hailstones = []
    for line in text.strip().splitlines():
        position, velocity = line.split("@")
        hailstones.append((tuple(int(v) for v in position.split(",")),
                           tuple(int(v) for v in velocity.split(","))))
    return hailstones


def crossing_point_xy(first, second):
    """Punto in cui si incrociano le traiettorie nel piano XY, solo se nel futuro
    per entrambi i chicchi; altrimenti None (anche per traiettorie parallele)."""
    (x1, y1, _), (vx1, vy1, _) = first
    (x2, y2, _), (vx2, vy2, _) = second
    # x1 + vx1 t = x2 + vx2 s,  y1 + vy1 t = y2 + vy2 s
    determinant = vx1 * (-vy2) - (-vx2) * vy1
    if determinant == 0:
        return None
    dx, dy = x2 - x1, y2 - y1
    t = Fraction(dx * (-vy2) - (-vx2) * dy, determinant)
    s = Fraction(vx1 * dy - vy1 * dx, determinant)
    if t < 0 or s < 0:
        return None
    return x1 + vx1 * t, y1 + vy1 * t


def part1(hailstones, low=200000000000000, high=400000000000000):
    count = 0
    for first, second in combinations(hailstones, 2):
        point = crossing_point_xy(first, second)
        if point and all(low <= coordinate <= high for coordinate in point):
            count += 1
    return count


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def subtract(a, b):
    return tuple(x - y for x, y in zip(a, b))


def pair_equations(first, second):
    """Le 3 righe (coefficienti di Px, Py, Pz, Vx, Vy, Vz | termine noto) per una coppia."""
    (p_i, v_i), (p_j, v_j) = first, second
    dv, dp = subtract(v_j, v_i), subtract(p_j, p_i)
    rhs = subtract(cross(p_j, v_j), cross(p_i, v_i))
    units = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    # la colonna di un'incognita è il contributo di un vettore unitario in quella posizione
    columns = [cross(e, dv) for e in units] + [cross(dp, e) for e in units]
    return [[column[axis] for column in columns] + [rhs[axis]] for axis in range(3)]


def solve_linear_system(rows):
    """Eliminazione di Gauss-Jordan su una matrice aumentata n x (n+1).
    Restituisce la lista delle soluzioni come Fraction, oppure None se singolare."""
    matrix = [[Fraction(value) for value in row] for row in rows]
    size = len(matrix)
    for col in range(size):
        pivot = next((r for r in range(col, size) if matrix[r][col] != 0), None)
        if pivot is None:
            return None
        matrix[col], matrix[pivot] = matrix[pivot], matrix[col]
        for r in range(size):
            if r != col and matrix[r][col] != 0:
                factor = matrix[r][col] / matrix[col][col]
                matrix[r] = [a - factor * b for a, b in zip(matrix[r], matrix[col])]
    return [matrix[i][size] / matrix[i][i] for i in range(size)]


def part2(hailstones):
    for a, b, c in combinations(hailstones, 3):
        solution = solve_linear_system(pair_equations(a, b) + pair_equations(a, c))
        if solution is not None:
            position = solution[:3]
            assert all(value.denominator == 1 for value in position)
            return int(sum(position))
    raise ValueError("nessuna terna di chicchi dà un sistema risolvibile")


if __name__ == "__main__":
    assert part1(parse(EXAMPLE), 7, 27) == 2
    assert part2(parse(EXAMPLE)) == 47
    data = parse(read_input(24, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
