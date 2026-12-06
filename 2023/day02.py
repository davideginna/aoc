"""2023 Day 2: Cube Conundrum - estrazioni di cubi colorati da un sacchetto."""
from aoc import read_input

EXAMPLE = """Game 1: 3 blue, 4 red; 1 red, 2 green, 6 blue; 2 green
Game 2: 1 blue, 2 green; 3 green, 4 blue, 1 red; 1 green, 1 blue
Game 3: 8 green, 6 blue, 20 red; 5 blue, 4 red, 13 green; 5 green, 1 red
Game 4: 1 green, 3 red, 6 blue; 3 green, 6 red; 3 green, 15 blue, 14 red
Game 5: 6 red, 1 blue, 3 green; 2 blue, 1 red, 2 green
"""

BAG = {"red": 12, "green": 13, "blue": 14}


def parse(text):
    """Restituisce {id partita: lista di estrazioni}, ogni estrazione è {colore: quantità}."""
    games = {}
    for line in text.strip().splitlines():
        header, draws_text = line.split(": ")
        draws = []
        for draw_text in draws_text.split("; "):
            draw = {}
            for item in draw_text.split(", "):
                count, color = item.split()
                draw[color] = int(count)
            draws.append(draw)
        games[int(header.split()[1])] = draws
    return games


def is_possible(draws):
    return all(count <= BAG[color] for draw in draws for color, count in draw.items())


def minimum_set_power(draws):
    """Il minimo numero di cubi per colore è il massimo estratto; la potenza è il loro prodotto."""
    power = 1
    for color in BAG:
        power *= max(draw.get(color, 0) for draw in draws)
    return power


def part1(games):
    return sum(game_id for game_id, draws in games.items() if is_possible(draws))


def part2(games):
    return sum(minimum_set_power(draws) for draws in games.values())


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 8
    assert part2(parse(EXAMPLE)) == 2286
    data = parse(read_input(2, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
