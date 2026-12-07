"""2016 Day 7: Internet Protocol Version 7 - sequenze ABBA dentro e fuori dalle parentesi quadre."""
import re

from aoc import read_input


def parse(text):
    return text.split()


def split_address(address):
    """Restituisce (parti fuori dalle [], parti dentro le [] ("hypernet"))."""
    pieces = re.split(r"[\[\]]", address)
    # Le parti si alternano: fuori, dentro, fuori, ...
    return pieces[0::2], pieces[1::2]


def has_abba(text):
    """Contiene una sequenza xyyx con x != y."""
    return any(
        a == d and b == c and a != b
        for a, b, c, d in zip(text, text[1:], text[2:], text[3:])
    )


def supports_tls(address):
    supernets, hypernets = split_address(address)
    return any(map(has_abba, supernets)) and not any(map(has_abba, hypernets))


def part1(addresses):
    return sum(supports_tls(a) for a in addresses)


def abas(text):
    """Tutte le sequenze xyx (con x != y) contenute nel testo."""
    return {a + b + c for a, b, c in zip(text, text[1:], text[2:]) if a == c and a != b}


def supports_ssl(address):
    """Un ABA fuori dalle [] con il corrispondente BAB (yxy) dentro le []."""
    supernets, hypernets = split_address(address)
    outside = set().union(*map(abas, supernets))
    inside = set().union(*map(abas, hypernets))
    return any(aba[1] + aba[0] + aba[1] in inside for aba in outside)


def part2(addresses):
    return sum(supports_ssl(a) for a in addresses)


if __name__ == "__main__":
    assert supports_tls("abba[mnop]qrst")
    assert not supports_tls("abcd[bddb]xyyx")
    assert not supports_tls("aaaa[qwer]tyui")
    assert supports_tls("ioxxoj[asdfgh]zxcvbn")
    assert supports_ssl("aba[bab]xyz")
    assert not supports_ssl("xyx[xyx]xyx")
    assert supports_ssl("aaa[kek]eke")
    assert supports_ssl("zazbz[bzb]cdb")
    data = parse(read_input(7, 2016))
    print("part1:", part1(data))
    print("part2:", part2(data))
