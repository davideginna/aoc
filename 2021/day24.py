"""2021 Day 24: Arithmetic Logic Unit - numero di serie (MONAD) a 14 cifre valido.

Provare tutti i 9^14 numeri è impossibile: la soluzione si basa su un'analisi manuale
dell'input (MONAD), che il testo NON garantisce ma che vale per l'input reale.

Struttura dell'input: 14 blocchi da 18 istruzioni, uno per cifra, identici tranne tre
costanti (riga 5 "div z D", riga 6 "add x A", riga 16 "add y B"). Ogni blocco equivale a:

    x = (z % 26) + A != w        # w = cifra letta
    z = z // D                   # D è 1 oppure 26
    if x: z = z * 26 + w + B

Cioè z è usato come una pila di numeri in base 26:
- i blocchi con D = 1 hanno sempre A >= 10, quindi la condizione è sempre vera e
  il blocco fa push di (w + B);
- i blocchi con D = 26 fanno pop della cima; per non fare un nuovo push serve
  w = cima + A.
I blocchi push e pop sono 7 e 7: z vale 0 alla fine solo se ogni pop non fa push,
cioè per ogni coppia (push alla cifra i con B_i, pop alla cifra j con A_j):

    w_j = w_i + B_i + A_j

Ogni coppia si risolve indipendentemente scegliendo la cifra w_i più grande (parte 1)
o più piccola (parte 2) che mantiene entrambe le cifre tra 1 e 9.
Il risultato viene poi verificato eseguendo davvero il programma ALU.
"""
from aoc import read_input

# Esempio del testo: converte l'input in binario (w, x, y, z = bit dal più alto).
BINARY_EXAMPLE = """inp w
add z w
mod z 2
div w 2
add y w
mod y 2
div w 2
add x w
mod x 2
div w 2
mod w 2
"""

BLOCK_LENGTH = 18
DIGITS = 14
# Posizioni (0-based) delle costanti che variano da un blocco all'altro.
DIV_Z_LINE, ADD_X_LINE, ADD_Y_LINE = 4, 5, 15


def parse(text):
    return [line.split() for line in text.strip().splitlines()]


def run_alu(program, inputs):
    """Esegue il programma ALU e restituisce i registri finali."""
    registers = {"w": 0, "x": 0, "y": 0, "z": 0}
    pending_inputs = iter(inputs)

    def value(operand):
        return registers[operand] if operand in registers else int(operand)

    for instruction in program:
        op, target = instruction[0], instruction[1]
        if op == "inp":
            registers[target] = next(pending_inputs)
            continue
        a, b = registers[target], value(instruction[2])
        if op == "add":
            registers[target] = a + b
        elif op == "mul":
            registers[target] = a * b
        elif op == "div":
            registers[target] = int(a / b)  # troncamento verso zero, come da testo
        elif op == "mod":
            registers[target] = a % b
        elif op == "eql":
            registers[target] = int(a == b)
        else:
            raise ValueError(f"istruzione sconosciuta: {op}")
    return registers


def block_constants(program):
    """Estrae (D, A, B) per ogni cifra, controllando che i blocchi abbiano la struttura attesa."""
    assert len(program) == BLOCK_LENGTH * DIGITS
    template = program[:BLOCK_LENGTH]
    variable_lines = (DIV_Z_LINE, ADD_X_LINE, ADD_Y_LINE)
    constants = []
    for start in range(0, len(program), BLOCK_LENGTH):
        block = program[start:start + BLOCK_LENGTH]
        for i, (line, expected) in enumerate(zip(block, template)):
            if i in variable_lines:
                assert line[:2] == expected[:2], f"struttura inattesa: {line}"
            else:
                assert line == expected, f"struttura inattesa: {line}"
        constants.append(tuple(int(block[i][2]) for i in variable_lines))
    return constants


def digit_constraints(program):
    """Coppie (i, j, delta) con il vincolo w_j = w_i + delta."""
    constraints = []
    stack = []  # (indice cifra, B) dei push ancora aperti
    for digit, (div_z, add_x, add_y) in enumerate(block_constants(program)):
        if div_z == 1:
            assert add_x >= 10, "un blocco push dovrebbe sempre fare push"
            stack.append((digit, add_y))
        else:
            pushed_digit, pushed_add_y = stack.pop()
            constraints.append((pushed_digit, digit, pushed_add_y + add_x))
    assert not stack
    return constraints


def solve(program, prefer_largest):
    digits = [0] * DIGITS
    for i, j, delta in digit_constraints(program):
        # w_i deve stare in 1..9 e anche w_j = w_i + delta
        candidates = [w for w in range(1, 10) if 1 <= w + delta <= 9]
        digits[i] = max(candidates) if prefer_largest else min(candidates)
        digits[j] = digits[i] + delta
    assert run_alu(program, digits)["z"] == 0, "il programma ALU non accetta il numero trovato"
    return int("".join(map(str, digits)))


def part1(program):
    return solve(program, prefer_largest=True)


def part2(program):
    return solve(program, prefer_largest=False)


if __name__ == "__main__":
    assert run_alu(parse(BINARY_EXAMPLE), [13]) == {"w": 1, "x": 1, "y": 0, "z": 1}
    assert run_alu(parse("inp x\nmul x -1"), [7])["x"] == -7
    data = parse(read_input(24, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
