"""2019 Day 23: Category Six - rete di 50 computer Intcode che si scambiano pacchetti.

Simulazione a turni: a ogni turno ogni computer viene eseguito finché non resta senza
input. I pacchetti in arrivo vengono accodati direttamente nella coda di input del
computer destinatario (X e Y consecutivi); se la coda è vuota il computer riceve -1.
Questo ordine di esecuzione è una scelta arbitraria ma lecita: il testo non impone
tempistiche, solo l'ordine dei pacchetti per ciascun destinatario.

Parte 2: la rete è considerata inattiva quando per IDLE_ROUNDS turni consecutivi nessun
computer invia pacchetti (a ogni turno ogni computer svuota la propria coda, quindi alla
fine di un turno silenzioso tutte le code sono vuote e tutti stanno ricevendo -1).
Con l'input reale il risultato è lo stesso con 1, 2 o 3 turni; 2 è un margine di
sicurezza nel caso un computer impieghi più letture di -1 prima di inviare.

Non ci sono esempi eseguibili nel testo.
"""
from aoc import read_input

from .intcode import Intcode, parse_program

NETWORK_SIZE = 50
NAT_ADDRESS = 255
NO_PACKET = -1
IDLE_ROUNDS = 2


class Network:
    def __init__(self, program):
        self.computers = [Intcode(program, inputs=[address]) for address in range(NETWORK_SIZE)]

    def run_round(self):
        """Esegue ogni computer una volta e consegna i pacchetti prodotti.
        Restituisce i pacchetti (destinazione, x, y) inviati in questo turno."""
        sent = []
        for computer in self.computers:
            if not computer.inputs:
                computer.add_input(NO_PACKET)
            outputs = computer.run()
            assert len(outputs) % 3 == 0, "pacchetto inviato a metà"
            for i in range(0, len(outputs), 3):
                destination, x, y = outputs[i:i + 3]
                sent.append((destination, x, y))
                if destination != NAT_ADDRESS:
                    self.computers[destination].add_input(x, y)
        return sent


def part1(program):
    network = Network(program)
    while True:
        for destination, _, y in network.run_round():
            if destination == NAT_ADDRESS:
                return y



def part2(program):
    """Primo Y consegnato dal NAT al computer 0 due volte di seguito."""
    network = Network(program)
    nat_packet = None
    last_delivered_y = None
    silent_rounds = 0
    while True:
        sent = network.run_round()
        for destination, x, y in sent:
            if destination == NAT_ADDRESS:
                nat_packet = (x, y)  # il NAT ricorda solo l'ultimo pacchetto
        silent_rounds = 0 if sent else silent_rounds + 1
        if silent_rounds >= IDLE_ROUNDS and nat_packet is not None:
            x, y = nat_packet
            if y == last_delivered_y:
                return y
            network.computers[0].add_input(x, y)
            last_delivered_y = y
            silent_rounds = 0


if __name__ == "__main__":
    data = parse_program(read_input(23, 2019))
    print("part1:", part1(data))
    print("part2:", part2(data))
