"""2017 Day 20: Particle Swarm - particelle con accelerazione costante e collisioni."""
import re
from collections import Counter

from aoc import read_input

EXAMPLE_1 = """p=< 3,0,0>, v=< 2,0,0>, a=<-1,0,0>
p=< 4,0,0>, v=< 0,0,0>, a=<-2,0,0>
"""

EXAMPLE_2 = """p=<-6,0,0>, v=< 3,0,0>, a=< 0,0,0>
p=<-4,0,0>, v=< 2,0,0>, a=< 0,0,0>
p=<-2,0,0>, v=< 1,0,0>, a=< 0,0,0>
p=< 3,0,0>, v=<-1,0,0>, a=< 0,0,0>
"""

# Istante "lontano" usato per stimare la particella che resta più vicina all'origine.
FAR_FUTURE = 10**6

# Tick simulati nella parte 2: ipotesi verificata sull'input reale, le ultime
# collisioni avvengono entro poche decine di tick.
COLLISION_TICKS = 1000


def parse(text):
    """Ogni particella è (posizione, velocità, accelerazione), ciascuna una tupla di 3 interi."""
    particles = []
    for line in text.strip().splitlines():
        numbers = list(map(int, re.findall(r"-?\d+", line)))
        particles.append((tuple(numbers[0:3]), tuple(numbers[3:6]), tuple(numbers[6:9])))
    return particles


def position_at(particle, t):
    """Posizione dopo t tick. Ogni tick aggiorna prima la velocità e poi la posizione,
    quindi p(t) = p + v*t + a*t*(t+1)/2."""
    p, v, a = particle
    return tuple(p[i] + v[i] * t + a[i] * t * (t + 1) // 2 for i in range(3))


def manhattan(point):
    return sum(abs(c) for c in point)


def part1(particles):
    """La particella più vicina all'origine nel lungo periodo: si valuta la distanza
    in un istante molto lontano usando la formula chiusa (niente simulazione)."""
    distances = [manhattan(position_at(particle, FAR_FUTURE)) for particle in particles]
    return distances.index(min(distances))


def tick(particle):
    p, v, a = particle
    v = tuple(v[i] + a[i] for i in range(3))
    p = tuple(p[i] + v[i] for i in range(3))
    return p, v, a


def part2(particles):
    """Simula per COLLISION_TICKS tick eliminando le particelle che occupano la stessa posizione."""
    for _ in range(COLLISION_TICKS):
        particles = [tick(particle) for particle in particles]
        occupancy = Counter(p for p, _, _ in particles)
        particles = [particle for particle in particles if occupancy[particle[0]] == 1]
    return len(particles)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE_1)) == 0
    assert part2(parse(EXAMPLE_2)) == 1
    data = parse(read_input(20, 2017))
    print("part1:", part1(data))
    print("part2:", part2(data))
