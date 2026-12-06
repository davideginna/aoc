"""2023 Day 17: Clumsy Crucible - cammino minimo con vincoli sulla lunghezza dei rettilinei.

Dijkstra sugli stati (cella, direzione orizzontale/verticale): da ogni stato si
percorre in un colpo solo un rettilineo di lunghezza tra min_run e max_run e poi
si è obbligati a girare di 90 gradi. Così non serve memorizzare quanti passi si
sono già fatti nella stessa direzione.
"""
import heapq

from aoc import read_input

EXAMPLE = """2413432311323
3215453535623
3255245654254
3446585845452
4546657867536
1438598798454
4457876987766
3637877979653
4654967986887
4564679986453
1224686865563
2546548887735
4322674655533
"""

EXAMPLE_2 = """111111111111
999999999991
999999999991
999999999991
999999999991
"""

HORIZONTAL, VERTICAL = 0, 1


def parse(text):
    return [list(map(int, line)) for line in text.split()]


def min_heat_loss(grid, min_run, max_run):
    height, width = len(grid), len(grid[0])
    target = (height - 1, width - 1)
    best = {}
    queue = [(0, 0, 0, HORIZONTAL), (0, 0, 0, VERTICAL)]
    while queue:
        loss, row, col, axis = heapq.heappop(queue)
        if (row, col) == target:
            return loss
        if best.get((row, col, axis), float("inf")) < loss:
            continue
        # dopo un rettilineo lungo 'axis' bisogna muoversi lungo l'altro asse
        next_axis = 1 - axis
        for sign in (1, -1):
            d_row, d_col = (0, sign) if next_axis == HORIZONTAL else (sign, 0)
            new_loss = loss
            for steps in range(1, max_run + 1):
                r, c = row + d_row * steps, col + d_col * steps
                if not (0 <= r < height and 0 <= c < width):
                    break
                new_loss += grid[r][c]
                if steps < min_run:
                    continue
                state = (r, c, next_axis)
                if new_loss < best.get(state, float("inf")):
                    best[state] = new_loss
                    heapq.heappush(queue, (new_loss, r, c, next_axis))
    raise ValueError("destinazione irraggiungibile")


def part1(grid):
    return min_heat_loss(grid, 1, 3)


def part2(grid):
    return min_heat_loss(grid, 4, 10)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 102
    assert part2(parse(EXAMPLE)) == 94
    assert part2(parse(EXAMPLE_2)) == 71
    data = parse(read_input(17, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
