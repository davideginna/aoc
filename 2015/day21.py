"""2015 Day 21: RPG Simulator 20XX - scelta dell'equipaggiamento per battere il boss.

Le combinazioni possibili sono poche (5 armi x 6 armature x 22 scelte di anelli), quindi si provano tutte.
"""
from itertools import combinations

from aoc import read_input

PLAYER_HIT_POINTS = 100

# (costo, danno, armatura)
WEAPONS = [(8, 4, 0), (10, 5, 0), (25, 6, 0), (40, 7, 0), (74, 8, 0)]
ARMORS = [(13, 0, 1), (31, 0, 2), (53, 0, 3), (75, 0, 4), (102, 0, 5)]
RINGS = [(25, 1, 0), (50, 2, 0), (100, 3, 0), (20, 0, 1), (40, 0, 2), (80, 0, 3)]


def parse(text):
    """Restituisce (punti vita, danno, armatura) del boss."""
    return tuple(int(line.split(":")[1]) for line in text.strip().splitlines())


def loadouts():
    """Tutti gli equipaggiamenti validi: 1 arma, 0-1 armature, 0-2 anelli distinti.
    Restituisce (costo, danno, armatura) totali."""
    armor_choices = [()] + [(armor,) for armor in ARMORS]
    ring_choices = [combo for count in range(3) for combo in combinations(RINGS, count)]
    for weapon in WEAPONS:
        for armor in armor_choices:
            for rings in ring_choices:
                items = (weapon, *armor, *rings)
                yield tuple(sum(values) for values in zip(*items))


def turns_to_kill(hit_points, damage, armor):
    per_hit = max(1, damage - armor)
    return -(-hit_points // per_hit)  # divisione arrotondata per eccesso


def player_wins(player, boss):
    """Il giocatore attacca per primo: vince se gli servono al più tanti turni quanti al boss."""
    player_hp, player_damage, player_armor = player
    boss_hp, boss_damage, boss_armor = boss
    return turns_to_kill(boss_hp, player_damage, boss_armor) <= turns_to_kill(player_hp, boss_damage, player_armor)


def part1(boss):
    return min(cost for cost, damage, armor in loadouts()
               if player_wins((PLAYER_HIT_POINTS, damage, armor), boss))


def part2(boss):
    return max(cost for cost, damage, armor in loadouts()
               if not player_wins((PLAYER_HIT_POINTS, damage, armor), boss))


if __name__ == "__main__":
    assert player_wins((8, 5, 5), (12, 7, 2))
    data = parse(read_input(21, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
