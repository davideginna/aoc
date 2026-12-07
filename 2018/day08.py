"""2018 Day 8: Memory Maneuver - albero di licenza codificato come lista di numeri."""
from aoc import read_input

EXAMPLE = "2 3 0 3 10 11 12 1 1 0 1 99 2 1 1 2"


def parse(text):
    """Decodifica l'albero: ogni nodo diventa (lista dei figli, lista dei metadati)."""
    numbers = iter(map(int, text.split()))

    def read_node():
        child_count, metadata_count = next(numbers), next(numbers)
        children = [read_node() for _ in range(child_count)]
        metadata = [next(numbers) for _ in range(metadata_count)]
        return children, metadata

    return read_node()


def part1(node):
    children, metadata = node
    return sum(metadata) + sum(part1(child) for child in children)


def node_value(node):
    """Foglia: somma dei metadati. Altrimenti i metadati sono indici (da 1) dei figli;
    gli indici non validi (0 o oltre il numero di figli) si ignorano."""
    children, metadata = node
    if not children:
        return sum(metadata)
    return sum(node_value(children[i - 1]) for i in metadata if 1 <= i <= len(children))


def part2(node):
    return node_value(node)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 138
    assert part2(parse(EXAMPLE)) == 66
    data = parse(read_input(8, 2018))
    print("part1:", part1(data))
    print("part2:", part2(data))
