"""2016 Day 16: Dragon Checksum - dati generati con la curva del drago e relativo checksum."""
from aoc import read_input


def parse(text):
    return text.strip()


def dragon_data(initial_state, length):
    """Applica a = a + "0" + reverse(not a) finché i dati non bastano, poi tronca."""
    flip = str.maketrans("01", "10")
    data = initial_state
    while len(data) < length:
        data = data + "0" + data[::-1].translate(flip)
    return data[:length]


def checksum(data):
    """Checksum senza simulare le riduzioni a coppie.

    Una riduzione trasforma ogni coppia in 1 se i caratteri sono uguali, in 0 se diversi:
    è uno XNOR, cioè il risultato è 1 quando la coppia contiene un numero pari di 1.
    Ripetendo la riduzione k volte, ogni carattere del checksum riassume un blocco di 2^k
    caratteri originali e vale 1 esattamente quando il blocco contiene un numero pari di 1.
    Le riduzioni continuano finché la lunghezza è pari, quindi 2^k è la massima potenza
    di 2 che divide la lunghezza dei dati (le lunghezze dei dischi sono sempre pari,
    quindi almeno una riduzione avviene sempre).
    """
    block = len(data) & -len(data)  # massima potenza di 2 che divide la lunghezza
    return "".join(
        "1" if data.count("1", start, start + block) % 2 == 0 else "0"
        for start in range(0, len(data), block)
    )


def part1(initial_state):
    return checksum(dragon_data(initial_state, 272))


def part2(initial_state):
    """Circa 35 milioni di caratteri: le stringhe Python bastano (qualche decina di MB)."""
    return checksum(dragon_data(initial_state, 35651584))


if __name__ == "__main__":
    assert dragon_data("111100001010", 25) == "1111000010100101011110000"
    assert checksum("110010110100") == "100"
    assert checksum(dragon_data("10000", 20)) == "01100"
    initial_state = parse(read_input(16, 2016))
    print("part1:", part1(initial_state))
    print("part2:", part2(initial_state))
