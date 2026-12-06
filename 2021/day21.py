"""2021 Day 21: Dirac Dice - gioco a due giocatori su una pista circolare di 10 caselle.

Parte 2: ogni lancio del dado quantico divide l'universo in 3. Il numero di vittorie
si conta con una ricorsione memoizzata sullo stato (posizioni, punteggi, giocatore di turno),
raggruppando i 27 esiti dei tre lanci per somma (da 3 a 9, con la loro molteplicità).
"""
from collections import Counter
from functools import cache
from itertools import product

from aoc import read_input

EXAMPLE = "Player 1 starting position: 4\nPlayer 2 starting position: 8\n"

BOARD_SIZE = 10
# Somma di tre lanci del dado a 3 facce -> numero di universi in cui si ottiene.
DIRAC_ROLL_COUNTS = Counter(sum(rolls) for rolls in product((1, 2, 3), repeat=3))


def parse(text):
    return tuple(int(line.split(":")[1]) for line in text.strip().splitlines())


def move(position, steps):
    """Posizioni da 1 a 10: dopo il 10 si torna all'1."""
    return (position - 1 + steps) % BOARD_SIZE + 1


def part1(start_positions):
    positions = list(start_positions)
    scores = [0, 0]
    rolls = 0
    player = 0
    while True:
        # dado deterministico: 1, 2, ..., 100, 1, ...
        steps = sum((rolls + i) % 100 + 1 for i in range(3))
        rolls += 3
        positions[player] = move(positions[player], steps)
        scores[player] += positions[player]
        if scores[player] >= 1000:
            return scores[1 - player] * rolls
        player = 1 - player


@cache
def count_wins(current_pos, current_score, other_pos, other_score):
    """Vittorie (del giocatore di turno, dell'altro) a partire da questo stato, con obiettivo 21.
    Dopo ogni mossa i ruoli si scambiano, quindi la chiamata ricorsiva restituisce i valori invertiti."""
    current_wins = other_wins = 0
    for steps, universes in DIRAC_ROLL_COUNTS.items():
        new_pos = move(current_pos, steps)
        new_score = current_score + new_pos
        if new_score >= 21:
            current_wins += universes
        else:
            next_other_wins, next_current_wins = count_wins(other_pos, other_score, new_pos, new_score)
            current_wins += universes * next_current_wins
            other_wins += universes * next_other_wins
    return current_wins, other_wins


def part2(start_positions):
    first, second = start_positions
    return max(count_wins(first, 0, second, 0))


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 739785
    assert part2(parse(EXAMPLE)) == 444356092776315
    data = parse(read_input(21, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
