"""2023 Day 20: Pulse Propagation - rete di flip-flop e congiunzioni.

Parte 1: simulazione diretta di 1000 pressioni del pulsante.

Parte 2 (dipende dalla struttura dell'input reale, non garantita dal testo):
'rx' ha un solo ingresso, una congiunzione (nel mio input 'zr'), che a sua
volta ha alcune congiunzioni come ingressi (qui gc, sz, cm, xf). 'rx' riceve un
impulso basso solo quando quella congiunzione ricorda "alto" da tutti i suoi
ingressi nella stessa pressione. Analizzando l'input, ogni ingresso è l'uscita
di un contatore binario indipendente (una catena di flip-flop partita dal
broadcaster) che invia un impulso alto esattamente una volta ogni N pressioni,
con N primo e periodo che parte dalla pressione 0 (prima attivazione alla pressione N,
poi 2N, ...). La risposta è quindi il minimo comune multiplo dei periodi.
Il codice controlla che ogni ingresso si attivi per la seconda volta al doppio
della prima pressione, per non dare per buona l'ipotesi alla cieca.
"""
import math
from collections import deque

from aoc import read_input

EXAMPLE_1 = """broadcaster -> a, b, c
%a -> b
%b -> c
%c -> inv
&inv -> a
"""

EXAMPLE_2 = """broadcaster -> a
%a -> inv, con
&inv -> b
%b -> con
&con -> output
"""

LOW, HIGH = False, True


class Network:
    """Stato completo della rete: tipi dei moduli, collegamenti e memoria."""

    def __init__(self, text):
        self.kinds = {}  # nome -> "%", "&" oppure "" (broadcaster)
        self.outputs = {}  # nome -> lista di destinazioni
        for line in text.strip().splitlines():
            source, targets = line.split(" -> ")
            kind = source[0] if source[0] in "%&" else ""
            name = source.lstrip("%&")
            self.kinds[name] = kind
            self.outputs[name] = targets.split(", ")
        self.flip_flop_on = {name: False for name, kind in self.kinds.items() if kind == "%"}
        # ogni congiunzione ricorda l'ultimo impulso ricevuto da ciascun ingresso
        self.memory = {name: {} for name, kind in self.kinds.items() if kind == "&"}
        for source, targets in self.outputs.items():
            for target in targets:
                if target in self.memory:
                    self.memory[target][source] = LOW

    def inputs_of(self, name):
        return [source for source, targets in self.outputs.items() if name in targets]

    def press_button(self):
        """Simula una pressione; restituisce tutti gli impulsi (sorgente, livello, destinazione)."""
        sent = []
        queue = deque([("button", LOW, "broadcaster")])
        while queue:
            source, level, name = queue.popleft()
            sent.append((source, level, name))
            kind = self.kinds.get(name)
            if kind is None:  # modulo di sola uscita (es. 'output', 'rx')
                continue
            if kind == "":
                output_level = level
            elif kind == "%":
                if level == HIGH:
                    continue
                self.flip_flop_on[name] = not self.flip_flop_on[name]
                output_level = self.flip_flop_on[name]
            else:
                self.memory[name][source] = level
                output_level = not all(self.memory[name].values())
            for target in self.outputs[name]:
                queue.append((name, output_level, target))
        return sent


def part1(text):
    network = Network(text)
    low_count = high_count = 0
    for _ in range(1000):
        for _, level, _ in network.press_button():
            if level == HIGH:
                high_count += 1
            else:
                low_count += 1
    return low_count * high_count


def part2(text):
    network = Network(text)
    (feeder,) = network.inputs_of("rx")
    assert network.kinds[feeder] == "&", "ipotesi: rx ha come unico ingresso una congiunzione"
    watched = network.inputs_of(feeder)
    high_presses = {name: [] for name in watched}
    presses = 0
    while any(len(times) < 2 for times in high_presses.values()):
        presses += 1
        for source, level, target in network.press_button():
            if target == feeder and level == HIGH:
                high_presses[source].append(presses)
    periods = []
    for name, times in high_presses.items():
        first, second = times[:2]
        assert second == 2 * first, f"{name}: l'ipotesi di ciclo puro non vale"
        periods.append(first)
    return math.lcm(*periods)


if __name__ == "__main__":
    assert part1(EXAMPLE_1) == 32000000
    assert part1(EXAMPLE_2) == 11687500
    data = read_input(20, 2023)
    print("part1:", part1(data))
    print("part2:", part2(data))
