"""Day 12: Christmas Tree Farm - stabilire quali regioni contengono tutti i regali.

Il problema generale (packing di poliomini) è difficile, ma due limiti decidono
quasi sempre senza cercare:
- se l'area totale dei regali supera quella della regione, è impossibile;
- se la regione contiene un blocco 3x3 separato per ogni regalo (tutte le forme
  stanno in 3x3), entrano di sicuro.
Sull'input reale questi due controlli decidono tutte le regioni; solo per i casi
intermedi (come nell'esempio) si usa una ricerca con backtracking.
"""
from aoc import read_input

EXAMPLE = """0:
###
##.
##.

1:
###
##.
.##

2:
.##
###
##.

3:
##.
###
##.

4:
###
#..
###

5:
###
.#.
###

4x4: 0 0 0 0 2 0
12x5: 1 0 1 0 2 2
12x5: 1 0 1 0 3 2
"""


def parse(text):
    *shape_blocks, region_block = text.strip().split("\n\n")
    shapes = []
    for block in shape_blocks:
        rows = block.splitlines()[1:]  # la prima riga è l'indice "N:"
        shapes.append({(r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "#"})
    regions = []
    for line in region_block.splitlines():
        size, counts = line.split(":")
        width, height = map(int, size.split("x"))
        regions.append((width, height, list(map(int, counts.split()))))
    return shapes, regions


def orientations(shape):
    """Tutte le rotazioni e riflessioni distinte, normalizzate all'origine."""
    results = set()
    cells = shape
    for _ in range(4):
        cells = {(c, -r) for r, c in cells}  # rotazione di 90 gradi
        for variant in (cells, {(r, -c) for r, c in cells}):  # e la sua riflessione
            min_r = min(r for r, _ in variant)
            min_c = min(c for _, c in variant)
            results.add(frozenset((r - min_r, c - min_c) for r, c in variant))
    return list(results)


def can_pack(width, height, pieces):
    """Backtracking: posiziona i regali uno alla volta in tutte le posizioni possibili.
    Adatto solo a regioni piccole come quelle dell'esempio."""
    placements_per_piece = []
    for shape in pieces:
        placements = []
        for variant in orientations(shape):
            max_r = max(r for r, _ in variant)
            max_c = max(c for _, c in variant)
            for top in range(height - max_r):
                for left in range(width - max_c):
                    placements.append(frozenset((top + r, left + c) for r, c in variant))
        placements_per_piece.append(placements)

    occupied = set()

    def place(index, min_choice):
        if index == len(pieces):
            return True
        # Regali identici consecutivi: si impone un ordine sui posizionamenti per
        # non esplorare le stesse soluzioni permutate.
        same_as_previous = index > 0 and pieces[index] is pieces[index - 1]
        start = min_choice if same_as_previous else 0
        for choice in range(start, len(placements_per_piece[index])):
            cells = placements_per_piece[index][choice]
            if occupied.isdisjoint(cells):
                occupied.update(cells)
                if place(index + 1, choice + 1):
                    return True
                occupied.difference_update(cells)
        return False

    return place(0, 0)


def region_fits(shapes, width, height, counts):
    needed_area = sum(count * len(shape) for shape, count in zip(shapes, counts))
    if needed_area > width * height:
        return False
    if (width // 3) * (height // 3) >= sum(counts):
        return True
    pieces = [shape for shape, count in zip(shapes, counts) for _ in range(count)]
    return can_pack(width, height, pieces)


def part1(data):
    shapes, regions = data
    return sum(region_fits(shapes, width, height, counts) for width, height, counts in regions)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 2
    print("part1:", part1(parse(read_input(12, 2025))))
