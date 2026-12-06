"""2021 Day 17: Trick Shot - traiettorie di una sonda verso un'area bersaglio.

Si assume (come nel testo e nell'input) che il bersaglio sia a x positive e y negative.
Così le velocità iniziali utili sono limitate:
- vx in [1, x_max]: oltre si supera il bersaglio già al primo passo;
- vy in [y_min, -y_min - 1]: lanciando verso l'alto con vy la sonda ripassa per y=0
  con velocità -vy-1, quindi con vy >= -y_min salta il bersaglio al passo successivo.
Si prova ogni coppia simulando il volo.
"""
import re

from aoc import read_input

EXAMPLE = "target area: x=20..30, y=-10..-5\n"


def parse(text):
    x_min, x_max, y_min, y_max = map(int, re.findall(r"-?\d+", text))
    return x_min, x_max, y_min, y_max


def hits_target(vx, vy, target):
    """True se la sonda lanciata con velocità (vx, vy) entra nel bersaglio a fine di un passo."""
    x_min, x_max, y_min, y_max = target
    x = y = 0
    while x <= x_max and y >= y_min:
        if x >= x_min and y <= y_max:
            return True
        x += vx
        y += vy
        vx -= (vx > 0)  # trascinamento verso 0 (vx non è mai negativa qui)
        vy -= 1          # gravità
    return False


def hitting_velocities(target):
    x_min, x_max, y_min, y_max = target
    return [
        (vx, vy)
        for vx in range(1, x_max + 1)
        for vy in range(y_min, -y_min)
        if hits_target(vx, vy, target)
    ]


def part1(target):
    """Altezza massima: con vy positiva la quota massima è vy*(vy+1)/2."""
    best_vy = max(vy for _, vy in hitting_velocities(target))
    return best_vy * (best_vy + 1) // 2


def part2(target):
    return len(hitting_velocities(target))


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 45
    assert part2(parse(EXAMPLE)) == 112
    data = parse(read_input(17, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
