"""2016 Day 20: Firewall Rules - unione di intervalli di IP bloccati.

Gli intervalli, ordinati per inizio, vengono fusi quando si sovrappongono o sono
adiacenti; i buchi tra un intervallo fuso e il successivo sono gli IP permessi.
"""
from aoc import read_input

EXAMPLE = "5-8\n0-2\n4-7\n"

MAX_IP = 4294967295


def parse(text):
    ranges = []
    for line in text.split():
        low, high = line.split("-")
        ranges.append((int(low), int(high)))
    return ranges


def merge(ranges):
    """Intervalli disgiunti, ordinati e non adiacenti che coprono gli stessi IP."""
    merged = []
    for low, high in sorted(ranges):
        if merged and low <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], high)
        else:
            merged.append([low, high])
    return merged


def allowed_gaps(ranges, max_ip):
    """Intervalli (inclusivi) di IP permessi tra 0 e max_ip."""
    next_free = 0
    for low, high in merge(ranges):
        if low > next_free:
            yield next_free, low - 1
        next_free = max(next_free, high + 1)
    if next_free <= max_ip:
        yield next_free, max_ip


def part1(ranges, max_ip=MAX_IP):
    first_low, _ = next(allowed_gaps(ranges, max_ip))
    return first_low


def part2(ranges, max_ip=MAX_IP):
    return sum(high - low + 1 for low, high in allowed_gaps(ranges, max_ip))


if __name__ == "__main__":
    assert part1(parse(EXAMPLE), max_ip=9) == 3
    assert part2(parse(EXAMPLE), max_ip=9) == 2
    data = parse(read_input(20, 2016))
    print("part1:", part1(data))
    print("part2:", part2(data))
