"""2016 Day 19: An Elephant Named Joseph - varianti del problema di Giuseppe Flavio."""
from collections import deque

from aoc import read_input


def parse(text):
    return int(text)


def part1(elf_count):
    """Simulazione con una coda circolare: l'elfo in testa ruba al successivo
    (che viene eliminato) e poi va in fondo alla coda."""
    circle = deque(range(1, elf_count + 1))
    while len(circle) > 1:
        circle.rotate(-1)   # l'elfo di turno va in fondo
        circle.popleft()    # il vicino a sinistra viene eliminato
    return circle[0]


def part2(elf_count):
    """Si ruba all'elfo di fronte. Il cerchio è diviso in due code: la prima metà
    (che inizia con l'elfo di turno) e la seconda metà. L'elfo di fronte è sempre
    l'ultimo della prima metà o il primo della seconda, a seconda di quale metà è più
    lunga. Dopo il furto l'elfo di turno passa in fondo al cerchio e le due metà vengono
    ribilanciate spostando un elfo dall'una all'altra: ogni turno costa O(1)."""
    first_half = deque(range(1, elf_count // 2 + 1))
    second_half = deque(range(elf_count // 2 + 1, elf_count + 1))
    while first_half and second_half:
        if len(first_half) > len(second_half):
            first_half.pop()
        else:
            second_half.popleft()
        # il turno passa all'elfo successivo: rotazione di una posizione del cerchio
        second_half.append(first_half.popleft())
        first_half.append(second_half.popleft())
    return (first_half or second_half)[0]


if __name__ == "__main__":
    assert part1(5) == 3
    assert part2(5) == 2
    data = parse(read_input(19, 2016))
    print("part1:", part1(data))
    print("part2:", part2(data))
