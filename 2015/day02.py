"""2015 Day 2: I Was Told There Would Be No Math - carta e nastro per i regali."""
from aoc import read_input


def parse(text):
    return [tuple(map(int, line.split("x"))) for line in text.strip().splitlines()]


def wrapping_paper(length, width, height):
    """Superficie del parallelepipedo più l'area della faccia più piccola."""
    sides = [length * width, width * height, height * length]
    return 2 * sum(sides) + min(sides)


def ribbon(length, width, height):
    """Perimetro minimo di una faccia (i due lati più corti) più il volume per il fiocco."""
    shortest, middle, _ = sorted((length, width, height))
    return 2 * (shortest + middle) + length * width * height


def part1(boxes):
    return sum(wrapping_paper(*box) for box in boxes)


def part2(boxes):
    return sum(ribbon(*box) for box in boxes)


if __name__ == "__main__":
    assert part1(parse("2x3x4")) == 58
    assert part1(parse("1x1x10")) == 43
    assert part2(parse("2x3x4")) == 34
    assert part2(parse("1x1x10")) == 14
    data = parse(read_input(2, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
