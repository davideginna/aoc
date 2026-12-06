"""2021 Day 4: Giant Squid - bingo: prima e ultima cartella vincente."""
from aoc import read_input

EXAMPLE = """7,4,9,5,11,17,23,2,0,14,21,24,10,16,13,6,15,25,12,22,18,20,8,19,3,26,1

22 13 17 11  0
 8  2 23  4 24
21  9 14 16  7
 6 10  3 18  5
 1 12 20 15 19

 3 15  0  2 22
 9 18 13 17  5
19  8  7 25 23
20 11 10 24  4
14 21 16 12  6

14 21 17 24  4
10 16 15  9 19
18  8 23 26 20
22 11 13  6  5
 2  0 12  3  7
"""


def parse(text):
    """Restituisce (numeri estratti, cartelle); ogni cartella è una lista di righe."""
    first_block, *board_blocks = text.strip().split("\n\n")
    draws = [int(n) for n in first_block.split(",")]
    boards = [
        [[int(n) for n in line.split()] for line in block.splitlines()]
        for block in board_blocks
    ]
    return draws, boards


def has_won(board, marked):
    rows = board
    columns = [list(column) for column in zip(*board)]
    return any(all(n in marked for n in line) for line in rows + columns)


def score(board, marked, last_draw):
    unmarked_sum = sum(n for row in board for n in row if n not in marked)
    return unmarked_sum * last_draw


def winning_scores(draws, boards):
    """Punteggi delle cartelle nell'ordine in cui vincono."""
    marked = set()
    remaining = list(boards)
    scores = []
    for draw in draws:
        marked.add(draw)
        still_playing = []
        for board in remaining:
            if has_won(board, marked):
                scores.append(score(board, marked, draw))
            else:
                still_playing.append(board)
        remaining = still_playing
    return scores


def part1(data):
    return winning_scores(*data)[0]


def part2(data):
    return winning_scores(*data)[-1]


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 4512
    assert part2(parse(EXAMPLE)) == 1924
    data = parse(read_input(4, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
