"""2022 Day 15: Beacon Exclusion Zone - sensori con raggio in distanza di Manhattan."""
import re

from aoc import read_input

EXAMPLE = """Sensor at x=2, y=18: closest beacon is at x=-2, y=15
Sensor at x=9, y=16: closest beacon is at x=10, y=16
Sensor at x=13, y=2: closest beacon is at x=15, y=3
Sensor at x=12, y=14: closest beacon is at x=10, y=16
Sensor at x=10, y=20: closest beacon is at x=10, y=16
Sensor at x=14, y=17: closest beacon is at x=10, y=16
Sensor at x=8, y=7: closest beacon is at x=2, y=10
Sensor at x=2, y=0: closest beacon is at x=2, y=10
Sensor at x=0, y=11: closest beacon is at x=2, y=10
Sensor at x=20, y=14: closest beacon is at x=25, y=17
Sensor at x=17, y=20: closest beacon is at x=21, y=22
Sensor at x=16, y=7: closest beacon is at x=15, y=3
Sensor at x=14, y=3: closest beacon is at x=15, y=3
Sensor at x=20, y=1: closest beacon is at x=15, y=3
"""


def parse(text):
    """Lista di (sensore, beacon più vicino), ciascuno come (x, y)."""
    readings = []
    for line in text.strip().splitlines():
        sx, sy, bx, by = map(int, re.findall(r"-?\d+", line))
        readings.append(((sx, sy), (bx, by)))
    return readings


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def covered_intervals(readings, row):
    """Intervalli [inizio, fine] di x coperti dai sensori sulla riga `row`,
    ordinati e fusi tra loro (nessuna sovrapposizione né adiacenza)."""
    intervals = []
    for sensor, beacon in readings:
        half_width = manhattan(sensor, beacon) - abs(sensor[1] - row)
        if half_width >= 0:
            intervals.append((sensor[0] - half_width, sensor[0] + half_width))
    intervals.sort()
    merged = []
    for start, end in intervals:
        if merged and start <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged


def part1(readings, row=2_000_000):
    covered = sum(end - start + 1 for start, end in covered_intervals(readings, row))
    beacons_on_row = {beacon for _, beacon in readings if beacon[1] == row}
    return covered - len(beacons_on_row)


def is_covered(readings, point):
    return any(manhattan(sensor, point) <= manhattan(sensor, beacon) for sensor, beacon in readings)


def part2(readings, limit=4_000_000):
    """Il punto cercato è unico, quindi deve trovarsi appena fuori dal bordo di più
    sensori: tipicamente all'incrocio di due bordi "a distanza r + 1" con pendenze
    opposte. Ogni bordo è fatto di segmenti sulle rette y = x + a e y = -x + b:
    si provano tutte le intersezioni (a, b) dentro l'area e si tiene quella non coperta.
    Per sicurezza si provano anche i quattro angoli dell'area di ricerca, l'unico
    caso in cui il punto potrebbe non stare su un incrocio del genere."""
    rising, falling = set(), set()  # valori di a (y = x + a) e di b (y = -x + b)
    for sensor, beacon in readings:
        sx, sy = sensor
        reach = manhattan(sensor, beacon) + 1
        rising.update((sy - sx + reach, sy - sx - reach))
        falling.update((sy + sx + reach, sy + sx - reach))
    candidates = [(0, 0), (0, limit), (limit, 0), (limit, limit)]
    for a in rising:
        for b in falling:
            if (b - a) % 2 == 0:  # intersezione a coordinate intere
                candidates.append(((b - a) // 2, (a + b) // 2))
    for x, y in candidates:
        if 0 <= x <= limit and 0 <= y <= limit and not is_covered(readings, (x, y)):
            return x * 4_000_000 + y
    raise ValueError("nessuna posizione libera trovata")


if __name__ == "__main__":
    assert part1(parse(EXAMPLE), row=10) == 26
    assert part2(parse(EXAMPLE), limit=20) == 56000011
    data = parse(read_input(15, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
