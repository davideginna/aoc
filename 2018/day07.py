"""2018 Day 7: The Sum of Its Parts - ordinamento topologico dei passi."""
import re
from collections import defaultdict

from aoc import read_input

EXAMPLE = """Step C must be finished before step A can begin.
Step C must be finished before step F can begin.
Step A must be finished before step B can begin.
Step A must be finished before step D can begin.
Step B must be finished before step E can begin.
Step D must be finished before step E can begin.
Step F must be finished before step E can begin.
"""


def parse(text):
    """Restituisce {passo: insieme dei passi che devono essere completati prima}."""
    prerequisites = defaultdict(set)
    for before, after in re.findall(r"Step (\w) must be finished before step (\w)", text):
        prerequisites[after].add(before)
        prerequisites[before]  # registra anche i passi senza prerequisiti
    return prerequisites


def part1(prerequisites):
    """A ogni passo si esegue il primo, in ordine alfabetico, tra quelli disponibili."""
    done = []
    while len(done) < len(prerequisites):
        available = [s for s, before in prerequisites.items() if s not in done and before <= set(done)]
        done.append(min(available))
    return "".join(done)


def part2(prerequisites, workers=5, base_duration=60):
    """Simula i lavoratori. Invece di avanzare di un secondo alla volta, il tempo salta al momento
    in cui finisce il primo passo in corso: solo allora possono liberarsi lavoratori e passi."""
    done = set()
    in_progress = {}  # passo -> istante in cui finisce
    time = 0
    while len(done) < len(prerequisites):
        available = sorted(
            s for s, before in prerequisites.items()
            if s not in done and s not in in_progress and before <= done
        )
        for step in available[:workers - len(in_progress)]:
            in_progress[step] = time + base_duration + ord(step) - ord("A") + 1
        time = min(in_progress.values())
        for step in [s for s, end in in_progress.items() if end == time]:
            del in_progress[step]
            done.add(step)
    return time


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == "CABDFE"
    assert part2(parse(EXAMPLE), workers=2, base_duration=0) == 15
    data = parse(read_input(7, 2018))
    print("part1:", part1(data))
    print("part2:", part2(data))
