"""2019 Day 25: Cryostasis - avventura testuale Intcode: trovare la password dell'airlock.

Strategia (completamente automatica):
1. Esplorazione in profondità di tutta la nave con un solo droide, tornando indietro
   con la direzione opposta; in ogni stanza si raccolgono gli oggetti sicuri.
2. Al "Security Checkpoint" la porta che non abbiamo usato per entrare porta al
   pavimento sensibile al peso: non la si attraversa durante l'esplorazione.
3. Si va al checkpoint con tutti gli oggetti e si provano i sottoinsiemi: per ciascuno si
   clona il droide, si posano gli oggetti esclusi e si entra sul pavimento. Se il peso
   è sbagliato il droide viene respinto; altrimenti il testo contiene la password.

Oggetti da NON raccogliere (verificati a mano sull'input; i nomi sono quelli standard
del puzzle, quindi la lista include anche oggetti che in questo input non compaiono):
- giant electromagnet: si attacca al droide, che non può più muoversi;
- infinite loop: il programma Intcode entra davvero in un ciclo infinito (non termina);
- molten lava: il droide si scioglie e il programma termina;
- photons: il droide viene mangiato da un Grue e il programma termina;
- escape pod: il droide viene lanciato nello spazio e il programma termina.

Non ci sono esempi eseguibili nel testo.
"""
import re
from itertools import combinations

from aoc import read_input

from .intcode import Intcode, parse_program

DANGEROUS_ITEMS = {"giant electromagnet", "infinite loop", "molten lava", "photons", "escape pod"}
OPPOSITE = {"north": "south", "south": "north", "east": "west", "west": "east"}
CHECKPOINT = "Security Checkpoint"
PASSWORD_PATTERN = re.compile(r"typing (\d+) on the keypad")


def send(droid, command):
    """Invia un comando al droide e restituisce il testo della risposta."""
    droid.add_ascii_input(command + "\n")
    return "".join(map(chr, droid.run()))


def list_after(heading, text):
    """Elementi "- voce" dell'elenco che segue `heading` (es. "Doors here lead:")."""
    if heading not in text:
        return []
    block = text.split(heading, 1)[1].strip().split("\n\n")[0]
    return [line[2:] for line in block.splitlines() if line.startswith("- ")]


def parse_room(text):
    """Restituisce (nome, porte, oggetti) dell'ultima stanza descritta nel testo
    (quando il droide viene respinto il testo contiene due stanze)."""
    last_room = text[text.rindex("== "):]
    name = re.match(r"== (.+) ==", last_room).group(1)
    return name, list_after("Doors here lead:", last_room), list_after("Items here:", last_room)


def explore(droid, room_text):
    """Esplora tutta la nave raccogliendo gli oggetti sicuri; al termine il droide è di
    nuovo nella stanza iniziale. Restituisce (percorso fino al checkpoint, direzione del
    pavimento sensibile dal checkpoint, oggetti raccolti)."""
    visited = set()
    carried = []
    checkpoint = {}

    def visit(text, path):
        name, doors, items = parse_room(text)
        visited.add(name)
        for item in items:
            if item not in DANGEROUS_ITEMS:
                send(droid, f"take {item}")
                carried.append(item)
        if name == CHECKPOINT:
            came_from = OPPOSITE[path[-1]]
            [floor_direction] = [door for door in doors if door != came_from]
            checkpoint["path"] = path
            checkpoint["floor_direction"] = floor_direction
            return  # oltre il checkpoint c'è solo il pavimento sensibile
        for door in doors:
            if path and door == OPPOSITE[path[-1]]:
                continue  # è la porta da cui siamo arrivati
            next_text = send(droid, door)
            if parse_room(next_text)[0] not in visited:
                visit(next_text, path + [door])
            send(droid, OPPOSITE[door])

    visit(room_text, [])
    return checkpoint["path"], checkpoint["floor_direction"], carried


def try_items(droid_at_checkpoint, carried, kept, floor_direction):
    """Prova a entrare sul pavimento tenendo solo gli oggetti `kept` (su una copia del
    droide). Restituisce la password, oppure None se il peso è sbagliato."""
    droid = droid_at_checkpoint.copy()
    for item in carried:
        if item not in kept:
            send(droid, f"drop {item}")
    match = PASSWORD_PATTERN.search(send(droid, floor_direction))
    return match.group(1) if match else None


def part1(program):
    droid = Intcode(program)
    path, floor_direction, carried = explore(droid, "".join(map(chr, droid.run())))
    for direction in path:
        send(droid, direction)
    for size in range(len(carried) + 1):
        for kept in combinations(carried, size):
            password = try_items(droid, carried, kept, floor_direction)
            if password:
                return int(password)
    raise ValueError("nessuna combinazione di oggetti ha il peso giusto")


if __name__ == "__main__":
    data = parse_program(read_input(25, 2019))
    print("part1:", part1(data))
