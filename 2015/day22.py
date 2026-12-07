"""2015 Day 22: Wizard Simulator 20XX - minimo mana speso per battere il boss.

Ricerca di Dijkstra sugli stati della partita, ordinati per mana speso: il primo stato in cui il boss
muore è quello col minimo costo. Uno stato è catturato all'inizio del turno del giocatore.
"""
import heapq
from dataclasses import dataclass, replace

from aoc import read_input

PLAYER_HIT_POINTS = 50
PLAYER_MANA = 500

# nome: (costo, durata dell'effetto; 0 = istantaneo)
SPELLS = {
    "Magic Missile": (53, 0),
    "Drain": (73, 0),
    "Shield": (113, 6),
    "Poison": (173, 6),
    "Recharge": (229, 5),
}


@dataclass(frozen=True, order=True)
class State:
    player_hp: int
    mana: int
    boss_hp: int
    shield_timer: int = 0
    poison_timer: int = 0
    recharge_timer: int = 0


def parse(text):
    """Restituisce (punti vita, danno) del boss."""
    hit_points, damage = (int(line.split(":")[1]) for line in text.strip().splitlines())
    return hit_points, damage


def apply_effects(state):
    """Effetti attivi all'inizio di ogni turno (del giocatore e del boss)."""
    boss_hp, mana = state.boss_hp, state.mana
    if state.poison_timer:
        boss_hp -= 3
    if state.recharge_timer:
        mana += 101
    return replace(
        state,
        boss_hp=boss_hp,
        mana=mana,
        shield_timer=max(0, state.shield_timer - 1),
        poison_timer=max(0, state.poison_timer - 1),
        recharge_timer=max(0, state.recharge_timer - 1),
    )


def cast(state, spell):
    """Lancia l'incantesimo, oppure None se non è permesso (mana insufficiente o effetto già attivo)."""
    cost, duration = SPELLS[spell]
    if cost > state.mana:
        return None
    state = replace(state, mana=state.mana - cost)
    if spell == "Magic Missile":
        return replace(state, boss_hp=state.boss_hp - 4)
    if spell == "Drain":
        return replace(state, boss_hp=state.boss_hp - 2, player_hp=state.player_hp + 2)
    timer_field = {"Shield": "shield_timer", "Poison": "poison_timer", "Recharge": "recharge_timer"}[spell]
    if getattr(state, timer_field):
        return None
    return replace(state, **{timer_field: duration})


def start_player_turn(state, hard_mode):
    """Inizio del turno del giocatore: in modalità difficile perde 1 punto vita, poi gli effetti.
    Restituisce None se il giocatore muore."""
    if hard_mode:
        state = replace(state, player_hp=state.player_hp - 1)
        if state.player_hp <= 0:
            return None
    return apply_effects(state)


def play_round(state, spell, boss_damage):
    """Il giocatore lancia `spell` (effetti di inizio turno già applicati), poi gioca il boss.
    Restituisce lo stato all'inizio del turno successivo del giocatore (con boss_hp <= 0 se il boss
    è morto), oppure None se il giocatore perde o non può lanciare l'incantesimo."""
    state = cast(state, spell)
    if state is None or state.boss_hp <= 0:
        return state
    state = apply_effects(state)
    if state.boss_hp <= 0:
        return state
    armor = 7 if state.shield_timer else 0
    state = replace(state, player_hp=state.player_hp - max(1, boss_damage - armor))
    return state if state.player_hp > 0 else None


def least_mana_to_win(boss, player_hp=PLAYER_HIT_POINTS, mana=PLAYER_MANA, hard_mode=False):
    boss_hp, boss_damage = boss
    queue = [(0, State(player_hp=player_hp, mana=mana, boss_hp=boss_hp))]
    seen = set()
    while queue:
        spent, state = heapq.heappop(queue)
        if state.boss_hp <= 0:
            return spent
        if state in seen:
            continue
        seen.add(state)
        state = start_player_turn(state, hard_mode)
        if state is None:
            continue
        if state.boss_hp <= 0:  # ucciso dagli effetti a inizio turno
            return spent
        for spell, (cost, _) in SPELLS.items():
            next_state = play_round(state, spell, boss_damage)
            if next_state is not None:
                heapq.heappush(queue, (spent + cost, next_state))
    raise ValueError("nessuna strategia vincente")


def part1(boss):
    return least_mana_to_win(boss)


def part2(boss):
    """Modalità difficile: il giocatore perde 1 punto vita all'inizio di ogni suo turno."""
    return least_mana_to_win(boss, hard_mode=True)


if __name__ == "__main__":
    assert least_mana_to_win((13, 8), player_hp=10, mana=250) == 173 + 53
    assert least_mana_to_win((14, 8), player_hp=10, mana=250) == 229 + 113 + 73 + 173 + 53
    data = parse(read_input(22, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
