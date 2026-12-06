"""Day 9: Movie Theater - rettangolo più grande con due piastrelle rosse come angoli opposti."""
from itertools import combinations

from aoc import read_input

EXAMPLE = "7,1\n11,1\n11,7\n9,7\n9,5\n2,5\n2,3\n7,3\n"


def parse(text):
    return [tuple(map(int, line.split(","))) for line in text.split()]


def area(a, b):
    # Le piastrelle agli angoli sono incluse, quindi +1 su entrambi i lati.
    return (abs(a[0] - b[0]) + 1) * (abs(a[1] - b[1]) + 1)


def part1(tiles):
    return max(area(a, b) for a, b in combinations(tiles, 2))


def compress(values):
    """Mappa ogni coordinata distinta su un indice pari; gli indici dispari
    rappresentano lo spazio (eventualmente vuoto) tra due coordinate consecutive.
    Si aggiunge un margine di un indice su ogni lato per il flood fill esterno."""
    ordered = sorted(set(values))
    return {value: 2 * i + 1 for i, value in enumerate(ordered)}, 2 * len(ordered) + 1


def outside_cells(tiles):
    """Griglia compressa: True per le celle fuori dal poligono rosso/verde."""
    x_index, width = compress(x for x, _ in tiles)
    y_index, height = compress(y for _, y in tiles)

    boundary = [[False] * width for _ in range(height)]
    for (x1, y1), (x2, y2) in zip(tiles, tiles[1:] + tiles[:1]):
        cx1, cx2 = sorted((x_index[x1], x_index[x2]))
        cy1, cy2 = sorted((y_index[y1], y_index[y2]))
        for cy in range(cy1, cy2 + 1):
            for cx in range(cx1, cx2 + 1):
                boundary[cy][cx] = True

    # Flood fill dall'angolo (0, 0), che è sicuramente esterno grazie al margine.
    outside = [[False] * width for _ in range(height)]
    stack = [(0, 0)]
    outside[0][0] = True
    while stack:
        cx, cy = stack.pop()
        for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
            if 0 <= nx < width and 0 <= ny < height and not outside[ny][nx] and not boundary[ny][nx]:
                outside[ny][nx] = True
                stack.append((nx, ny))
    return outside, x_index, y_index


def part2(tiles):
    outside, x_index, y_index = outside_cells(tiles)
    height, width = len(outside), len(outside[0])

    # Somme prefisse 2D delle celle esterne: un rettangolo è valido se ne contiene 0.
    prefix = [[0] * (width + 1) for _ in range(height + 1)]
    for cy in range(height):
        for cx in range(width):
            prefix[cy + 1][cx + 1] = (outside[cy][cx] + prefix[cy][cx + 1]
                                      + prefix[cy + 1][cx] - prefix[cy][cx])

    def outside_count(cx1, cy1, cx2, cy2):
        return (prefix[cy2 + 1][cx2 + 1] - prefix[cy1][cx2 + 1]
                - prefix[cy2 + 1][cx1] + prefix[cy1][cx1])

    best = 0
    for a, b in combinations(tiles, 2):
        candidate = area(a, b)
        if candidate <= best:
            continue
        cx1, cx2 = sorted((x_index[a[0]], x_index[b[0]]))
        cy1, cy2 = sorted((y_index[a[1]], y_index[b[1]]))
        if outside_count(cx1, cy1, cx2, cy2) == 0:
            best = candidate
    return best


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 50
    assert part2(parse(EXAMPLE)) == 24
    print("part1:", part1(parse(read_input(9, 2025))))
    print("part2:", part2(parse(read_input(9, 2025))))
