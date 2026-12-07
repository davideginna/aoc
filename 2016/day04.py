"""2016 Day 4: Security Through Obscurity - checksum dei nomi delle stanze."""
import re
from collections import Counter

from aoc import read_input

EXAMPLE = """aaaaa-bbb-z-y-x-123[abxyz]
a-b-c-d-e-f-g-h-987[abcde]
not-a-real-room-404[oarel]
totally-real-room-200[decoy]
"""

ROOM_PATTERN = re.compile(r"([a-z-]+)-(\d+)\[([a-z]+)\]")


def parse(text):
    """Ogni stanza è (nome cifrato, id di settore, checksum)."""
    return [(name, int(sector), checksum) for name, sector, checksum in ROOM_PATTERN.findall(text)]


def expected_checksum(name):
    """Le 5 lettere più frequenti, a parità di frequenza in ordine alfabetico."""
    counts = Counter(name.replace("-", ""))
    ranked = sorted(counts, key=lambda letter: (-counts[letter], letter))
    return "".join(ranked[:5])


def is_real(room):
    name, _, checksum = room
    return expected_checksum(name) == checksum


def decrypt(name, sector):
    """Cifrario di Cesare: ogni lettera avanza di `sector` posizioni; i trattini diventano spazi."""
    shift = sector % 26
    return "".join(
        " " if ch == "-" else chr((ord(ch) - ord("a") + shift) % 26 + ord("a"))
        for ch in name
    )


def part1(rooms):
    return sum(sector for name, sector, checksum in rooms if is_real((name, sector, checksum)))



def part2(rooms):
    """Settore della stanza (reale) il cui nome decifrato parla di oggetti del Polo Nord
    (nell'input il nome è "northpole object storage")."""
    for name, sector, checksum in rooms:
        if is_real((name, sector, checksum)) and "northpole" in decrypt(name, sector):
            return sector


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 1514
    assert decrypt("qzmt-zixmtkozy-ivhz", 343) == "very encrypted name"
    data = parse(read_input(4, 2016))
    print("part1:", part1(data))
    print("part2:", part2(data))
