"""2024 Day 9: Disk Fragmenter - compattazione dei file su disco."""
from aoc import read_input

EXAMPLE = "2333133121414131402\n"


def parse(text):
    return [int(ch) for ch in text.strip()]


def expand_blocks(disk_map):
    """Lista di blocchi: id del file oppure None per lo spazio libero.
    Le cifre in posizione pari sono lunghezze di file, quelle dispari di spazi liberi."""
    blocks = []
    for index, length in enumerate(disk_map):
        file_id = index // 2 if index % 2 == 0 else None
        blocks.extend([file_id] * length)
    return blocks


def checksum(blocks):
    return sum(position * file_id for position, file_id in enumerate(blocks) if file_id is not None)


def part1(disk_map):
    """Due indici: il primo cerca spazi liberi da sinistra, il secondo blocchi di file da destra."""
    blocks = expand_blocks(disk_map)
    left, right = 0, len(blocks) - 1
    while True:
        while left < right and blocks[left] is not None:
            left += 1
        while left < right and blocks[right] is None:
            right -= 1
        if left >= right:
            break
        blocks[left], blocks[right] = blocks[right], None
    return checksum(blocks)


def part2(disk_map):
    """Sposta file interi, dal file con id più alto, nel primo spazio libero a sinistra abbastanza grande.
    Si lavora su intervalli (inizio, lunghezza) invece che su singoli blocchi."""
    files = []        # files[id] = [inizio, lunghezza]
    free_spans = []   # [inizio, lunghezza], in ordine di posizione
    position = 0
    for index, length in enumerate(disk_map):
        if index % 2 == 0:
            files.append([position, length])
        elif length > 0:
            free_spans.append([position, length])
        position += length

    for file in reversed(files):
        file_start, file_length = file
        for span in free_spans:
            if span[0] >= file_start:
                break  # solo spazi a sinistra del file
            if span[1] >= file_length:
                file[0] = span[0]
                # Lo spazio lasciato libero dal file non serve: i file successivi
                # hanno id più basso e stanno tutti più a sinistra.
                span[0] += file_length
                span[1] -= file_length
                break

    return sum(
        file_id * block
        for file_id, (start, length) in enumerate(files)
        for block in range(start, start + length)
    )


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 1928
    assert part2(parse(EXAMPLE)) == 2858
    data = parse(read_input(9, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
