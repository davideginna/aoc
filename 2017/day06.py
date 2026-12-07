"""2017 Day 6: Memory Reallocation - ridistribuzione dei blocchi fino a una configurazione ripetuta."""
from aoc import read_input


def parse(text):
    return [int(n) for n in text.split()]


def redistribute(banks):
    """Svuota il banco più pieno (a parità, quello con indice minore) e ne distribuisce
    i blocchi uno alla volta sui banchi successivi, in modo circolare. Restituisce una nuova tupla."""
    banks = list(banks)
    source = banks.index(max(banks))
    blocks = banks[source]
    banks[source] = 0
    for step in range(1, blocks + 1):
        banks[(source + step) % len(banks)] += 1
    return tuple(banks)


def find_cycle(banks):
    """Restituisce (cicli fatti prima di rivedere una configurazione, lunghezza del loop)."""
    seen_at = {}  # configurazione -> numero del ciclo in cui è comparsa
    state = tuple(banks)
    cycles = 0
    while state not in seen_at:
        seen_at[state] = cycles
        state = redistribute(state)
        cycles += 1
    return cycles, cycles - seen_at[state]


def part1(banks):
    cycles, _ = find_cycle(banks)
    return cycles


def part2(banks):
    _, loop_length = find_cycle(banks)
    return loop_length


if __name__ == "__main__":
    assert part1([0, 2, 7, 0]) == 5
    assert part2([0, 2, 7, 0]) == 4
    data = parse(read_input(6, 2017))
    print("part1:", part1(data))
    print("part2:", part2(data))
