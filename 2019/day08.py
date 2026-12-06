"""2019 Day 8: Space Image Format - immagine a strati di 25x6 pixel.

La parte 2 produce un'immagine con delle lettere disegnate. Le lettere vengono
riconosciute confrontando ogni blocco di 4 colonne (più una colonna vuota di
separazione) con il font fisso usato da Advent of Code (LETTER_SHAPES).
Il font contiene solo le lettere viste finora nei puzzle: se ne compare una
sconosciuta, read_letters solleva un errore e l'immagine stampata va letta a mano.
"""
from aoc import read_input

WIDTH, HEIGHT = 25, 6
BLACK, WHITE, TRANSPARENT = "0", "1", "2"

# Font 4x6 di Advent of Code: ogni lettera come 6 righe di 4 caratteri.
LETTER_SHAPES = {
    "A": (".##.", "#..#", "#..#", "####", "#..#", "#..#"),
    "B": ("###.", "#..#", "###.", "#..#", "#..#", "###."),
    "C": (".##.", "#..#", "#...", "#...", "#..#", ".##."),
    "E": ("####", "#...", "###.", "#...", "#...", "####"),
    "F": ("####", "#...", "###.", "#...", "#...", "#..."),
    "G": (".##.", "#..#", "#...", "#.##", "#..#", ".###"),
    "H": ("#..#", "#..#", "####", "#..#", "#..#", "#..#"),
    "J": ("..##", "...#", "...#", "...#", "#..#", ".##."),
    "K": ("#..#", "#.#.", "##..", "#.#.", "#.#.", "#..#"),
    "L": ("#...", "#...", "#...", "#...", "#...", "####"),
    "O": (".##.", "#..#", "#..#", "#..#", "#..#", ".##."),
    "P": ("###.", "#..#", "#..#", "###.", "#...", "#..."),
    "R": ("###.", "#..#", "#..#", "###.", "#.#.", "#..#"),
    "S": (".###", "#...", "#...", ".##.", "...#", "###."),
    "U": ("#..#", "#..#", "#..#", "#..#", "#..#", ".##."),
    "Y": ("#...", "#...", ".#.#", "..#.", "..#.", "..#."),
    "Z": ("####", "...#", "..#.", ".#..", "#...", "####"),
}
LETTER_WIDTH = 5  # 4 colonne di lettera + 1 di spazio


def parse(text):
    return text.strip()


def split_layers(pixels, width, height):
    size = width * height
    return [pixels[i:i + size] for i in range(0, len(pixels), size)]


def part1(pixels):
    layers = split_layers(pixels, WIDTH, HEIGHT)
    fewest_zeros = min(layers, key=lambda layer: layer.count("0"))
    return fewest_zeros.count("1") * fewest_zeros.count("2")


def decode(pixels, width, height):
    """Per ogni posizione vince il primo strato (dall'alto) non trasparente.
    Restituisce le righe dell'immagine con '#' per il bianco e '.' per il nero."""
    layers = split_layers(pixels, width, height)
    image = []
    for position in range(width * height):
        color = next(layer[position] for layer in layers if layer[position] != TRANSPARENT)
        image.append("#" if color == WHITE else ".")
    return ["".join(image[row * width:(row + 1) * width]) for row in range(height)]


def read_letters(rows):
    text = ""
    for start in range(0, len(rows[0]), LETTER_WIDTH):
        shape = tuple(row[start:start + 4] for row in rows)
        matches = [letter for letter, known in LETTER_SHAPES.items() if known == shape]
        if not matches:
            raise ValueError(f"lettera non riconosciuta in colonna {start}")
        text += matches[0]
    return text


def part2(pixels):
    rows = decode(pixels, WIDTH, HEIGHT)
    print("\n".join(rows))
    return read_letters(rows)


if __name__ == "__main__":
    assert decode("0222112222120000", 2, 2) == [".#", "#."]
    data = parse(read_input(8, 2019))
    print("part1:", part1(data))
    print("part2:", part2(data))
