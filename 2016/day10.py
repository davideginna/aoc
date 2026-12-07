"""2016 Day 10: Balance Bots - robot che si passano microchip confrontandone i valori."""
import re
from collections import defaultdict

from aoc import read_input

EXAMPLE = """value 5 goes to bot 2
bot 2 gives low to bot 1 and high to bot 0
value 3 goes to bot 1
bot 1 gives low to output 1 and high to bot 0
bot 0 gives low to output 2 and high to output 0
value 2 goes to bot 2
"""

VALUE_RULE = re.compile(r"value (\d+) goes to (bot \d+)")
BOT_RULE = re.compile(r"(bot \d+) gives low to (\w+ \d+) and high to (\w+ \d+)")


def parse(text):
    """Restituisce (valori iniziali come coppie (valore, bot), regole bot -> (dest. basso, dest. alto)).
    I destinatari sono stringhe come "bot 3" o "output 0"."""
    initial_values = []
    rules = {}
    for line in text.strip().splitlines():
        if match := VALUE_RULE.fullmatch(line):
            initial_values.append((int(match.group(1)), match.group(2)))
        else:
            bot, low, high = BOT_RULE.fullmatch(line).groups()
            rules[bot] = (low, high)
    return initial_values, rules


def simulate(initial_values, rules):
    """Fa girare la fabbrica finché nessun bot ha due chip.
    Restituisce (confronti: bot -> (basso, alto), contenuto finale dei contenitori)."""
    holding = defaultdict(list)
    for value, bot in initial_values:
        holding[bot].append(value)
    comparisons = {}
    while True:
        ready = [bot for bot, chips in holding.items() if bot.startswith("bot") and len(chips) == 2]
        if not ready:
            return comparisons, holding
        for bot in ready:
            low, high = sorted(holding.pop(bot))
            comparisons[bot] = (low, high)
            low_target, high_target = rules[bot]
            holding[low_target].append(low)
            holding[high_target].append(high)


def bot_comparing(data, low, high):
    comparisons, _ = simulate(*data)
    bot = next(bot for bot, pair in comparisons.items() if pair == (low, high))
    return int(bot.split()[1])


def part1(data):
    return bot_comparing(data, 17, 61)


def output_product(data):
    """Prodotto dei chip finiti nei contenitori 0, 1 e 2 (uno per contenitore)."""
    _, holding = simulate(*data)
    product = 1
    for output in ("output 0", "output 1", "output 2"):
        product *= holding[output][0]
    return product


def part2(data):
    return output_product(data)


if __name__ == "__main__":
    assert bot_comparing(parse(EXAMPLE), 2, 5) == 2
    assert part2(parse(EXAMPLE)) == 5 * 2 * 3
    data = parse(read_input(10, 2016))
    print("part1:", part1(data))
    print("part2:", part2(data))
