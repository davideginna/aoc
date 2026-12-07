"""2016 Day 3: Squares With Three Sides - conteggio di triangoli validi."""
from aoc import read_input

EXAMPLE_COLUMNS = """101 301 501
102 302 502
103 303 503
201 401 601
202 402 602
203 403 603
"""


def parse(text):
    return [list(map(int, line.split())) for line in text.strip().splitlines()]


def is_triangle(sides):
    """Valido se la somma dei due lati minori supera il maggiore."""
    a, b, c = sorted(sides)
    return a + b > c


def triangles_by_column(rows):
    """Legge i triangoli in verticale: ogni gruppo di tre righe consecutive
    contiene tre triangoli, uno per colonna."""
    triangles = []
    for start in range(0, len(rows), 3):
        group = rows[start:start + 3]
        for column in range(3):
            triangles.append([row[column] for row in group])
    return triangles


def part1(rows):
    return sum(is_triangle(row) for row in rows)


def part2(rows):
    return sum(is_triangle(triangle) for triangle in triangles_by_column(rows))


if __name__ == "__main__":
    assert part1(parse("5 10 25\n3 4 5\n")) == 1
    assert triangles_by_column(parse(EXAMPLE_COLUMNS))[:2] == [[101, 102, 103], [301, 302, 303]]
    assert part2(parse(EXAMPLE_COLUMNS)) == 6
    data = parse(read_input(3, 2016))
    print("part1:", part1(data))
    print("part2:", part2(data))
