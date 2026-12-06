"""2020 Day 22: Crab Combat - gioco di carte, semplice e ricorsivo."""
from collections import deque

from aoc import read_input

EXAMPLE = """Player 1:
9
2
6
3
1

Player 2:
5
8
4
7
10
"""


def parse(text):
    """Due liste di carte, dalla cima al fondo del mazzo."""
    return [
        [int(line) for line in block.splitlines()[1:]]
        for block in text.strip().split("\n\n")
    ]


def score(deck):
    return sum(position * card for position, card in enumerate(reversed(deck), start=1))


def play_combat(deck1, deck2):
    """Gioco semplice: vince la carta più alta. Restituisce il mazzo del vincitore."""
    deck1, deck2 = deque(deck1), deque(deck2)
    while deck1 and deck2:
        card1, card2 = deck1.popleft(), deck2.popleft()
        if card1 > card2:
            deck1.extend((card1, card2))
        else:
            deck2.extend((card2, card1))
    return deck1 or deck2


def part1(decks):
    return score(play_combat(*decks))



def play_recursive_combat(deck1, deck2):
    """Gioco ricorsivo. Restituisce (numero del vincitore, mazzo del vincitore).

    Una configurazione già vista nella stessa partita fa vincere subito il giocatore 1.
    """
    deck1, deck2 = deque(deck1), deque(deck2)
    seen_configurations = set()
    while deck1 and deck2:
        configuration = (tuple(deck1), tuple(deck2))
        if configuration in seen_configurations:
            return 1, deck1
        seen_configurations.add(configuration)

        card1, card2 = deck1.popleft(), deck2.popleft()
        if len(deck1) >= card1 and len(deck2) >= card2:
            round_winner, _ = play_recursive_combat(list(deck1)[:card1], list(deck2)[:card2])
        else:
            round_winner = 1 if card1 > card2 else 2

        if round_winner == 1:
            deck1.extend((card1, card2))
        else:
            deck2.extend((card2, card1))
    return (1, deck1) if deck1 else (2, deck2)


def part2(decks):
    _, winning_deck = play_recursive_combat(*decks)
    return score(winning_deck)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 306
    assert part2(parse(EXAMPLE)) == 291
    data = parse(read_input(22, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
