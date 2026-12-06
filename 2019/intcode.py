"""Interprete Intcode condiviso (Advent of Code 2019, giorni 2, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25).

API
---
    from .intcode import Intcode, parse_program

    program = parse_program(read_input(9, 2019))   # "1,2,3" -> [1, 2, 3]
    computer = Intcode(program, inputs=[1])        # il programma viene copiato
    outputs = computer.run()                       # lista degli output prodotti

    computer.run(inputs=[...])   # aggiunge input in coda e riprende l'esecuzione
    computer.add_input(value)    # accoda uno o più interi
    computer.add_ascii_input(t)  # accoda i codici ASCII di una stringa (giorni 17, 21, 25)
    computer.halted              # True dopo l'istruzione 99
    computer.waiting_for_input   # True se si è fermato su un'istruzione 3 a coda vuota
    computer.memory              # memoria (lista), leggibile e modificabile
    computer.copy()              # clona l'intero stato (utile per esplorazioni a ventaglio)

`run()` esegue finché il programma termina (99) oppure deve leggere un input e la coda
è vuota: in quel caso si sospende *prima* dell'istruzione di input, così una chiamata
successiva con nuovi input riprende esattamente da lì. Restituisce solo gli output
prodotti durante quella chiamata. Chiamare `run()` su un programma terminato restituisce
una lista vuota.

Per input "non bloccanti" (giorno 23: leggere -1 se non c'è nulla) basta controllare
`waiting_for_input` dopo `run()` e richiamare `run(inputs=[-1])`.

Modi dei parametri: 0 = posizione, 1 = immediato, 2 = relativo (rispetto al relative
base, modificato dall'opcode 9). La memoria cresce automaticamente (inizializzata a 0)
quando si legge o si scrive oltre la fine del programma.
"""
from collections import deque

POSITION, IMMEDIATE, RELATIVE = 0, 1, 2

ADD, MULTIPLY, INPUT, OUTPUT = 1, 2, 3, 4
JUMP_IF_TRUE, JUMP_IF_FALSE, LESS_THAN, EQUALS = 5, 6, 7, 8
ADJUST_RELATIVE_BASE, HALT = 9, 99


def parse_program(text):
    """Converte il testo "1,0,0,3,..." nella lista di interi del programma."""
    return [int(value) for value in text.strip().split(",")]


class Intcode:
    """Un computer Intcode con memoria propria, coda di input e stato sospendibile."""

    def __init__(self, program, inputs=()):
        self.memory = list(program)
        self.inputs = deque(inputs)
        self.instruction_pointer = 0
        self.relative_base = 0
        self.halted = False
        self.waiting_for_input = False

    def copy(self):
        """Restituisce un nuovo computer con stato identico e indipendente."""
        clone = Intcode(self.memory, self.inputs)
        clone.instruction_pointer = self.instruction_pointer
        clone.relative_base = self.relative_base
        clone.halted = self.halted
        clone.waiting_for_input = self.waiting_for_input
        return clone

    def add_input(self, *values):
        self.inputs.extend(values)

    def add_ascii_input(self, text):
        """Accoda i caratteri di `text` come codici ASCII (aggiungere "\\n" se serve)."""
        self.inputs.extend(ord(ch) for ch in text)

    # --- accesso alla memoria -------------------------------------------------

    def _ensure_size(self, address):
        if address < 0:
            raise IndexError(f"indirizzo negativo: {address}")
        if address >= len(self.memory):
            self.memory.extend([0] * (address + 1 - len(self.memory)))

    def _read(self, address):
        self._ensure_size(address)
        return self.memory[address]

    def _write(self, address, value):
        self._ensure_size(address)
        self.memory[address] = value

    def _parameter_address(self, offset):
        """Indirizzo a cui si riferisce il parametro numero `offset` (1, 2, 3)
        dell'istruzione corrente, secondo il suo modo."""
        instruction = self._read(self.instruction_pointer)
        mode = instruction // (10 ** (offset + 1)) % 10
        raw_address = self.instruction_pointer + offset
        if mode == POSITION:
            return self._read(raw_address)
        if mode == IMMEDIATE:
            return raw_address
        if mode == RELATIVE:
            return self.relative_base + self._read(raw_address)
        raise ValueError(f"modo di parametro sconosciuto {mode} in {instruction}")

    def _param(self, offset):
        return self._read(self._parameter_address(offset))

    def _set_param(self, offset, value):
        self._write(self._parameter_address(offset), value)

    # --- esecuzione -----------------------------------------------------------

    def run(self, inputs=()):
        """Accoda `inputs` ed esegue fino a terminazione o fino a input mancante.
        Restituisce la lista degli output prodotti in questa chiamata."""
        self.inputs.extend(inputs)
        self.waiting_for_input = False
        outputs = []
        while not self.halted:
            opcode = self._read(self.instruction_pointer) % 100
            ip = self.instruction_pointer
            if opcode == ADD:
                self._set_param(3, self._param(1) + self._param(2))
                self.instruction_pointer += 4
            elif opcode == MULTIPLY:
                self._set_param(3, self._param(1) * self._param(2))
                self.instruction_pointer += 4
            elif opcode == INPUT:
                if not self.inputs:
                    self.waiting_for_input = True
                    break
                self._set_param(1, self.inputs.popleft())
                self.instruction_pointer += 2
            elif opcode == OUTPUT:
                outputs.append(self._param(1))
                self.instruction_pointer += 2
            elif opcode == JUMP_IF_TRUE:
                self.instruction_pointer = self._param(2) if self._param(1) != 0 else ip + 3
            elif opcode == JUMP_IF_FALSE:
                self.instruction_pointer = self._param(2) if self._param(1) == 0 else ip + 3
            elif opcode == LESS_THAN:
                self._set_param(3, int(self._param(1) < self._param(2)))
                self.instruction_pointer += 4
            elif opcode == EQUALS:
                self._set_param(3, int(self._param(1) == self._param(2)))
                self.instruction_pointer += 4
            elif opcode == ADJUST_RELATIVE_BASE:
                self.relative_base += self._param(1)
                self.instruction_pointer += 2
            elif opcode == HALT:
                self.halted = True
            else:
                raise ValueError(f"opcode sconosciuto {opcode} all'indirizzo {ip}")
        return outputs
