"""2020 Day 14: Docking Data - maschere di bit a 36 bit applicate alla memoria."""
import re

from aoc import read_input

EXAMPLE_PART2 = """mask = 000000000000000000000000000000X1001X
mem[42] = 100
mask = 00000000000000000000000000000000X0XX
mem[26] = 1
"""

EXAMPLE = """mask = XXXXXXXXXXXXXXXXXXXXXXXXXXXXX1XXXX0X
mem[8] = 11
mem[7] = 101
mem[8] = 0
"""

MEM_PATTERN = re.compile(r"mem\[(\d+)\] = (\d+)")


def parse(text):
    """Lista di ("mask", stringa) oppure ("mem", indirizzo, valore)."""
    program = []
    for line in text.strip().splitlines():
        if line.startswith("mask"):
            program.append(("mask", line.split(" = ")[1]))
        else:
            address, value = MEM_PATTERN.fullmatch(line).groups()
            program.append(("mem", int(address), int(value)))
    return program


def apply_value_mask(mask, value):
    """I bit 0/1 della maschera sovrascrivono il valore, le X lo lasciano invariato."""
    ones = int(mask.replace("X", "0"), 2)
    keep = int(mask.replace("1", "0").replace("X", "1"), 2)
    return (value & keep) | ones


def floating_addresses(mask, address):
    """Tutti gli indirizzi generati dalla maschera versione 2: 1 forza il bit a 1,
    0 lo lascia invariato, X assume entrambi i valori (2^numero_di_X indirizzi;
    nell'input le X per maschera sono al massimo 9, quindi al più 512 indirizzi)."""
    bits = format(address, "036b")
    addresses = [""]
    for mask_bit, address_bit in zip(mask, bits):
        if mask_bit == "0":
            options = [address_bit]
        elif mask_bit == "1":
            options = ["1"]
        else:
            options = ["0", "1"]
        addresses = [prefix + option for prefix in addresses for option in options]
    return [int(a, 2) for a in addresses]


def part1(program):
    memory = {}
    mask = "X" * 36
    for instruction in program:
        if instruction[0] == "mask":
            mask = instruction[1]
        else:
            _, address, value = instruction
            memory[address] = apply_value_mask(mask, value)
    return sum(memory.values())


def part2(program):
    memory = {}
    mask = "0" * 36
    for instruction in program:
        if instruction[0] == "mask":
            mask = instruction[1]
        else:
            _, address, value = instruction
            for target in floating_addresses(mask, address):
                memory[target] = value
    return sum(memory.values())


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 165
    assert part2(parse(EXAMPLE_PART2)) == 208
    data = parse(read_input(14, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
