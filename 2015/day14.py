"""2015 Day 14: Reindeer Olympics - gara di renne che alternano volo e riposo."""
import re

from aoc import read_input

EXAMPLE = """Comet can fly 14 km/s for 10 seconds, but then must rest for 127 seconds.
Dancer can fly 16 km/s for 11 seconds, but then must rest for 162 seconds.
"""
RACE_SECONDS = 2503


def parse(text):
    """Per ogni renna: (velocità, secondi di volo, secondi di riposo)."""
    return [tuple(map(int, re.findall(r"\d+", line))) for line in text.strip().splitlines()]


def distance_after(reindeer, seconds):
    """Distanza percorsa dopo `seconds` secondi: cicli completi più il ciclo parziale."""
    speed, fly_time, rest_time = reindeer
    full_cycles, remainder = divmod(seconds, fly_time + rest_time)
    return speed * (full_cycles * fly_time + min(remainder, fly_time))


def part1(reindeers, seconds=RACE_SECONDS):
    return max(distance_after(r, seconds) for r in reindeers)


def part2(reindeers, seconds=RACE_SECONDS):
    """Ogni secondo, la renna (o le renne a pari merito) in testa guadagna un punto."""
    points = [0] * len(reindeers)
    for second in range(1, seconds + 1):
        distances = [distance_after(r, second) for r in reindeers]
        leader_distance = max(distances)
        for index, distance in enumerate(distances):
            if distance == leader_distance:
                points[index] += 1
    return max(points)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE), 1000) == 1120
    assert part2(parse(EXAMPLE), 1000) == 689
    data = parse(read_input(14, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
