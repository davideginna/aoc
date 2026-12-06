"""2022 Day 7: No Space Left On Device - dimensioni delle cartelle da un log di shell."""
from aoc import read_input

DISK_SIZE = 70_000_000
REQUIRED_FREE_SPACE = 30_000_000

EXAMPLE = """$ cd /
$ ls
dir a
14848514 b.txt
8504156 c.dat
dir d
$ cd a
$ ls
dir e
29116 f
2557 g
62596 h.lst
$ cd e
$ ls
584 i
$ cd ..
$ cd ..
$ cd d
$ ls
4060174 j
8033020 d.log
5626152 d.ext
7214296 k
"""


def parse(text):
    """Dimensione totale di ogni cartella, indicizzata dal percorso (tupla di nomi).

    Si tiene il percorso corrente come lista; la dimensione di ogni file viene
    sommata alla cartella corrente e a tutte le sue antenate. Le righe "dir x"
    non servono: una cartella vuota non contribuisce a nessuna somma.
    Ipotesi (vera per l'input): ogni cartella viene elencata con ls una sola volta.
    """
    sizes = {}
    path = []
    for line in text.strip().splitlines():
        parts = line.split()
        if parts[:2] == ["$", "cd"]:
            target = parts[2]
            if target == "/":
                path = []
            elif target == "..":
                path.pop()
            else:
                path.append(target)
        elif parts[0].isdigit():
            file_size = int(parts[0])
            for depth in range(len(path) + 1):
                directory = tuple(path[:depth])
                sizes[directory] = sizes.get(directory, 0) + file_size
    return sizes


def part1(sizes):
    return sum(size for size in sizes.values() if size <= 100_000)


def part2(sizes):
    """Dimensione della cartella più piccola che, cancellata, libera abbastanza spazio."""
    used = sizes[()]  # la radice "/" contiene tutto
    to_free = REQUIRED_FREE_SPACE - (DISK_SIZE - used)
    return min(size for size in sizes.values() if size >= to_free)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 95437
    assert part2(parse(EXAMPLE)) == 24933642
    data = parse(read_input(7, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
