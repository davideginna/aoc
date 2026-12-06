"""2019 Day 22: Slam Shuffle - mescolare un mazzo enorme con aritmetica modulare.

Ogni tecnica, vista come funzione "posizione prima -> posizione dopo" di una carta in un
mazzo di n carte, è lineare modulo n:
- deal into new stack:        x -> -x - 1
- cut k:                      x -> x - k
- deal with increment k:      x -> k * x
Una funzione lineare si rappresenta con la coppia (a, b) che sta per x -> a*x + b (mod n), e
la composizione di funzioni lineari è ancora lineare, quindi l'intero mescolamento si riduce
a una sola coppia (a, b).

Parte 2 (mazzo di n = 119315717514047 carte, mescolato m = 101741582076661 volte):
1. Ripetere m volte f(x) = a*x + b significa calcolare f^m, ancora lineare. Lo si fa con
   l'esponenziazione rapida (quadrati ripetuti): si compone f con se stessa per ottenere
   f^2, f^4, f^8, ... e si combinano le potenze corrispondenti ai bit 1 di m, cioè
   O(log m) composizioni invece di m.
2. f^m(x) = A*x + B dà la posizione finale della carta x, ma la domanda è il contrario:
   quale carta finisce in posizione 2020. Si inverte: x = (2020 - B) * A^-1 (mod n).
   L'inverso modulare A^-1 esiste perché n è primo e A non è multiplo di n (A è prodotto
   di incrementi primi con n e di -1); in Python è pow(A, -1, n).
I calcoli usano gli interi a precisione arbitraria di Python, quindi niente overflow.
"""
from aoc import read_input

EXAMPLES = [
    ("deal with increment 7\ndeal into new stack\ndeal into new stack\n",
     [0, 3, 6, 9, 2, 5, 8, 1, 4, 7]),
    ("cut 6\ndeal with increment 7\ndeal into new stack\n",
     [3, 0, 7, 4, 1, 8, 5, 2, 9, 6]),
    ("deal with increment 7\ndeal with increment 9\ncut -2\n",
     [6, 3, 0, 7, 4, 1, 8, 5, 2, 9]),
    ("deal into new stack\ncut -2\ndeal with increment 7\ncut 8\ncut -4\n"
     "deal with increment 7\ncut 3\ndeal with increment 9\ndeal with increment 3\ncut -1\n",
     [9, 2, 5, 8, 1, 4, 7, 0, 3, 6]),
]


def parse(text):
    return text.strip().splitlines()


def technique_as_linear(line):
    """Coppia (a, b) della funzione x -> a*x + b che sposta una carta dalla posizione x."""
    if line == "deal into new stack":
        return -1, -1
    if line.startswith("cut "):
        return 1, -int(line.split()[-1])
    if line.startswith("deal with increment "):
        return int(line.split()[-1]), 0
    raise ValueError(f"tecnica sconosciuta: {line}")


def compose(first, second, deck_size):
    """Funzione lineare che applica prima `first` e poi `second`:
    second(first(x)) = a2*(a1*x + b1) + b2 = (a2*a1)*x + (a2*b1 + b2)."""
    a1, b1 = first
    a2, b2 = second
    return (a2 * a1) % deck_size, (a2 * b1 + b2) % deck_size


def shuffle_as_linear(techniques, deck_size):
    """L'intero mescolamento come un'unica funzione lineare (a, b)."""
    shuffle = (1, 0)  # identità
    for line in techniques:
        shuffle = compose(shuffle, technique_as_linear(line), deck_size)
    return shuffle


def apply_linear(function, x, deck_size):
    a, b = function
    return (a * x + b) % deck_size


def deck_after_shuffle(techniques, deck_size):
    """Ordine completo del mazzo (usato solo per verificare gli esempi)."""
    shuffle = shuffle_as_linear(techniques, deck_size)
    deck = [None] * deck_size
    for card in range(deck_size):
        deck[apply_linear(shuffle, card, deck_size)] = card
    return deck


def part1(techniques):
    deck_size = 10007
    return apply_linear(shuffle_as_linear(techniques, deck_size), 2019, deck_size)


def repeat_linear(function, times, deck_size):
    """f composta con se stessa `times` volte, con l'esponenziazione rapida."""
    result = (1, 0)  # identità
    power = function  # f^(2^k) al passo k
    while times > 0:
        if times & 1:
            result = compose(result, power, deck_size)
        power = compose(power, power, deck_size)
        times >>= 1
    return result


def card_at_position(techniques, deck_size, repetitions, position):
    """Carta che finisce in `position` dopo aver ripetuto il mescolamento.
    Richiede deck_size primo (per l'inverso modulare)."""
    a, b = repeat_linear(shuffle_as_linear(techniques, deck_size), repetitions, deck_size)
    return (position - b) * pow(a, -1, deck_size) % deck_size


def card_at_position_slow(techniques, deck_size, repetitions, position):
    """Versione diretta (mescolamento applicato una volta alla volta), per verifica."""
    shuffle = shuffle_as_linear(techniques, deck_size)
    for card in range(deck_size):
        x = card
        for _ in range(repetitions):
            x = apply_linear(shuffle, x, deck_size)
        if x == position:
            return card


def part2(techniques):
    return card_at_position(techniques, 119315717514047, 101741582076661, 2020)


if __name__ == "__main__":
    for example_text, expected_deck in EXAMPLES:
        assert deck_after_shuffle(parse(example_text), 10) == expected_deck
    data = parse(read_input(22, 2019))
    # Il testo non dà esempi per la parte 2: si confronta il metodo veloce con quello
    # diretto su un mazzo piccolo (10007 è primo).
    assert card_at_position(data, 10007, 7, 2020) == card_at_position_slow(data, 10007, 7, 2020)
    print("part1:", part1(data))
    print("part2:", part2(data))
