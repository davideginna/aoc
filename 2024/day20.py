"""2024 Day 20: Race Condition - scorciatoie attraverso i muri su un percorso unico.

Il tracciato è un unico corridoio da S a E: si calcola la distanza da S di ogni cella del
percorso. Una scorciatoia da a a b (distanza di Manhattan d <= durata massima) fa
risparmiare dist[b] - dist[a] - d.
"""
from aoc import read_input

EXAMPLE = """###############
#...#...#.....#
#.#.#.#.#.###.#
#S#...#.#.#...#
#######.#.#.###
#######.#.#...#
#######.#.###.#
###..E#...#...#
###.#######.###
#...###...#...#
#.#####.#.###.#
#.#...#.#.#...#
#.#.#.#.#.#.###
#...#...#...###
###############
"""


def parse(text):
    grid = text.split()
    track = {(r, c) for r, line in enumerate(grid) for c, ch in enumerate(line) if ch != "#"}
    start = next((r, c) for r, line in enumerate(grid) for c, ch in enumerate(line) if ch == "S")
    return track, start


def path_in_order(track, start):
    """Celle del percorso nell'ordine di percorrenza (l'indice è la distanza da S)."""
    path = [start]
    previous = None
    while True:
        r, c = path[-1]
        following = [
            n for n in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1))
            if n in track and n != previous
        ]
        if not following:
            return path
        previous = path[-1]
        path.append(following[0])


def count_cheats(path, max_cheat_length, min_saving):
    """Conta le scorciatoie (cella di partenza, cella di arrivo) che fanno risparmiare almeno min_saving.

    Per ogni cella del percorso si provano tutte le destinazioni entro distanza di Manhattan
    max_cheat_length (un rombo di ~800 celle per durata 20), invece di tutte le coppie del percorso.
    """
    distance_from_start = {cell: i for i, cell in enumerate(path)}
    offsets = [
        (dr, dc)
        for dr in range(-max_cheat_length, max_cheat_length + 1)
        for dc in range(-max_cheat_length, max_cheat_length + 1)
        if 2 <= abs(dr) + abs(dc) <= max_cheat_length
    ]
    count = 0
    for (r, c), here in distance_from_start.items():
        for dr, dc in offsets:
            there = distance_from_start.get((r + dr, c + dc))
            if there is not None and there - here - (abs(dr) + abs(dc)) >= min_saving:
                count += 1
    return count


def part1(data):
    return count_cheats(path_in_order(*data), 2, 100)


def part2(data):
    return count_cheats(path_in_order(*data), 20, 100)


if __name__ == "__main__":
    example_path = path_in_order(*parse(EXAMPLE))
    assert len(example_path) - 1 == 84
    # dall'elenco del testo: risparmi >= 20 sono 20, 36, 38, 40, 64
    assert count_cheats(example_path, 2, 20) == 5
    assert count_cheats(example_path, 2, 2) == 44
    assert count_cheats(example_path, 20, 50) == 285
    data = parse(read_input(20, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
