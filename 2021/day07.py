"""2021 Day 7: The Treachery of Whales - posizione di allineamento a costo minimo."""
from aoc import read_input

EXAMPLE = "16,1,2,0,4,2,7,1,2,14\n"


def parse(text):
    return [int(n) for n in text.strip().split(",")]


def triangular(n):
    """Costo crescente: 1 + 2 + ... + n."""
    return n * (n + 1) // 2


def min_total_cost(positions, cost_of_distance):
    """Prova tutte le posizioni tra min e max (poche migliaia nell'input: basta la forza bruta)."""
    return min(
        sum(cost_of_distance(abs(p - target)) for p in positions)
        for target in range(min(positions), max(positions) + 1)
    )


def part1(positions):
    return min_total_cost(positions, lambda distance: distance)


def part2(positions):
    return min_total_cost(positions, triangular)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 37
    assert part2(parse(EXAMPLE)) == 168
    data = parse(read_input(7, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
