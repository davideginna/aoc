"""2023 Day 7: Camel Cards - ordinare mani di poker semplificato."""
from collections import Counter

from aoc import read_input

EXAMPLE = "32T3K 765\nT55J5 684\nKK677 28\nKTJJT 220\nQQQJA 483\n"

CARD_ORDER = "23456789TJQKA"
CARD_ORDER_WITH_JOKERS = "J23456789TQKA"  # il jolly è la carta più debole


def parse(text):
    return [(hand, int(bid)) for hand, bid in (line.split() for line in text.strip().splitlines())]


def hand_type(hand):
    """Forza del tipo di mano: le occorrenze ordinate decrescenti (es. full = [3, 2])
    si confrontano correttamente come liste."""
    return sorted(Counter(hand).values(), reverse=True)


def strength(hand):
    return hand_type(hand), [CARD_ORDER.index(card) for card in hand]


def hand_type_with_jokers(hand):
    """Conviene sempre trasformare tutti i jolly nella carta già più numerosa."""
    jokers = hand.count("J")
    counts = hand_type(hand.replace("J", ""))
    if not counts:  # mano di soli jolly
        return [jokers]
    counts[0] += jokers
    return counts


def strength_with_jokers(hand):
    return hand_type_with_jokers(hand), [CARD_ORDER_WITH_JOKERS.index(card) for card in hand]


def total_winnings(hands, key):
    ranked = sorted(hands, key=lambda item: key(item[0]))
    return sum(rank * bid for rank, (_, bid) in enumerate(ranked, start=1))


def part1(hands):
    return total_winnings(hands, strength)


def part2(hands):
    return total_winnings(hands, strength_with_jokers)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 6440
    assert part2(parse(EXAMPLE)) == 5905
    data = parse(read_input(7, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
