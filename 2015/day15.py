"""2015 Day 15: Science for Hungry People - miglior ricetta con 100 cucchiaini.

Si provano tutte le suddivisioni di 100 cucchiaini tra gli ingredienti
(con 4 ingredienti sono circa 177 mila combinazioni).
"""
import re

from aoc import read_input

EXAMPLE = """Butterscotch: capacity -1, durability -2, flavor 6, texture 3, calories 8
Cinnamon: capacity 2, durability 3, flavor -2, texture -1, calories 3
"""
TOTAL_TEASPOONS = 100
TARGET_CALORIES = 500


def parse(text):
    """Per ogni ingrediente: [capacity, durability, flavor, texture, calories]."""
    return [list(map(int, re.findall(r"-?\d+", line))) for line in text.strip().splitlines()]


def splits(total, parts):
    """Tutti i modi di scrivere `total` come somma ordinata di `parts` interi >= 0."""
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in splits(total - first, parts - 1):
            yield (first,) + rest


def recipe_properties(ingredients, amounts):
    """Somma pesata di ogni proprietà (calorie incluse, come ultimo elemento)."""
    return [sum(amount * ingredient[i] for amount, ingredient in zip(amounts, ingredients))
            for i in range(len(ingredients[0]))]


def score(properties):
    """Prodotto delle proprietà (calorie escluse); quelle negative valgono 0."""
    result = 1
    for value in properties[:-1]:
        result *= max(value, 0)
    return result


def part1(ingredients):
    return max(score(recipe_properties(ingredients, amounts))
               for amounts in splits(TOTAL_TEASPOONS, len(ingredients)))


def part2(ingredients):
    """Come la parte 1, ma solo ricette con esattamente 500 calorie."""
    best = 0
    for amounts in splits(TOTAL_TEASPOONS, len(ingredients)):
        properties = recipe_properties(ingredients, amounts)
        if properties[-1] == TARGET_CALORIES:
            best = max(best, score(properties))
    return best


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 62842880
    assert part2(parse(EXAMPLE)) == 57600000
    data = parse(read_input(15, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
