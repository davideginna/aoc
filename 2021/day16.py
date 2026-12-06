"""2021 Day 16: Packet Decoder - decodifica di pacchetti binari annidati.

Un pacchetto è decodificato in un albero di `Packet`; le due parti sono poi semplici
visite ricorsive dell'albero.
"""
from dataclasses import dataclass, field
from math import prod

from aoc import read_input

LITERAL_TYPE = 4


@dataclass
class Packet:
    version: int
    type_id: int
    value: int = 0  # solo per i letterali
    children: list = field(default_factory=list)  # solo per gli operatori


class BitReader:
    """Legge campi di bit consecutivi da una stringa di '0'/'1'."""

    def __init__(self, bits):
        self.bits = bits
        self.pos = 0

    def read(self, count):
        value = int(self.bits[self.pos:self.pos + count], 2)
        self.pos += count
        return value


def parse(text):
    hex_string = text.strip()
    return "".join(f"{int(ch, 16):04b}" for ch in hex_string)


def read_packet(reader):
    version = reader.read(3)
    type_id = reader.read(3)
    if type_id == LITERAL_TYPE:
        # gruppi di 5 bit: il primo bit vale 1 se seguono altri gruppi
        value = 0
        keep_reading = True
        while keep_reading:
            keep_reading = reader.read(1) == 1
            value = value * 16 + reader.read(4)
        return Packet(version, type_id, value=value)

    packet = Packet(version, type_id)
    if reader.read(1) == 0:
        # i 15 bit seguenti indicano la lunghezza totale in bit dei sotto-pacchetti
        end = reader.read(15) + reader.pos
        while reader.pos < end:
            packet.children.append(read_packet(reader))
    else:
        # gli 11 bit seguenti indicano il numero di sotto-pacchetti
        for _ in range(reader.read(11)):
            packet.children.append(read_packet(reader))
    return packet


def decode(bits):
    """Decodifica il pacchetto più esterno (gli zeri finali di riempimento sono ignorati)."""
    return read_packet(BitReader(bits))


def version_sum(packet):
    return packet.version + sum(version_sum(child) for child in packet.children)


def evaluate(packet):
    if packet.type_id == LITERAL_TYPE:
        return packet.value
    values = [evaluate(child) for child in packet.children]
    operations = {
        0: sum,
        1: prod,
        2: min,
        3: max,
        5: lambda v: int(v[0] > v[1]),
        6: lambda v: int(v[0] < v[1]),
        7: lambda v: int(v[0] == v[1]),
    }
    return operations[packet.type_id](values)


def part1(bits):
    return version_sum(decode(bits))


def part2(bits):
    return evaluate(decode(bits))


if __name__ == "__main__":
    assert decode(parse("D2FE28")).value == 2021
    assert part1(parse("8A004A801A8002F478")) == 16
    assert part1(parse("620080001611562C8802118E34")) == 12
    assert part1(parse("C0015000016115A2E0802F182340")) == 23
    assert part1(parse("A0016C880162017C3686B18A3D4780")) == 31
    assert part2(parse("C200B40A82")) == 3
    assert part2(parse("04005AC33890")) == 54
    assert part2(parse("880086C3E88112")) == 7
    assert part2(parse("CE00C43D881120")) == 9
    assert part2(parse("D8005AC2A8F0")) == 1
    assert part2(parse("F600BC2D8F")) == 0
    assert part2(parse("9C005AC2F8F0")) == 0
    assert part2(parse("9C0141080250320F1802104A08")) == 1
    data = parse(read_input(16, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
