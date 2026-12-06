"""2018 Day 12: Subterranean Sustainability - automa cellulare unidimensionale di vasi con piante."""
from aoc import read_input

EXAMPLE = """initial state: #..#.#..##......###...###

...## => #
..#.. => #
.#... => #
.#.#. => #
.#.## => #
.##.. => #
.#### => #
#.#.# => #
#.### => #
##.#. => #
##.## => #
###.. => #
###.# => #
####. => #
"""


def parse(text):
    """Restituisce (indici dei vasi con pianta, insieme dei pattern che producono una pianta)."""
    header, rules_block = text.strip().split("\n\n")
    initial = header.split(": ")[1]
    plants = {i for i, ch in enumerate(initial) if ch == "#"}
    growing_patterns = set()
    for line in rules_block.splitlines():
        pattern, result = line.split(" => ")
        if result == "#":
            growing_patterns.add(pattern)
    # Se "....." producesse una pianta, i vasi vuoti all'infinito si riempirebbero.
    assert "....." not in growing_patterns
    return plants, growing_patterns


def next_generation(plants, growing_patterns):
    """Basta esaminare i vasi entro 2 posizioni da una pianta: gli altri vedono '.....'."""
    candidates = range(min(plants) - 2, max(plants) + 3)
    new_plants = set()
    for pot in candidates:
        pattern = "".join("#" if pot + offset in plants else "." for offset in range(-2, 3))
        if pattern in growing_patterns:
            new_plants.add(pot)
    return new_plants


def simulate(data, generations):
    """Simulazione diretta, generazione per generazione."""
    plants, growing_patterns = data
    for _ in range(generations):
        plants = next_generation(plants, growing_patterns)
    return plants


def plant_sum_after(data, generations):
    """Somma degli indici dei vasi con pianta dopo un numero di generazioni anche enorme.

    Idea: si memorizza la "forma" di ogni generazione (indici relativi alla pianta più a
    sinistra). Quando una forma si ripete, da lì in poi la configurazione si ripete con lo
    stesso periodo, solo traslata di uno spostamento fisso a ogni periodo: si saltano i
    periodi interi e si simulano solo le generazioni restanti.
    (Nell'input reale la forma diventa stabile e scorre di una posizione per generazione.)
    """
    plants, growing_patterns = data
    seen_shapes = {}  # forma -> (generazione, posizione della pianta più a sinistra)
    generation = 0
    while generation < generations:
        offset = min(plants)
        shape = frozenset(pot - offset for pot in plants)
        if shape in seen_shapes:
            first_generation, first_offset = seen_shapes[shape]
            period = generation - first_generation
            shift_per_period = offset - first_offset
            full_periods = (generations - generation) // period
            plants = {pot + full_periods * shift_per_period for pot in plants}
            generation += full_periods * period
            break
        seen_shapes[shape] = (generation, offset)
        plants = next_generation(plants, growing_patterns)
        generation += 1
    # Generazioni residue (meno di un periodo), o nessuna se il ciclo non è stato trovato.
    plants = simulate((plants, growing_patterns), generations - generation)
    return sum(plants)


def part1(data):
    return plant_sum_after(data, 20)


def part2(data):
    return plant_sum_after(data, 50_000_000_000)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 325
    # Il salto dei cicli deve coincidere con la simulazione diretta.
    assert plant_sum_after(parse(EXAMPLE), 500) == sum(simulate(parse(EXAMPLE), 500))
    data = parse(read_input(12, 2018))
    assert plant_sum_after(data, 500) == sum(simulate(data, 500))
    print("part1:", part1(data))
    print("part2:", part2(data))
