"""2024 Day 24: Crossed Wires - simulazione di un circuito di porte logiche (un sommatore).

Parte 2: il testo non dà un esempio verificabile per un sommatore, quindi la soluzione si basa
sull'analisi dell'input reale, che è un sommatore ripple-carry a N bit (N = 45) in cui per ogni bit i:
    s_i     = x_i XOR y_i
    z_i     = s_i XOR carry_i            (z_0 = x_0 XOR y_0)
    a_i     = x_i AND y_i
    b_i     = s_i AND carry_i
    carry_i+1 = a_i OR b_i                (z_N = carry_N)
Da questa struttura derivano regole che ogni porta corretta rispetta; le uscite che le violano
sono i fili scambiati (vedi `suspicious_wires`). Poiché le regole sono un'ipotesi sulla forma
dell'input, la risposta viene poi verificata: si cerca l'accoppiamento dei fili sospetti che,
una volta scambiati, fa sommare correttamente il circuito su molte coppie di numeri casuali.
"""
import random

from aoc import read_input

SMALL_EXAMPLE = """x00: 1
x01: 1
x02: 1
y00: 0
y01: 1
y02: 0

x00 AND y00 -> z00
x01 XOR y01 -> z01
x02 OR y02 -> z02
"""

LARGE_EXAMPLE = """x00: 1
x01: 0
x02: 1
x03: 1
x04: 0
y00: 1
y01: 1
y02: 1
y03: 1
y04: 1

ntg XOR fgs -> mjb
y02 OR x01 -> tnw
kwq OR kpj -> z05
x00 OR x03 -> fst
tgd XOR rvg -> z01
vdt OR tnw -> bfw
bfw AND frj -> z10
ffh OR nrd -> bqk
y00 AND y03 -> djm
y03 OR y00 -> psh
bqk OR frj -> z08
tnw OR fst -> frj
gnj AND tgd -> z11
bfw XOR mjb -> z00
x03 OR x00 -> vdt
gnj AND wpb -> z02
x04 AND y00 -> kjc
djm OR pbm -> qhw
nrd AND vdt -> hwm
kjc AND fst -> rvg
y04 OR y02 -> fgs
y01 AND x02 -> pbm
ntg OR kjc -> kwq
psh XOR fgs -> tgd
qhw XOR tgd -> z09
pbm OR djm -> kpj
x03 XOR y03 -> ffh
x00 XOR y04 -> ntg
bfw OR bqk -> z06
nrd XOR fgs -> wpb
frj XOR qhw -> z04
bqk OR frj -> z07
y03 OR x01 -> nrd
hwm AND bqk -> z03
tgd XOR rvg -> z12
tnw OR pbm -> gnj
"""

OPERATIONS = {
    "AND": lambda a, b: a & b,
    "OR": lambda a, b: a | b,
    "XOR": lambda a, b: a ^ b,
}


def parse(text):
    """Restituisce (valori iniziali {filo: bit}, porte {filo di uscita: (ingresso1, operazione, ingresso2)})."""
    values_block, gates_block = text.strip().split("\n\n")
    initial_values = {}
    for line in values_block.splitlines():
        wire, value = line.split(": ")
        initial_values[wire] = int(value)
    gates = {}
    for line in gates_block.splitlines():
        left, op, right, _, output = line.split()
        gates[output] = (left, op, right)
    return initial_values, gates


def simulate(initial_values, gates):
    """Calcola il valore di ogni filo, valutando le porte quando i loro ingressi sono noti.
    Restituisce None se il circuito ha un ciclo (possibile dopo uno scambio di uscite)."""
    values = dict(initial_values)
    pending = dict(gates)
    while pending:
        ready = {
            output: gate for output, gate in pending.items()
            if gate[0] in values and gate[2] in values
        }
        if not ready:
            return None
        for output, (left, op, right) in ready.items():
            values[output] = OPERATIONS[op](values[left], values[right])
            del pending[output]
    return values


def read_number(values, prefix):
    """Interpreta i fili prefix00, prefix01, ... come bit di un numero (00 = bit meno significativo)."""
    wires = sorted((w for w in values if w.startswith(prefix)), reverse=True)
    return int("".join(str(values[w]) for w in wires), 2)


def part1(data):
    return read_number(simulate(*data), "z")


def suspicious_wires(gates):
    """Uscite di porte che violano la struttura del sommatore ripple-carry descritta nel modulo."""
    last_z = max(w for w in gates if w.startswith("z"))
    consumers = {}  # filo -> operazioni delle porte che lo usano come ingresso
    for left, op, right in gates.values():
        consumers.setdefault(left, set()).add(op)
        consumers.setdefault(right, set()).add(op)

    def is_input_wire(wire):
        return wire[0] in "xy"

    suspicious = set()
    for output, (left, op, right) in gates.items():
        from_inputs = is_input_wire(left) and is_input_wire(right)
        first_bit = {left, right} == {"x00", "y00"}
        if output.startswith("z") and output != last_z and op != "XOR":
            suspicious.add(output)  # ogni z (tranne l'ultimo, che è un carry) esce da una XOR
        elif output == last_z and op != "OR":
            suspicious.add(output)  # l'ultimo z è il carry finale
        elif op == "XOR" and not from_inputs and not output.startswith("z"):
            suspicious.add(output)  # la XOR "interna" (s_i XOR carry_i) deve produrre z_i
        elif op == "XOR" and from_inputs and not first_bit and "XOR" not in consumers.get(output, ()):
            suspicious.add(output)  # s_i deve entrare nella XOR che produce z_i
        elif op == "AND" and not first_bit and "OR" not in consumers.get(output, ()):
            suspicious.add(output)  # a_i e b_i devono entrare nella OR del riporto
    return suspicious


def swap_outputs(gates, pairs):
    swapped = dict(gates)
    for a, b in pairs:
        swapped[a], swapped[b] = gates[b], gates[a]
    return swapped


def adds_correctly(gates, bits, trials=100):
    """Verifica su numeri casuali (più i casi limite 0 e tutti 1) che il circuito calcoli x + y."""
    rng = random.Random(24)
    max_value = (1 << bits) - 1
    pairs = [(0, 0), (max_value, max_value), (max_value, 1)]
    pairs += [(rng.randint(0, max_value), rng.randint(0, max_value)) for _ in range(trials)]
    for x, y in pairs:
        initial = {}
        for i in range(bits):
            initial[f"x{i:02d}"] = (x >> i) & 1
            initial[f"y{i:02d}"] = (y >> i) & 1
        values = simulate(initial, gates)
        if values is None or read_number(values, "z") != x + y:
            return False
    return True


def pairings(wires):
    """Tutti i modi di dividere una lista (di lunghezza pari) in coppie."""
    if not wires:
        yield []
        return
    first, rest = wires[0], wires[1:]
    for i, partner in enumerate(rest):
        for others in pairings(rest[:i] + rest[i + 1:]):
            yield [(first, partner)] + others


def find_swaps(initial_values, gates):
    """Coppie di uscite da scambiare: i fili sospetti accoppiati in modo che il circuito sommi bene."""
    bits = sum(w.startswith("x") for w in initial_values)
    candidates = sorted(suspicious_wires(gates))
    for pairs in pairings(candidates):
        if adds_correctly(swap_outputs(gates, pairs), bits):
            return pairs
    raise ValueError(f"nessun accoppiamento dei fili sospetti {candidates} corregge il sommatore")


def part2(data):
    pairs = find_swaps(*data)
    assert len(pairs) == 4, "il testo garantisce esattamente quattro scambi"
    return ",".join(sorted(wire for pair in pairs for wire in pair))


if __name__ == "__main__":
    assert part1(parse(SMALL_EXAMPLE)) == 4
    assert part1(parse(LARGE_EXAMPLE)) == 2024
    data = parse(read_input(24, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
