"""2023 Day 5: If You Give A Seed A Fertilizer - catena di mappe a intervalli.

Nella parte 2 i semi sono miliardi: invece di trasformarli uno a uno si trasformano
interi intervalli, spezzandoli dove attraversano i bordi delle regole di ogni mappa.
"""
from aoc import read_input

EXAMPLE = """seeds: 79 14 55 13

seed-to-soil map:
50 98 2
52 50 48

soil-to-fertilizer map:
0 15 37
37 52 2
39 0 15

fertilizer-to-water map:
49 53 8
0 11 42
42 0 7
57 7 4

water-to-light map:
88 18 7
18 25 70

light-to-temperature map:
45 77 23
81 45 19
68 64 13

temperature-to-humidity map:
0 69 1
1 0 69

humidity-to-location map:
60 56 37
56 93 4
"""


def parse(text):
    """Restituisce (semi, mappe). Ogni mappa è una lista di (inizio destinazione, inizio sorgente, lunghezza);
    le mappe sono nell'ordine del file, che è già l'ordine della catena seme -> posizione."""
    blocks = text.strip().split("\n\n")
    seeds = list(map(int, blocks[0].split(":")[1].split()))
    maps = []
    for block in blocks[1:]:
        lines = block.splitlines()[1:]
        maps.append([tuple(map(int, line.split())) for line in lines])
    return seeds, maps


def apply_map(value, ranges):
    for dest_start, source_start, length in ranges:
        if source_start <= value < source_start + length:
            return dest_start + (value - source_start)
    return value  # valori non mappati restano uguali


def location_of(seed, maps):
    value = seed
    for ranges in maps:
        value = apply_map(value, ranges)
    return value


def apply_map_to_intervals(intervals, ranges):
    """Trasforma una lista di intervalli semiaperti [inizio, fine) con una mappa.
    Ogni intervallo viene diviso in pezzi: quelli coperti da una regola vengono traslati,
    quelli non coperti da nessuna regola restano invariati."""
    result = []
    pending = list(intervals)
    while pending:
        start, end = pending.pop()
        for dest_start, source_start, length in ranges:
            overlap_start = max(start, source_start)
            overlap_end = min(end, source_start + length)
            if overlap_start < overlap_end:
                shift = dest_start - source_start
                result.append((overlap_start + shift, overlap_end + shift))
                # le parti fuori dalla regola vanno controllate con le altre regole
                if start < overlap_start:
                    pending.append((start, overlap_start))
                if overlap_end < end:
                    pending.append((overlap_end, end))
                break
        else:
            result.append((start, end))
    return result


def part1(data):
    seeds, maps = data
    return min(location_of(seed, maps) for seed in seeds)


def part2(data):
    seeds, maps = data
    intervals = [(start, start + length) for start, length in zip(seeds[0::2], seeds[1::2])]
    for ranges in maps:
        intervals = apply_map_to_intervals(intervals, ranges)
    return min(start for start, _ in intervals)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 35
    assert part2(parse(EXAMPLE)) == 46
    data = parse(read_input(5, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
