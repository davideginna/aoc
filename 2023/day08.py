"""2023 Day 8: Haunted Wasteland - seguire istruzioni sinistra/destra in una rete di nodi.

Parte 2: simulare tutti i fantasmi insieme richiederebbe troppi passi. Si usa invece una
proprietà dell'input reale, NON garantita dal testo: ogni fantasma, raggiunto il primo nodo
che finisce in Z dopo n passi, ci ritorna esattamente ogni n passi. Allora tutti sono
contemporaneamente su una Z al minimo comune multiplo dei vari n. La proprietà viene
verificata a runtime (vedi `check_cycle_assumption`).
"""
from itertools import cycle
from math import lcm

from aoc import read_input

EXAMPLE_1 = """RL

AAA = (BBB, CCC)
BBB = (DDD, EEE)
CCC = (ZZZ, GGG)
DDD = (DDD, DDD)
EEE = (EEE, EEE)
GGG = (GGG, GGG)
ZZZ = (ZZZ, ZZZ)
"""

EXAMPLE_3 = """LR

11A = (11B, XXX)
11B = (XXX, 11Z)
11Z = (11B, XXX)
22A = (22B, XXX)
22B = (22C, 22C)
22C = (22Z, 22Z)
22Z = (22B, 22B)
XXX = (XXX, XXX)
"""

EXAMPLE_2 = """LLR

AAA = (BBB, BBB)
BBB = (AAA, ZZZ)
ZZZ = (ZZZ, ZZZ)
"""


def parse(text):
    """Restituisce (istruzioni, {nodo: (sinistra, destra)})."""
    instructions, network_text = text.strip().split("\n\n")
    network = {}
    for line in network_text.splitlines():
        node, targets = line.split(" = ")
        left, right = targets.strip("()").split(", ")
        network[node] = (left, right)
    return instructions, network


def walk_until(start, is_end, instructions, network, first_instruction=0):
    """Cammina finché `is_end(nodo)` è vero, partendo dall'istruzione di indice
    `first_instruction`; restituisce (passi, nodo finale)."""
    node = start
    rotated = instructions[first_instruction:] + instructions[:first_instruction]
    for steps, move in enumerate(cycle(rotated), start=1):
        node = network[node][0 if move == "L" else 1]
        if is_end(node):
            return steps, node


def steps_until(start, is_end, instructions, network):
    return walk_until(start, is_end, instructions, network)[0]


def ends_with_z(node):
    return node.endswith("Z")


def check_cycle_assumption(start, instructions, network):
    """Verifica (in modo parziale) l'ipotesi della parte 2: proseguendo dal primo nodo Z
    si torna sullo stesso nodo Z dopo lo stesso numero di passi.
    Restituisce la lunghezza del ciclo."""
    first_steps, z_node = walk_until(start, ends_with_z, instructions, network)
    next_instruction = first_steps % len(instructions)
    second_steps, next_z_node = walk_until(z_node, ends_with_z, instructions, network, next_instruction)
    assert first_steps == second_steps and z_node == next_z_node, f"ipotesi non valida per {start}"
    return first_steps


def part1(data):
    instructions, network = data
    return steps_until("AAA", lambda node: node == "ZZZ", instructions, network)


def part2(data):
    instructions, network = data
    starts = [node for node in network if node.endswith("A")]
    cycle_lengths = [check_cycle_assumption(start, instructions, network) for start in starts]
    return lcm(*cycle_lengths)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE_1)) == 2
    assert part1(parse(EXAMPLE_2)) == 6
    assert part2(parse(EXAMPLE_3)) == 6
    data = parse(read_input(8, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
