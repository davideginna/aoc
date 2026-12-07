"""2018 Day 24: Immune System Simulator 20XX - battaglia a turni tra due eserciti di gruppi.

Ogni round ha due fasi:
1. selezione dei bersagli: i gruppi scelgono in ordine di potenza effettiva decrescente
   (pareggio: iniziativa più alta) il nemico a cui farebbero più danno (pareggi: potenza
   effettiva del bersaglio, poi sua iniziativa); un nemico può essere scelto una volta sola
   e se il danno sarebbe 0 non si sceglie nessuno;
2. attacco: in ordine di iniziativa decrescente; un gruppo eliminato non attacca e il danno
   si ricalcola con le unità rimaste in quel momento.
"""
import re
from dataclasses import dataclass

from aoc import read_input

IMMUNE, INFECTION = "Immune System", "Infection"

EXAMPLE = """Immune System:
17 units each with 5390 hit points (weak to radiation, bludgeoning) with an attack that does 4507 fire damage at initiative 2
989 units each with 1274 hit points (immune to fire; weak to bludgeoning, slashing) with an attack that does 25 slashing damage at initiative 3

Infection:
801 units each with 4706 hit points (weak to radiation) with an attack that does 116 bludgeoning damage at initiative 1
4485 units each with 2961 hit points (immune to radiation; weak to fire, cold) with an attack that does 12 slashing damage at initiative 4
"""

GROUP_PATTERN = re.compile(
    r"(\d+) units each with (\d+) hit points (?:\(([^)]*)\) )?"
    r"with an attack that does (\d+) (\w+) damage at initiative (\d+)"
)


@dataclass
class Group:
    army: str
    units: int
    hit_points: int
    weaknesses: frozenset
    immunities: frozenset
    attack_damage: int
    attack_type: str
    initiative: int

    @property
    def effective_power(self):
        return self.units * self.attack_damage

    def damage_to(self, defender):
        """Danno che questo gruppo infliggerebbe a defender (immunità: 0, debolezza: doppio)."""
        if self.attack_type in defender.immunities:
            return 0
        if self.attack_type in defender.weaknesses:
            return 2 * self.effective_power
        return self.effective_power


def parse_modifiers(text):
    """Da "immune to fire; weak to bludgeoning, slashing" a (debolezze, immunità)."""
    weaknesses, immunities = frozenset(), frozenset()
    for part in (text or "").split(";"):
        part = part.strip()
        if not part:
            continue
        kind, _, types = part.partition(" to ")
        type_set = frozenset(t.strip() for t in types.split(","))
        if kind == "weak":
            weaknesses = type_set
        else:
            immunities = type_set
    return weaknesses, immunities


def parse(text):
    """Lista di gruppi. Le descrizioni possono andare a capo: si uniscono le righe."""
    groups = []
    for block in text.strip().split("\n\n"):
        header, _, body = block.partition(":")
        army = header.strip()
        for match in GROUP_PATTERN.finditer(" ".join(body.split())):
            units, hit_points, modifiers, damage, attack_type, initiative = match.groups()
            weaknesses, immunities = parse_modifiers(modifiers)
            groups.append(
                (army, int(units), int(hit_points), weaknesses, immunities,
                 int(damage), attack_type, int(initiative))
            )
    return groups


def select_targets(groups):
    """Fase 1: dizionario attaccante -> difensore (per indice nella lista groups)."""
    order = sorted(range(len(groups)),
                   key=lambda i: (-groups[i].effective_power, -groups[i].initiative))
    chosen = {}
    taken = set()
    for attacker_index in order:
        attacker = groups[attacker_index]
        candidates = [
            i for i, defender in enumerate(groups)
            if defender.army != attacker.army and i not in taken
            and attacker.damage_to(defender) > 0
        ]
        if not candidates:
            continue
        best = max(candidates, key=lambda i: (attacker.damage_to(groups[i]),
                                              groups[i].effective_power,
                                              groups[i].initiative))
        chosen[attacker_index] = best
        taken.add(best)
    return chosen


def fight(data, boost=0):
    """Simula la battaglia. Restituisce (esercito vincitore o None se stallo, unità rimaste).

    Stallo: se in un round non muore nessuna unità, non morirà più nessuno (lo stato
    non cambia), quindi la battaglia non finirebbe mai.
    """
    groups = [Group(*spec) for spec in data]
    for group in groups:
        if group.army == IMMUNE:
            group.attack_damage += boost
    while len({group.army for group in groups}) == 2:
        targets = select_targets(groups)
        total_killed = 0
        for attacker_index in sorted(targets, key=lambda i: -groups[i].initiative):
            attacker = groups[attacker_index]
            if attacker.units <= 0:
                continue
            defender = groups[targets[attacker_index]]
            killed = min(defender.units, attacker.damage_to(defender) // defender.hit_points)
            defender.units -= killed
            total_killed += killed
        if total_killed == 0:
            return None, sum(group.units for group in groups)
        groups = [group for group in groups if group.units > 0]
    return groups[0].army, sum(group.units for group in groups)


def part1(data):
    _, remaining_units = fight(data)
    return remaining_units


def part2(data):
    """Boost minimo con cui vince il sistema immunitario: ricerca lineare.

    Lineare e non binaria perché l'esito non è garantito monotono nel boost
    (e alcuni boost portano a uno stallo, trattato come non vittoria).
    """
    boost = 1
    while True:
        winner, remaining_units = fight(data, boost)
        if winner == IMMUNE:
            return remaining_units
        boost += 1


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 5216
    assert fight(parse(EXAMPLE), 1570) == (IMMUNE, 51)
    data = parse(read_input(24, 2018))
    print("part1:", part1(data))
    print("part2:", part2(data))
