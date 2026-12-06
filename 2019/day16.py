"""2019 Day 16: Flawed Frequency Transmission - fasi ripetute di una "FFT" sulle cifre.

Parte 1: la cifra in posizione i (da 1) di una fase è la somma delle cifre pesate con il
pattern 0, 1, 0, -1 in cui ogni valore è ripetuto i volte (saltando il primo elemento).
Quindi è (somma dei blocchi con peso +1) - (somma dei blocchi con peso -1): con le somme
prefisse ogni blocco costa O(1) e una fase costa O(n log n) invece di O(n^2).

Parte 2: il segnale (input ripetuto 10000 volte) è troppo lungo per la parte 1, ma il
messaggio si trova nella seconda metà. Lì il pattern della posizione i vale 0 prima di i e
+1 da i fino alla fine (il primo blocco -1 inizierebbe oltre la fine del segnale), quindi
la nuova cifra i è semplicemente (somma delle cifre da i alla fine) % 10: basta una somma
cumulativa da destra per fase, considerando solo la coda a partire dall'offset.
Ipotesi (vera per gli input del puzzle, non per un input qualsiasi): offset >= metà segnale;
il codice la verifica con un assert.
"""
from itertools import accumulate

from aoc import read_input

PHASES = 100


def parse(text):
    return [int(ch) for ch in text.strip()]


def prefix_sums(digits):
    """prefix[k] = somma di digits[:k]."""
    prefix = [0]
    for digit in digits:
        prefix.append(prefix[-1] + digit)
    return prefix


def fft_phase(digits):
    n = len(digits)
    prefix = prefix_sums(digits)
    output = []
    for position in range(1, n + 1):
        total = 0
        # Il primo blocco +1 inizia all'indice position-1 (0-based); i blocchi
        # di lunghezza position si alternano +1, 0, -1, 0 (periodo 4 * position).
        for start in range(position - 1, n, 4 * position):
            total += prefix[min(start + position, n)] - prefix[start]
            minus_start = start + 2 * position
            if minus_start < n:
                total -= prefix[min(minus_start + position, n)] - prefix[minus_start]
        output.append(abs(total) % 10)
    return output


def first_eight(digits):
    return "".join(map(str, digits[:8]))


def part1(digits):
    for _ in range(PHASES):
        digits = fft_phase(digits)
    return first_eight(digits)


SIGNAL_REPETITIONS = 10_000


def part2(digits):
    offset = int("".join(map(str, digits[:7])))
    length = len(digits) * SIGNAL_REPETITIONS
    assert offset >= length // 2, "la scorciatoia vale solo nella seconda metà del segnale"
    tail = [digits[i % len(digits)] for i in range(offset, length)]
    for _ in range(PHASES):
        # Somme dal fondo: la cifra i diventa la somma di tail[i:] modulo 10.
        suffix_sums = list(accumulate(reversed(tail)))
        tail = [total % 10 for total in reversed(suffix_sums)]
    return first_eight(tail)


if __name__ == "__main__":
    after_four = parse("12345678")
    for _ in range(4):
        after_four = fft_phase(after_four)
    assert first_eight(after_four) == "01029498"
    assert part1(parse("80871224585914546619083218645595")) == "24176176"
    assert part1(parse("19617804207202209144916044189917")) == "73745418"
    assert part2(parse("03036732577212944063491565474664")) == "84462026"
    assert part2(parse("02935109699940807407585447034323")) == "78725270"
    data = parse(read_input(16, 2019))
    print("part1:", part1(data))
    print("part2:", part2(data))
