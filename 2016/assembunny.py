"""Interprete dell'assembunny, il linguaggio usato nei giorni 12, 23 e 25 del 2016.

Quattro registri interi (a, b, c, d), inizialmente a 0. Istruzioni:
    cpy x y   copia x (intero o registro) nel registro y
    inc x     incrementa il registro x
    dec x     decrementa il registro x
    jnz x y   se x != 0 salta di y istruzioni (x e y possono essere interi o registri)
    tgl x     "commuta" l'istruzione che si trova x istruzioni più avanti (giorno 23)
    out x     trasmette il valore x (giorno 25)

Istruzioni rese non valide da un tgl (es. `cpy 1 2`) vengono semplicemente saltate,
come richiesto dal testo del giorno 23.

Ottimizzazione (necessaria per il giorno 23 parte 2, utile per il giorno 12):
i programmi passano quasi tutto il tempo in due cicli ricorrenti, che qui vengono
riconosciuti ed eseguiti in un colpo solo:

    somma:            inc A / dec B / jnz B -2                  ->  A += B; B = 0
    moltiplicazione:  cpy X C / inc A / dec C / jnz C -2 /
                      dec D / jnz D -5                          ->  A += X * D; C = 0; D = 0

Il riconoscimento avviene al momento dell'esecuzione, guardando le istruzioni correnti
(quindi già modificate da eventuali tgl): se un tgl altera uno di questi cicli, il pattern
semplicemente non viene più riconosciuto e si torna all'esecuzione istruzione per istruzione.
Le scorciatoie sono equivalenti ai cicli solo se il contatore (B, o C e D) è positivo
all'ingresso: con valori negativi o nulli i cicli originali non terminerebbero (o farebbero
altro), per cui in quel caso la scorciatoia non viene applicata.
"""

REGISTERS = "abcd"

# Istruzione in cui si trasforma ciascuna istruzione quando viene commutata da tgl:
# quelle a un argomento diventano inc (o dec se erano inc), quelle a due argomenti
# diventano jnz (o cpy se erano jnz).
TOGGLED = {"inc": "dec", "dec": "inc", "tgl": "inc", "out": "inc", "jnz": "cpy", "cpy": "jnz"}


def parse_program(text):
    """Una lista di istruzioni, ciascuna come lista [opcode, argomento, ...]."""
    return [line.split() for line in text.strip().splitlines()]


class Computer:
    """Esegue un programma assembunny. Il programma viene copiato, perché tgl lo modifica."""

    def __init__(self, program, **initial_registers):
        self.program = [list(instruction) for instruction in program]
        self.registers = {name: 0 for name in REGISTERS}
        self.registers.update(initial_registers)
        self.pc = 0

    def value(self, argument):
        """Valore di un argomento: il contenuto del registro oppure l'intero letterale."""
        if argument in self.registers:
            return self.registers[argument]
        return int(argument)

    def is_halted(self):
        return not 0 <= self.pc < len(self.program)

    def state(self):
        """Stato completo della macchina, utile per riconoscere i cicli infiniti (giorno 25)."""
        return (
            self.pc,
            tuple(self.registers[name] for name in REGISTERS),
            tuple(tuple(instruction) for instruction in self.program),
        )

    def run(self):
        """Esegue fino alla terminazione (ignorando eventuali out) e restituisce i registri."""
        for _ in self.outputs():
            pass
        return self.registers

    def outputs(self):
        """Generatore dei valori trasmessi con out; termina quando il programma termina."""
        while not self.is_halted():
            output = self.step()
            if output is not None:
                yield output

    def step(self):
        """Esegue un'istruzione (o un ciclo riconosciuto). Restituisce il valore di out, se c'è."""
        if self.try_multiplication() or self.try_addition():
            return None

        opcode, *args = self.program[self.pc]
        next_pc = self.pc + 1
        output = None

        if opcode == "cpy":
            if args[1] in self.registers:
                self.registers[args[1]] = self.value(args[0])
        elif opcode == "inc":
            if args[0] in self.registers:
                self.registers[args[0]] += 1
        elif opcode == "dec":
            if args[0] in self.registers:
                self.registers[args[0]] -= 1
        elif opcode == "jnz":
            if self.value(args[0]) != 0:
                next_pc = self.pc + self.value(args[1])
        elif opcode == "tgl":
            self.toggle(self.pc + self.value(args[0]))
        elif opcode == "out":
            output = self.value(args[0])
        else:
            raise ValueError(f"istruzione sconosciuta: {self.program[self.pc]}")

        self.pc = next_pc
        return output

    def toggle(self, target):
        """Commuta l'istruzione all'indirizzo target; fuori dal programma non succede nulla."""
        if 0 <= target < len(self.program):
            instruction = self.program[target]
            instruction[0] = TOGGLED[instruction[0]]

    def instructions_at_pc(self, count):
        """Le prossime count istruzioni a partire da pc, o None se il programma finisce prima."""
        if self.pc + count > len(self.program):
            return None
        return self.program[self.pc:self.pc + count]

    def try_addition(self):
        """Riconosce `inc A / dec B / jnz B -2` (con B > 0) ed esegue A += B, B = 0."""
        window = self.instructions_at_pc(3)
        if window is None:
            return False
        (op1, *args1), (op2, *args2), (op3, *args3) = window
        if (op1, op2, op3) != ("inc", "dec", "jnz") or args3[1] != "-2":
            return False
        target, counter = args1[0], args2[0]
        if args3[0] != counter or target == counter:
            return False
        if target not in self.registers or counter not in self.registers:
            return False
        if self.registers[counter] <= 0:
            return False
        self.registers[target] += self.registers[counter]
        self.registers[counter] = 0
        self.pc += 3
        return True

    def try_multiplication(self):
        """Riconosce il doppio ciclo
            cpy X C / inc A / dec C / jnz C -2 / dec D / jnz D -5
        (con X > 0 e D > 0) ed esegue A += X * D, C = 0, D = 0."""
        window = self.instructions_at_pc(6)
        if window is None:
            return False
        opcodes = [instruction[0] for instruction in window]
        if opcodes != ["cpy", "inc", "dec", "jnz", "dec", "jnz"]:
            return False
        source, inner = window[0][1], window[0][2]
        target = window[1][1]
        outer = window[4][1]
        if not (window[2][1] == inner and window[3][1:] == [inner, "-2"]
                and window[5][1:] == [outer, "-5"]):
            return False
        if any(name not in self.registers for name in (target, inner, outer)):
            return False
        registers_used = [target, inner, outer]
        if source in self.registers:
            registers_used.append(source)
        if len(set(registers_used)) != len(registers_used):
            return False  # la scorciatoia vale solo se i registri coinvolti sono tutti distinti
        factor, repetitions = self.value(source), self.registers[outer]
        if factor <= 0 or repetitions <= 0:
            return False
        self.registers[target] += factor * repetitions
        self.registers[inner] = 0
        self.registers[outer] = 0
        self.pc += 6
        return True
