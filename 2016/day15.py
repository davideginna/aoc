"""2016 Day 15: Timing is Everything - dischi rotanti da attraversare tutti allineati."""
import re

from aoc import read_input

EXAMPLE = """Disc #1 has 5 positions; at time=0, it is at position 4.
Disc #2 has 2 positions; at time=0, it is at position 1.
"""

DISC = re.compile(r"Disc #(\d+) has (\d+) positions; at time=0, it is at position (\d+)\.")


def parse(text):
    """Lista di dischi (numero, posizioni, posizione iniziale)."""
    return [tuple(map(int, DISC.fullmatch(line).groups())) for line in text.strip().splitlines()]


def first_good_time(discs):
    """Primo istante t in cui premere il pulsante.

    La capsula raggiunge il disco k al tempo t + k, quindi serve
    (start + t + k) % positions == 0 per ogni disco. Si soddisfano i dischi uno alla volta
    (setaccio del teorema cinese del resto): una volta trovato un t valido per i dischi
    già considerati, si avanza a passi pari al prodotto dei loro periodi (che nell'input
    sono primi tra loro), così le condizioni già soddisfatte restano vere.
    """
    time, step = 0, 1
    for number, positions, start in discs:
        while (start + time + number) % positions != 0:
            time += step
        step *= positions
    return time


def part1(discs):
    return first_good_time(discs)


def part2(discs):
    """Un disco in più sotto l'ultimo: 11 posizioni, inizialmente in posizione 0."""
    return first_good_time(discs + [(len(discs) + 1, 11, 0)])


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 5
    discs = parse(read_input(15, 2016))
    print("part1:", part1(discs))
    print("part2:", part2(discs))
