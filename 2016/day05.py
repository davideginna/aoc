"""2016 Day 5: How About a Nice Game of Chess? - password da hash MD5 con cinque zeri iniziali."""
import hashlib
from itertools import count

from aoc import read_input

PASSWORD_LENGTH = 8


def interesting_hashes(door_id):
    """Genera in ordine gli hash esadecimali (di door_id + indice) che iniziano con "00000".

    Per velocità: l'MD5 del prefisso door_id viene calcolato una sola volta e copiato,
    e il controllo dei cinque zeri si fa sui byte grezzi (due byte nulli e il terzo < 16)
    invece di costruire ogni volta la stringa esadecimale."""
    prefix_hash = hashlib.md5(door_id.encode())
    for index in count():
        candidate = prefix_hash.copy()
        candidate.update(str(index).encode())
        digest = candidate.digest()
        if digest[0] == 0 and digest[1] == 0 and digest[2] < 16:
            yield candidate.hexdigest()


def find_passwords(door_id):
    """Calcola le password di entrambe le parti con un'unica scansione degli hash,
    perché il calcolo degli MD5 è la parte costosa (decine di milioni di hash).

    - parte 1: il sesto carattere di ciascuno dei primi otto hash interessanti;
    - parte 2: il sesto carattere è la posizione (0-7) e il settimo il carattere;
      posizioni non valide o già occupate vengono ignorate."""
    first_password = ""
    second_password = [None] * PASSWORD_LENGTH
    for hex_hash in interesting_hashes(door_id):
        if len(first_password) < PASSWORD_LENGTH:
            first_password += hex_hash[5]
        position = int(hex_hash[5], 16)
        if position < PASSWORD_LENGTH and second_password[position] is None:
            second_password[position] = hex_hash[6]
        if len(first_password) == PASSWORD_LENGTH and None not in second_password:
            return first_password, "".join(second_password)


if __name__ == "__main__":
    assert find_passwords("abc") == ("18f47a30", "05ace8e3")
    door_id = read_input(5, 2016).strip()
    first, second = find_passwords(door_id)
    print("part1:", first)
    print("part2:", second)
