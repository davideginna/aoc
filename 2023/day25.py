"""2023 Day 25: Snowverload - tagliare 3 fili per dividere il grafo in due gruppi.

È un problema di taglio minimo: per il teorema max-flow/min-cut, fissato un
nodo sorgente s, un nodo t sta dall'altra parte del taglio esattamente quando
il flusso massimo (capacità 1 per ogni filo) tra s e t vale 3. Si cercano
quindi cammini aumentanti con BFS (Edmonds-Karp); dopo il terzo cammino, se
non ne esiste un quarto, i nodi ancora raggiungibili da s nel grafo residuo
formano il gruppo di s. Basta provare pochi t: circa metà dei nodi sta
dall'altra parte. Ogni prova si ferma al più al quarto cammino, quindi è veloce.
"""
from collections import defaultdict, deque

from aoc import read_input

EXAMPLE = """jqt: rhn xhk nvd
rsh: frs pzl lsr
xhk: hfx
cmg: qnr nvd lhk bvb
rhn: xhk bvb hfx
bvb: xhk hfx
pzl: lsr hfx nvd
qnr: nvd
ntq: jqt hfx bvb xhk
nvd: lhk
lsr: lhk
rzs: qnr cmg lsr rsh
frs: qnr lhk lsr
"""

CUT_SIZE = 3


def parse(text):
    """Grafo non orientato: nodo -> insieme dei vicini."""
    graph = defaultdict(set)
    for line in text.strip().splitlines():
        name, others = line.split(": ")
        for other in others.split():
            graph[name].add(other)
            graph[other].add(name)
    return graph


def augmenting_path(graph, flow, source, sink):
    """BFS nel grafo residuo. Restituisce (cammino fino a sink o None, nodi raggiunti).
    flow[(a, b)] è il flusso netto da a verso b; ogni filo ha capacità 1 per verso."""
    parent = {source: None}
    queue = deque([source])
    while queue:
        node = queue.popleft()
        if node == sink:
            path = []
            while parent[node] is not None:
                path.append((parent[node], node))
                node = parent[node]
            return path, set(parent)
        for other in graph[node]:
            if other not in parent and flow[(node, other)] < 1:
                parent[other] = node
                queue.append(other)
    return None, set(parent)


def source_side_if_min_cut(graph, source, sink):
    """Se il flusso massimo tra source e sink è CUT_SIZE restituisce i nodi dal lato
    di source; altrimenti (flusso maggiore: stessa parte) None."""
    flow = defaultdict(int)
    for _ in range(CUT_SIZE + 1):
        path, reached = augmenting_path(graph, flow, source, sink)
        if path is None:
            return reached
        for a, b in path:
            flow[(a, b)] += 1
            flow[(b, a)] -= 1
    return None


def part1(graph):
    source, *others = sorted(graph)
    for sink in others:
        group = source_side_if_min_cut(graph, source, sink)
        if group is not None:
            return len(group) * (len(graph) - len(group))
    raise ValueError("nessun taglio di dimensione 3 trovato")


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 54
    data = parse(read_input(25, 2023))
    print("part1:", part1(data))
