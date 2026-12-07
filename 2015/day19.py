"""2015 Day 19: Medicine for Rudolph - sostituzioni su una molecola.

Parte 2 (numero minimo di passi da "e" alla molecola): una ricerca generica è impraticabile
sulla molecola reale (centinaia di elementi). La soluzione sfrutta la struttura della grammatica
dell'input reale, che il testo NON garantisce (verificata a runtime da `check_grammar`):

- gli elementi Rn, Y e Ar non compaiono mai a sinistra di una regola (sono "terminali");
- ogni regola ha una di queste forme (X = un elemento non terminale qualsiasi):
      X => XX
      X => X Rn X Ar
      X => X Rn X Y X Ar
      X => X Rn X Y X Y X Ar
- "e" produce solo due elementi (e => XX).

Ogni passo quindi aggiunge 1 elemento (X => XX), oppure 1 elemento più la coppia Rn...Ar,
più 2 elementi per ogni Y (", X"). Partendo da un elemento solo:
    passi = elementi - #Rn - #Ar - 2 * #Y - 1
Il risultato non dipende dall'ordine delle sostituzioni, per cui ogni derivazione ha la stessa lunghezza.
Si assume inoltre, come garantisce il testo, che la molecola sia effettivamente ottenibile da "e".

L'esempio del testo (e => H, e => O, H => HO, ...) non rispetta questa grammatica (e produce un solo
elemento), quindi per l'esempio si usa una ricerca in ampiezza, adatta solo a molecole molto corte.
"""
import re

from aoc import read_input

EXAMPLE_RULES = "e => H\ne => O\nH => HO\nH => OH\nO => HH\n"


def parse(text):
    """Restituisce (lista di regole (sorgente, risultato), molecola)."""
    rules_text, molecule = text.strip().split("\n\n")
    rules = [tuple(line.split(" => ")) for line in rules_text.splitlines()]
    return rules, molecule


def elements(molecule):
    """Un elemento è una maiuscola seguita da un'eventuale minuscola (oppure "e")."""
    return re.findall(r"[A-Z][a-z]?|e", molecule)


def single_replacements(rules, molecule):
    """Tutte le molecole distinte ottenibili con una sola sostituzione."""
    results = set()
    for source, replacement in rules:
        for match in re.finditer(source, molecule):
            results.add(molecule[:match.start()] + replacement + molecule[match.end():])
    return results


def fewest_steps_by_search(rules, molecule):
    """Ricerca in ampiezza da "e": esponenziale, usata solo per l'esempio.
    Le sostituzioni non accorciano mai la molecola, quindi si scartano quelle più lunghe del bersaglio."""
    frontier, steps = {"e"}, 0
    while molecule not in frontier:
        frontier = {m for current in frontier for m in single_replacements(rules, current)
                    if len(m) <= len(molecule)}
        steps += 1
    return steps


def element_gain(replacement):
    """Elementi "contati" aggiunti da una regola: ogni elemento tranne Rn, Ar e le coppie "Y X"."""
    tokens = elements(replacement)
    return len(tokens) - 1 - tokens.count("Rn") - tokens.count("Ar") - 2 * tokens.count("Y")


def check_grammar(rules):
    """Verifica l'ipotesi della formula: ogni regola aggiunge esattamente un elemento "contato"."""
    for source, replacement in rules:
        assert element_gain(replacement) == 1, f"regola fuori dalla grammatica: {source} => {replacement}"


def fewest_steps_by_grammar(molecule):
    """Formula valida per la grammatica dell'input reale (vedi docstring del modulo)."""
    tokens = elements(molecule)
    return len(tokens) - tokens.count("Rn") - tokens.count("Ar") - 2 * tokens.count("Y") - 1


def part1(data):
    rules, molecule = data
    return len(single_replacements(rules, molecule))


def part2(data):
    rules, molecule = data
    check_grammar(rules)
    return fewest_steps_by_grammar(molecule)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE_RULES + "\nHOH")) == 4
    assert part1(parse(EXAMPLE_RULES + "\nHOHOHO")) == 7
    assert fewest_steps_by_search(*parse(EXAMPLE_RULES + "\nHOH")) == 3
    assert fewest_steps_by_search(*parse(EXAMPLE_RULES + "\nHOHOHO")) == 6
    data = parse(read_input(19, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
