"""2024 Day 12: Garden Groups - costo delle recinzioni delle regioni di un orto."""
from aoc import read_input

EXAMPLE_SMALL = """AAAA
BBCD
BBCC
EEEC
"""

EXAMPLE_NESTED = """OOOOO
OXOXO
OOOOO
OXOXO
OOOOO
"""

EXAMPLE_LARGE = """RRRRIICCFF
RRRRIICCCF
VVRRRCCFFF
VVRCCCJFFF
VVVVCJJCFE
VVIVCCJJEE
VVIIICJJEE
MIIIIIJJEE
MIIISIJEEE
MMMISSJEEE
"""

EXAMPLE_E_SHAPE = """EEEEE
EXXXX
EEEEE
EXXXX
EEEEE
"""

EXAMPLE_DIAGONAL = """AAAAAA
AAABBA
AAABBA
ABBAAA
ABBAAA
AAAAAA
"""

DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def parse(text):
    """Mappa {(riga, colonna): tipo di pianta}."""
    return {
        (r, c): ch
        for r, line in enumerate(text.split())
        for c, ch in enumerate(line)
    }


def find_regions(garden):
    """Divide l'orto in regioni (componenti connesse della stessa pianta) con una visita in profondità."""
    seen = set()
    regions = []
    for start in garden:
        if start in seen:
            continue
        seen.add(start)
        region, stack = {start}, [start]
        while stack:
            r, c = stack.pop()
            for dr, dc in DIRECTIONS:
                neighbour = (r + dr, c + dc)
                if neighbour not in seen and garden.get(neighbour) == garden[start]:
                    seen.add(neighbour)
                    region.add(neighbour)
                    stack.append(neighbour)
        regions.append(region)
    return regions


def perimeter(region):
    """Ogni lato di una cella che non confina con la stessa regione è un pezzo di recinzione."""
    return sum(
        (r + dr, c + dc) not in region
        for r, c in region
        for dr, dc in DIRECTIONS
    )


def count_sides(region):
    """Conta i lati contando solo il primo pezzo di recinzione di ogni tratto rettilineo.
    Un pezzo (cella, direzione) è l'inizio di un lato se la cella adiacente lungo il lato
    (spostata perpendicolarmente alla direzione) non ha lo stesso pezzo di recinzione."""
    sides = 0
    for r, c in region:
        for dr, dc in DIRECTIONS:
            if (r + dr, c + dc) in region:
                continue  # nessuna recinzione su questo lato della cella
            previous = (r - dc, c - dr)  # vicino perpendicolare, sempre dallo stesso verso
            previous_has_same_fence = (
                previous in region and (previous[0] + dr, previous[1] + dc) not in region
            )
            if not previous_has_same_fence:
                sides += 1
    return sides


def part1(garden):
    return sum(len(region) * perimeter(region) for region in find_regions(garden))


def part2(garden):
    return sum(len(region) * count_sides(region) for region in find_regions(garden))


if __name__ == "__main__":
    assert part1(parse(EXAMPLE_SMALL)) == 140
    assert part1(parse(EXAMPLE_NESTED)) == 772
    assert part1(parse(EXAMPLE_LARGE)) == 1930
    assert part2(parse(EXAMPLE_SMALL)) == 80
    assert part2(parse(EXAMPLE_NESTED)) == 436
    assert part2(parse(EXAMPLE_E_SHAPE)) == 236
    assert part2(parse(EXAMPLE_DIAGONAL)) == 368
    assert part2(parse(EXAMPLE_LARGE)) == 1206
    data = parse(read_input(12, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
