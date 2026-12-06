"""2022 Day 9: Rope Bridge - una corda i cui nodi seguono la testa sulla griglia."""
from aoc import read_input

EXAMPLE = "R 4\nU 4\nL 3\nD 1\nR 4\nD 1\nL 5\nR 2\n"
LARGER_EXAMPLE = "R 5\nU 8\nL 8\nD 3\nR 17\nD 10\nL 25\nU 20\n"

DIRECTIONS = {"R": (1, 0), "L": (-1, 0), "U": (0, 1), "D": (0, -1)}


def parse(text):
    return [(line.split()[0], int(line.split()[1])) for line in text.strip().splitlines()]


def sign(value):
    return (value > 0) - (value < 0)


def follow(head, tail):
    """Nuova posizione del nodo `tail` dopo che `head` si è spostato.
    Se non sono più adiacenti (anche in diagonale), tail fa un passo verso head
    su ciascun asse (al massimo 1 per asse)."""
    dx, dy = head[0] - tail[0], head[1] - tail[1]
    if abs(dx) <= 1 and abs(dy) <= 1:
        return tail
    return (tail[0] + sign(dx), tail[1] + sign(dy))


def count_tail_positions(moves, knots):
    """Simula una corda di `knots` nodi e conta le celle visitate dall'ultimo."""
    rope = [(0, 0)] * knots
    visited = {rope[-1]}
    for direction, steps in moves:
        dx, dy = DIRECTIONS[direction]
        for _ in range(steps):
            rope[0] = (rope[0][0] + dx, rope[0][1] + dy)
            for i in range(1, knots):
                rope[i] = follow(rope[i - 1], rope[i])
            visited.add(rope[-1])
    return len(visited)


def part1(moves):
    return count_tail_positions(moves, 2)


def part2(moves):
    return count_tail_positions(moves, 10)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 13
    assert part2(parse(EXAMPLE)) == 1
    assert part2(parse(LARGER_EXAMPLE)) == 36
    data = parse(read_input(9, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
