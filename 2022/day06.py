"""2022 Day 6: Tuning Trouble - primo blocco di caratteri tutti distinti nel segnale."""
from aoc import read_input

# segnale -> (risposta parte 1, risposta parte 2)
EXAMPLES = {
    "mjqjpqmgbljsphdztnvjfqwrcgsmlb": (7, 19),
    "bvwbjplbgvbhsrlpgdmjqwftvncz": (5, 23),
    "nppdvjthqldpwncqszvftbrmjlhg": (6, 23),
    "nznrnfrfntjfmvfwmzdfjlvtqnbhcprsg": (10, 29),
    "zcfzfwzzqfrljwzlrfnpqdbhtmscgvjw": (11, 26),
}


def end_of_first_distinct_window(signal, size):
    """Numero di caratteri letti quando gli ultimi `size` sono tutti diversi."""
    for end in range(size, len(signal) + 1):
        if len(set(signal[end - size:end])) == size:
            return end
    raise ValueError("nessun marcatore trovato")


def part1(signal):
    """Marcatore di inizio pacchetto: 4 caratteri distinti."""
    return end_of_first_distinct_window(signal, 4)


def part2(signal):
    """Marcatore di inizio messaggio: 14 caratteri distinti."""
    return end_of_first_distinct_window(signal, 14)


if __name__ == "__main__":
    for example, (expected1, expected2) in EXAMPLES.items():
        assert part1(example) == expected1
        assert part2(example) == expected2
    data = read_input(6, 2022).strip()
    print("part1:", part1(data))
    print("part2:", part2(data))
