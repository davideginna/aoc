"""2020 Day 21: Allergen Assessment - associare ogni allergene al suo ingrediente."""
from collections import Counter

from aoc import read_input

EXAMPLE = """mxmxvkd kfcds sqjhc nhms (contains dairy, fish)
trh fvjkl sbzzf mxmxvkd (contains dairy)
sqjhc fvjkl (contains soy)
sqjhc mxmxvkd sbzzf (contains fish)
"""


def parse(text):
    """Lista di (insieme ingredienti, insieme allergeni) per ogni cibo."""
    foods = []
    for line in text.strip().splitlines():
        ingredients, allergens = line.removesuffix(")").split(" (contains ")
        foods.append((set(ingredients.split()), set(allergens.split(", "))))
    return foods


def allergen_candidates(foods):
    """Un allergene sta in un solo ingrediente, presente in ogni cibo che dichiara
    quell'allergene: i candidati sono l'intersezione degli ingredienti di quei cibi."""
    candidates = {}
    for ingredients, allergens in foods:
        for allergen in allergens:
            candidates[allergen] = candidates.get(allergen, ingredients) & ingredients
    return candidates


def part1(foods):
    unsafe = set().union(*allergen_candidates(foods).values())
    occurrences = Counter(i for ingredients, _ in foods for i in ingredients)
    return sum(count for ingredient, count in occurrences.items() if ingredient not in unsafe)



def resolve(candidates):
    """Eliminazione: un allergene con un solo candidato fissa quell'ingrediente,
    che viene tolto dai candidati degli altri. Si assume che basti a risolvere tutto."""
    candidates = {allergen: set(options) for allergen, options in candidates.items()}
    resolved = {}
    while candidates:
        allergen = next(a for a, options in candidates.items() if len(options) == 1)
        ingredient = candidates.pop(allergen).pop()
        resolved[allergen] = ingredient
        for options in candidates.values():
            options.discard(ingredient)
    return resolved


def part2(foods):
    resolved = resolve(allergen_candidates(foods))
    return ",".join(resolved[allergen] for allergen in sorted(resolved))


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 5
    assert part2(parse(EXAMPLE)) == "mxmxvkd,sqjhc,fvjkl"
    data = parse(read_input(21, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
