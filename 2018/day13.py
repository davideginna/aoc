"""2018 Day 13: Mine Cart Madness - carrelli su binari, collisioni."""
from dataclasses import dataclass

from aoc import read_input

EXAMPLE_STRAIGHT = "|\nv\n|\n|\n|\n^\n|\n"

EXAMPLE = r"""/->-\
|   |  /----\
| /-+--+-\  |
| | |  | v  |
\-+-/  \-+--/
  \------/
"""

EXAMPLE_PART2 = r"""/>-<\  
|   |  
| /<+-\
| | | v
\>+</ |
  |   ^
  \<->/
"""

# Direzioni come (dx, dy), con y che cresce verso il basso.
DIRECTIONS = {"^": (0, -1), "v": (0, 1), "<": (-1, 0), ">": (1, 0)}
# Binario che sta sotto un carrello all'inizio (il testo garantisce un rettilineo).
TRACK_UNDER_CART = {"^": "|", "v": "|", "<": "-", ">": "-"}


@dataclass
class Cart:
    x: int
    y: int
    dx: int
    dy: int
    intersections_seen: int = 0
    crashed: bool = False


def parse(text):
    """Restituisce (righe dei binari senza carrelli, posizioni e direzioni iniziali dei carrelli)."""
    rows = []
    carts = []
    for y, line in enumerate(text.splitlines()):
        row = []
        for x, ch in enumerate(line):
            if ch in DIRECTIONS:
                carts.append((x, y, ch))
                ch = TRACK_UNDER_CART[ch]
            row.append(ch)
        rows.append("".join(row))
    return rows, carts


def make_carts(cart_specs):
    return [Cart(x, y, *DIRECTIONS[symbol]) for x, y, symbol in cart_specs]


def turn(cart, track):
    """Aggiorna la direzione del carrello in base al pezzo di binario su cui è appena arrivato."""
    if track == "/":
        cart.dx, cart.dy = -cart.dy, -cart.dx
    elif track == "\\":
        cart.dx, cart.dy = cart.dy, cart.dx
    elif track == "+":
        # Ciclo sinistra, dritto, destra (indipendente dall'incrocio).
        choice = cart.intersections_seen % 3
        if choice == 0:
            cart.dx, cart.dy = cart.dy, -cart.dx  # sinistra
        elif choice == 2:
            cart.dx, cart.dy = -cart.dy, cart.dx  # destra
        cart.intersections_seen += 1


def tick(rows, carts):
    """Muove ogni carrello di un passo, in ordine di lettura (riga, poi colonna).

    Un carrello coinvolto in un incidente viene segnato come distrutto subito, insieme a
    quello che ha urtato: un carrello distrutto non si muove più nel resto del tick.
    Restituisce le posizioni (x, y) degli incidenti in ordine cronologico.
    """
    crashes = []
    for cart in sorted(carts, key=lambda c: (c.y, c.x)):
        if cart.crashed:
            continue
        cart.x += cart.dx
        cart.y += cart.dy
        for other in carts:
            if other is not cart and not other.crashed and (other.x, other.y) == (cart.x, cart.y):
                cart.crashed = other.crashed = True
                crashes.append((cart.x, cart.y))
                break
        if not cart.crashed:
            turn(cart, rows[cart.y][cart.x])
    return crashes


def part1(data):
    rows, cart_specs = data
    carts = make_carts(cart_specs)
    while True:
        crashes = tick(rows, carts)
        if crashes:
            x, y = crashes[0]
            return f"{x},{y}"


def part2(data):
    rows, cart_specs = data
    carts = make_carts(cart_specs)
    # Il testo presuppone un numero dispari di carrelli: ne resta sempre uno.
    while True:
        tick(rows, carts)
        carts = [cart for cart in carts if not cart.crashed]
        if len(carts) == 1:
            return f"{carts[0].x},{carts[0].y}"


if __name__ == "__main__":
    assert part1(parse(EXAMPLE_STRAIGHT)) == "0,3"
    assert part1(parse(EXAMPLE)) == "7,3"
    assert part2(parse(EXAMPLE_PART2)) == "6,4"
    data = parse(read_input(13, 2018))
    print("part1:", part1(data))
    print("part2:", part2(data))
