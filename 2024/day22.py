"""2024 Day 22: Monkey Market - generatore pseudo-casuale dei numeri segreti."""
from aoc import read_input

EXAMPLE = "1\n10\n100\n2024\n"

PRUNE_MODULO = 16777216  # 2^24
STEPS = 2000


def parse(text):
    return list(map(int, text.split()))


def next_secret(secret):
    secret = (secret ^ (secret * 64)) % PRUNE_MODULO
    secret = (secret ^ (secret // 32)) % PRUNE_MODULO
    secret = (secret ^ (secret * 2048)) % PRUNE_MODULO
    return secret


def secrets_sequence(secret, steps=STEPS):
    """Il numero iniziale seguito dai successivi `steps` numeri segreti."""
    sequence = [secret]
    for _ in range(steps):
        secret = next_secret(secret)
        sequence.append(secret)
    return sequence


def part1(initial_secrets):
    return sum(secrets_sequence(s)[-1] for s in initial_secrets)


def part2(initial_secrets):
    """Per ogni acquirente si registra, per ogni finestra di 4 variazioni di prezzo, il prezzo
    alla sua PRIMA occorrenza; si sommano su tutti gli acquirenti e si prende il massimo."""
    bananas_by_changes = {}
    for initial in initial_secrets:
        prices = [s % 10 for s in secrets_sequence(initial)]
        changes = [b - a for a, b in zip(prices, prices[1:])]
        seen = set()
        for i in range(len(changes) - 3):
            window = tuple(changes[i:i + 4])
            if window not in seen:
                seen.add(window)
                bananas_by_changes[window] = bananas_by_changes.get(window, 0) + prices[i + 4]
    return max(bananas_by_changes.values())


if __name__ == "__main__":
    assert secrets_sequence(123, 10)[1:] == [
        15887950, 16495136, 527345, 704524, 1553684, 12683156, 11100544, 12249484, 7753432, 5908254,
    ]
    assert part1(parse(EXAMPLE)) == 37327623
    assert part2([1, 2, 3, 2024]) == 23
    data = parse(read_input(22, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
