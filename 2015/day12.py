"""2015 Day 12: JSAbacusFramework.io - somma dei numeri in un documento JSON."""
import json

from aoc import read_input


def sum_numbers(node):
    """Somma ricorsiva di tutti i numeri contenuti in liste e oggetti."""
    if isinstance(node, int):
        return node
    if isinstance(node, list):
        return sum(sum_numbers(child) for child in node)
    if isinstance(node, dict):
        return sum(sum_numbers(child) for child in node.values())
    return 0  # stringhe


def sum_numbers_without_red(node):
    """Come sum_numbers, ma ignora ogni oggetto (non lista) che ha "red" tra i valori."""
    if isinstance(node, int):
        return node
    if isinstance(node, list):
        return sum(sum_numbers_without_red(child) for child in node)
    if isinstance(node, dict):
        if "red" in node.values():
            return 0
        return sum(sum_numbers_without_red(child) for child in node.values())
    return 0  # stringhe


def part1(document):
    return sum_numbers(document)


def part2(document):
    return sum_numbers_without_red(document)


if __name__ == "__main__":
    examples = {'[1,2,3]': 6, '{"a":2,"b":4}': 6, '[[[3]]]': 3, '{"a":{"b":4},"c":-1}': 3,
                '{"a":[-1,1]}': 0, '[-1,{"a":1}]': 0, '[]': 0, '{}': 0}
    for text, expected in examples.items():
        assert part1(json.loads(text)) == expected
    examples_red = {'[1,2,3]': 6, '[1,{"c":"red","b":2},3]': 4,
                    '{"d":"red","e":[1,2,3,4],"f":5}': 0, '[1,"red",5]': 6}
    for text, expected in examples_red.items():
        assert part2(json.loads(text)) == expected
    data = json.loads(read_input(12, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
