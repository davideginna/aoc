"""2019 Day 10: Monitoring Station - asteroidi visibili e laser rotante.

Due asteroidi sono sulla stessa linea di vista dalla stazione se il vettore che li
separa dalla stazione, diviso per il MCD delle componenti, è lo stesso: quindi il
numero di asteroidi visibili è il numero di direzioni distinte.
"""
import math

from aoc import read_input

EXAMPLE_SMALL = ".#..#\n.....\n#####\n....#\n...##\n"
EXAMPLE_LARGE = """.#..##.###...#######
##.############..##.
.#.######.########.#
.###.#######.####.#.
#####.##.#.##.###.##
..#####..#.#########
####################
#.####....###.#.#.##
##.#################
#####.##.###..####..
..######..##.#######
####.##.####...##..#
.#####..#.######.###
##...#.##########...
#.##########.#######
.####.#.###.###.#.##
....##.##.###..#####
.#.#.###########.###
#.#.#.#####.####.###
###.##.####.##.#..##
"""


def parse(text):
    return [(x, y) for y, line in enumerate(text.split()) for x, ch in enumerate(line) if ch == "#"]


def direction(station, asteroid):
    """Vettore ridotto (dx, dy) da station verso asteroid; y cresce verso il basso."""
    dx, dy = asteroid[0] - station[0], asteroid[1] - station[1]
    divisor = math.gcd(dx, dy)
    return dx // divisor, dy // divisor


def visible_count(station, asteroids):
    return len({direction(station, a) for a in asteroids if a != station})


def best_station(asteroids):
    return max(asteroids, key=lambda station: visible_count(station, asteroids))


def part1(asteroids):
    return visible_count(best_station(asteroids), asteroids)


def clockwise_angle(dx, dy):
    """Angolo in senso orario partendo dall'alto (dy negativo), in [0, 2*pi)."""
    return math.atan2(dx, -dy) % (2 * math.pi)


def vaporization_order(station, asteroids):
    """Raggruppa gli asteroidi per direzione, ordinati dal più vicino; il laser fa
    giri completi e a ogni giro colpisce il primo asteroide rimasto in ogni direzione."""
    by_direction = {}
    for asteroid in asteroids:
        if asteroid != station:
            by_direction.setdefault(direction(station, asteroid), []).append(asteroid)
    for group in by_direction.values():
        group.sort(key=lambda a: abs(a[0] - station[0]) + abs(a[1] - station[1]))
    sweep = sorted(by_direction, key=lambda d: clockwise_angle(*d))

    order = []
    while len(order) < len(asteroids) - 1:
        for d in sweep:
            if by_direction[d]:
                order.append(by_direction[d].pop(0))
    return order


def part2(asteroids):
    x, y = vaporization_order(best_station(asteroids), asteroids)[199]
    return x * 100 + y


if __name__ == "__main__":
    assert best_station(parse(EXAMPLE_SMALL)) == (3, 4)
    assert part1(parse(EXAMPLE_SMALL)) == 8
    assert best_station(parse(EXAMPLE_LARGE)) == (11, 13)
    assert part1(parse(EXAMPLE_LARGE)) == 210
    assert part2(parse(EXAMPLE_LARGE)) == 802
    data = parse(read_input(10, 2019))
    print("part1:", part1(data))
    print("part2:", part2(data))
