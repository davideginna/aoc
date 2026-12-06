"""2022 Day 8: Treetop Tree House - alberi visibili da fuori in una griglia di altezze."""
from aoc import read_input

EXAMPLE = "30373\n25512\n65332\n33549\n35390\n"

DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def parse(text):
    return [list(map(int, line)) for line in text.split()]


def lines_of_sight(grid, row, col):
    """Per ogni direzione, le altezze degli alberi dall'albero verso il bordo."""
    height, width = len(grid), len(grid[0])
    for d_row, d_col in DIRECTIONS:
        trees = []
        r, c = row + d_row, col + d_col
        while 0 <= r < height and 0 <= c < width:
            trees.append(grid[r][c])
            r, c = r + d_row, c + d_col
        yield trees


def is_visible(grid, row, col):
    """Visibile se in almeno una direzione tutti gli alberi fino al bordo sono più bassi."""
    tree = grid[row][col]
    return any(all(other < tree for other in trees) for trees in lines_of_sight(grid, row, col))


def part1(grid):
    return sum(
        is_visible(grid, row, col)
        for row in range(len(grid))
        for col in range(len(grid[0]))
    )


def viewing_distance(tree, trees):
    """Alberi visti in una direzione: ci si ferma al bordo o al primo albero alto almeno quanto `tree`."""
    distance = 0
    for other in trees:
        distance += 1
        if other >= tree:
            break
    return distance


def scenic_score(grid, row, col):
    tree = grid[row][col]
    score = 1
    for trees in lines_of_sight(grid, row, col):
        score *= viewing_distance(tree, trees)
    return score


def part2(grid):
    return max(
        scenic_score(grid, row, col)
        for row in range(len(grid))
        for col in range(len(grid[0]))
    )


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 21
    assert part2(parse(EXAMPLE)) == 8
    data = parse(read_input(8, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
