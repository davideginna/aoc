"""2016 Day 14: One-Time Pad - chiavi trovate cercando triple e quintuple negli hash MD5."""
import hashlib
import re
from functools import lru_cache

from aoc import read_input

TRIPLE = re.compile(r"(.)\1\1")
KEY_LOOKAHEAD = 1000
KEY_STRETCHING = 2016


def parse(text):
    return text.strip()


def make_hasher(salt, stretch):
    """Funzione indice -> hash, con cache: ogni hash viene riguardato per altri 1000 indici.
    Con lo "stretching" si riapplica l'MD5 all'esadecimale altre `stretch` volte."""
    @lru_cache(maxsize=None)
    def hash_at(index):
        digest = hashlib.md5(f"{salt}{index}".encode()).hexdigest()
        for _ in range(stretch):
            digest = hashlib.md5(digest.encode()).hexdigest()
        return digest
    return hash_at


def key_indices(salt, stretch=0):
    """Generatore degli indici che producono una chiave, in ordine crescente."""
    hash_at = make_hasher(salt, stretch)
    index = 0
    while True:
        match = TRIPLE.search(hash_at(index))
        if match:
            quintuple = match.group(1) * 5
            if any(quintuple in hash_at(other)
                   for other in range(index + 1, index + 1 + KEY_LOOKAHEAD)):
                yield index
        index += 1


def nth_key_index(salt, n, stretch=0):
    for count, index in enumerate(key_indices(salt, stretch), start=1):
        if count == n:
            return index


def part1(salt):
    return nth_key_index(salt, 64)


def part2(salt):
    """Con lo stretching servono circa 2017 * 24000 MD5: una decina di secondi."""
    return nth_key_index(salt, 64, stretch=KEY_STRETCHING)


if __name__ == "__main__":
    assert next(key_indices("abc")) == 39
    assert part1("abc") == 22728
    assert make_hasher("abc", KEY_STRETCHING)(0).startswith("a107ff")
    assert next(key_indices("abc", KEY_STRETCHING)) == 10
    assert part2("abc") == 22551
    salt = parse(read_input(14, 2016))
    print("part1:", part1(salt))
    print("part2:", part2(salt))
