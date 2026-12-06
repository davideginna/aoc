"""2022 Day 16: Proboscidea Volcanium - aprire valvole per massimizzare la pressione rilasciata.

Idea: delle ~60 valvole solo una quindicina ha portata > 0. Si comprime il grafo
alle sole valvole utili (più quella di partenza AA) con le distanze minime tra di esse
(BFS), poi si esplorano con una DFS tutti gli ordini di apertura possibili entro il
tempo limite. Per ogni insieme di valvole aperte (bitmask) si ricorda la pressione
massima ottenibile: la parte 1 è il massimo su tutti gli insiemi.

Parte 2 (io + elefante, 26 minuti): i due aprono insiemi di valvole disgiunti e
agiscono indipendentemente, quindi la risposta è il massimo di best[A] + best[B] su
coppie di insiemi disgiunti. Per evitare il confronto di tutte le coppie si calcola
prima, per ogni insieme S, il meglio ottenibile con un qualunque sottoinsieme di S
(2^15 insiemi con le 15 valvole utili del mio input: pochi).
"""
import re
from collections import deque

from aoc import read_input

EXAMPLE = """Valve AA has flow rate=0; tunnels lead to valves DD, II, BB
Valve BB has flow rate=13; tunnels lead to valves CC, AA
Valve CC has flow rate=2; tunnels lead to valves DD, BB
Valve DD has flow rate=20; tunnels lead to valves CC, AA, EE
Valve EE has flow rate=3; tunnels lead to valves FF, DD
Valve FF has flow rate=0; tunnels lead to valves EE, GG
Valve GG has flow rate=0; tunnels lead to valves FF, HH
Valve HH has flow rate=22; tunnel leads to valve GG
Valve II has flow rate=0; tunnels lead to valves AA, JJ
Valve JJ has flow rate=21; tunnel leads to valve II
"""

START = "AA"


def parse(text):
    """Restituisce (portate, vicini): dict valvola -> portata, dict valvola -> lista vicini."""
    flow_rates, neighbours = {}, {}
    for line in text.strip().splitlines():
        names = re.findall(r"[A-Z]{2}", line)
        flow_rates[names[0]] = int(re.search(r"\d+", line).group())
        neighbours[names[0]] = names[1:]
    return flow_rates, neighbours


def shortest_distances(neighbours, source):
    """Distanza (in minuti) da `source` a ogni valvola, con una BFS."""
    distance = {source: 0}
    queue = deque([source])
    while queue:
        here = queue.popleft()
        for there in neighbours[here]:
            if there not in distance:
                distance[there] = distance[here] + 1
                queue.append(there)
    return distance


def best_pressure_by_valve_set(flow_rates, neighbours, minutes):
    """Per ogni insieme di valvole utili che si riesce ad aprire in `minutes` minuti
    partendo da AA, la pressione totale massima rilasciata aprendo esattamente quelle.
    Gli insiemi sono bitmask: il bit i corrisponde a useful[i]."""
    useful = [valve for valve, rate in flow_rates.items() if rate > 0]
    distance = {valve: shortest_distances(neighbours, valve) for valve in useful + [START]}
    best = {}

    def explore(position, time_left, opened, pressure):
        best[opened] = max(best.get(opened, 0), pressure)
        for i, valve in enumerate(useful):
            # +1 minuto per aprire la valvola dopo averla raggiunta
            remaining = time_left - distance[position][valve] - 1
            if opened & (1 << i) or remaining <= 0:
                continue
            explore(valve, remaining, opened | (1 << i), pressure + remaining * flow_rates[valve])

    explore(START, minutes, 0, 0)
    return best, len(useful)


def part1(data):
    best, _ = best_pressure_by_valve_set(*data, minutes=30)
    return max(best.values())


def best_with_any_subset(best, valve_count):
    """best_subset[S] = massimo di best[T] per T sottoinsieme di S.
    Si calcola per maschere crescenti: il meglio di S è best[S] oppure il meglio
    di S privato di uno dei suoi bit (già calcolato perché più piccolo)."""
    best_subset = [0] * (1 << valve_count)
    for mask in range(1 << valve_count):
        value = best.get(mask, 0)
        for i in range(valve_count):
            if mask & (1 << i):
                value = max(value, best_subset[mask ^ (1 << i)])
        best_subset[mask] = value
    return best_subset


def part2(data):
    best, valve_count = best_pressure_by_valve_set(*data, minutes=26)
    best_subset = best_with_any_subset(best, valve_count)
    all_valves = (1 << valve_count) - 1
    return max(pressure + best_subset[all_valves ^ mine] for mine, pressure in best.items())


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 1651
    assert part2(parse(EXAMPLE)) == 1707
    data = parse(read_input(16, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
