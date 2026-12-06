"""Day 11: Reactor - conteggio dei percorsi in un grafo orientato aciclico."""
from functools import cache

from aoc import read_input

EXAMPLE = """aaa: you hhh
you: bbb ccc
bbb: ddd eee
ccc: ddd eee fff
ddd: ggg
eee: out
fff: out
ggg: out
hhh: ccc fff iii
iii: out
"""

EXAMPLE_PART2 = """svr: aaa bbb
aaa: fft
fft: ccc
bbb: tty
tty: ccc
ccc: ddd eee
ddd: hub
hub: fff
eee: dac
dac: fff
fff: ggg hhh
ggg: out
hhh: out
"""


def parse(text):
    graph = {}
    for line in text.strip().splitlines():
        device, outputs = line.split(":")
        graph[device] = outputs.split()
    return graph


def count_paths(graph, start, end):
    """Numero di percorsi da start a end (il grafo è aciclico), con memoizzazione."""
    @cache
    def paths_from(node):
        if node == end:
            return 1
        return sum(paths_from(nxt) for nxt in graph.get(node, []))
    return paths_from(start)


def part1(graph):
    return count_paths(graph, "you", "out")


def part2(graph):
    """Il grafo è aciclico, quindi dac e fft compaiono in un solo ordine possibile:
    si sommano i due ordini (uno dei due vale 0) come prodotto di tratti indipendenti."""
    via_dac_first = (count_paths(graph, "svr", "dac") * count_paths(graph, "dac", "fft")
                     * count_paths(graph, "fft", "out"))
    via_fft_first = (count_paths(graph, "svr", "fft") * count_paths(graph, "fft", "dac")
                     * count_paths(graph, "dac", "out"))
    return via_dac_first + via_fft_first


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 5
    assert part2(parse(EXAMPLE_PART2)) == 2
    print("part1:", part1(parse(read_input(11, 2025))))
    print("part2:", part2(parse(read_input(11, 2025))))
