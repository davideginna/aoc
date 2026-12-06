"""2022 Day 2: Rock Paper Scissors - punteggio di una strategia di morra cinese."""
from aoc import read_input

EXAMPLE = "A Y\nB X\nC Z\n"

# Le mosse sono codificate come 0 = sasso, 1 = carta, 2 = forbici.
# Con questa codifica la mossa (m + 1) % 3 batte la mossa m.
SHAPE_SCORE = [1, 2, 3]
LOSS_SCORE, DRAW_SCORE, WIN_SCORE = 0, 3, 6


def parse(text):
    """Coppie (colonna avversario, colonna nostra) come indici 0..2."""
    rounds = []
    for line in text.strip().splitlines():
        opponent, ours = line.split()
        rounds.append((ord(opponent) - ord("A"), ord(ours) - ord("X")))
    return rounds


def round_score(opponent_move, our_move):
    if our_move == opponent_move:
        outcome = DRAW_SCORE
    elif our_move == (opponent_move + 1) % 3:
        outcome = WIN_SCORE
    else:
        outcome = LOSS_SCORE
    return SHAPE_SCORE[our_move] + outcome


def part1(rounds):
    """La seconda colonna è la nostra mossa (X = sasso, Y = carta, Z = forbici)."""
    return sum(round_score(opponent, ours) for opponent, ours in rounds)


def move_for_outcome(opponent_move, outcome):
    """Mossa da giocare per ottenere l'esito (0 = perdere, 1 = pareggiare, 2 = vincere).

    Perdere = mossa precedente (opponent - 1), pareggiare = stessa mossa,
    vincere = mossa successiva (opponent + 1): in tutti i casi opponent + outcome - 1.
    """
    return (opponent_move + outcome - 1) % 3


def part2(rounds):
    """La seconda colonna è l'esito voluto (X = perdere, Y = pareggiare, Z = vincere)."""
    return sum(
        round_score(opponent, move_for_outcome(opponent, outcome))
        for opponent, outcome in rounds
    )


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 15
    assert part2(parse(EXAMPLE)) == 12
    data = parse(read_input(2, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
