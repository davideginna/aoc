"""2018 Day 9: Marble Mania - gioco delle biglie disposte in cerchio."""
import re
from collections import deque

from aoc import read_input

# (giocatori, ultima biglia, punteggio massimo atteso) dal testo
EXAMPLES = [
    (9, 25, 32),
    (10, 1618, 8317),
    (13, 7999, 146373),
    (17, 1104, 2764),
    (21, 6111, 54718),
    (30, 5807, 37305),
]


def parse(text):
    players, last_marble = map(int, re.findall(r"\d+", text))
    return players, last_marble


def play(players, last_marble):
    """Simula il gioco e restituisce il punteggio massimo.

    Il cerchio è una deque in cui la biglia corrente è sempre l'ultimo elemento:
    così spostarsi di k posizioni è una rotate(), in O(k) con k piccolo,
    invece degli inserimenti O(n) in mezzo a una lista.
    """
    scores = [0] * players
    circle = deque([0])
    for marble in range(1, last_marble + 1):
        if marble % 23 == 0:
            # 7 posizioni in senso antiorario: la biglia rimossa va al giocatore,
            # la nuova corrente è quella subito in senso orario.
            circle.rotate(7)
            scores[marble % players] += marble + circle.pop()
            circle.rotate(-1)
        else:
            # Inserimento tra la 1a e la 2a biglia in senso orario dalla corrente.
            circle.rotate(-1)
            circle.append(marble)
    return max(scores)


def part1(game):
    return play(*game)


def part2(game):
    players, last_marble = game
    return play(players, last_marble * 100)


if __name__ == "__main__":
    for example_players, example_last, expected in EXAMPLES:
        assert play(example_players, example_last) == expected
    data = parse(read_input(9, 2018))
    print("part1:", part1(data))
    print("part2:", part2(data))
