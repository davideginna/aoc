"""2023 Day 15: Lens Library - funzione di hash HASH e tabella hash di lenti (HASHMAP)."""
from aoc import read_input

DAY = 15
EXAMPLE = "rn=1,cm-,qp=3,cm=2,qp-,pc=4,ot=9,ab=5,pc-,pc=6,ot=7\n"


def parse(text):
    return text.strip().replace("\n", "").split(",")


def hash_string(text):
    value = 0
    for ch in text:
        value = (value + ord(ch)) * 17 % 256
    return value


def part1(steps):
    return sum(hash_string(s) for s in steps)


def arrange_lenses(steps):
    """Esegue i passi HASHMAP. Ogni scatola è un dict etichetta -> focale: i dict di Python
    mantengono l'ordine di inserimento, e sostituire un valore esistente non ne cambia la posizione,
    esattamente come richiesto per le lenti."""
    boxes = [{} for _ in range(256)]
    for step in steps:
        if step.endswith("-"):
            label = step[:-1]
            boxes[hash_string(label)].pop(label, None)
        else:
            label, focal_length = step.split("=")
            boxes[hash_string(label)][label] = int(focal_length)
    return boxes


def part2(steps):
    boxes = arrange_lenses(steps)
    return sum(
        box_number * slot * focal_length
        for box_number, box in enumerate(boxes, start=1)
        for slot, focal_length in enumerate(box.values(), start=1)
    )


if __name__ == "__main__":
    assert hash_string("HASH") == 52
    assert part1(parse(EXAMPLE)) == 1320
    assert part2(parse(EXAMPLE)) == 145
    data = parse(read_input(DAY, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
