"""Day 10: Factory - minimo numero di pressioni dei pulsanti per configurare le macchine."""
import re
from functools import cache
from itertools import combinations

INFINITY = float("inf")

from aoc import read_input

EXAMPLE = """[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}
"""


def parse(text):
    """Ogni macchina: (luci obiettivo come lista di bool, pulsanti come tuple di indici, joltage)."""
    machines = []
    for line in text.strip().splitlines():
        lights = [ch == "#" for ch in re.search(r"\[(.*?)\]", line).group(1)]
        buttons = [tuple(map(int, b.split(","))) for b in re.findall(r"\((.*?)\)", line)]
        joltage = list(map(int, re.search(r"\{(.*?)\}", line).group(1).split(",")))
        machines.append((lights, buttons, joltage))
    return machines


def fewest_presses_for_lights(lights, buttons):
    """Premere due volte un pulsante equivale a non premerlo, quindi basta
    provare i sottoinsiemi di pulsanti in ordine di dimensione crescente."""
    for count in range(len(buttons) + 1):
        for chosen in combinations(buttons, count):
            state = [False] * len(lights)
            for button in chosen:
                for light in button:
                    state[light] = not state[light]
            if state == lights:
                return count
    raise ValueError("configurazione irraggiungibile")


def part1(machines):
    return sum(fewest_presses_for_lights(lights, buttons) for lights, buttons, _ in machines)


def fewest_presses_for_joltage(buttons, joltage):
    """Minimo numero di pressioni per portare i contatori esattamente a `joltage`.

    Idea (ricorsione per dimezzamento):
    - ogni pulsante viene premuto n volte; scriviamo n = 2*k + b con b in {0, 1};
    - i pulsanti con b = 1 formano un sottoinsieme S, che fissa la parità di ogni
      contatore: deve coincidere con la parità dell'obiettivo;
    - tolto l'effetto di S, il resto è pari e corrisponde a premere due volte
      ciascun pulsante k volte, cioè lo stesso problema con obiettivo dimezzato.
    Quindi f(obiettivo) = min su S compatibili di |S| + 2 * f((obiettivo - S) / 2).

    Alternativa più semplice da leggere ma con una dipendenza esterna:
    risolvere un ILP con scipy.optimize.milp.
    """
    counters = len(joltage)

    # Precalcolo: per ogni combinazione di parità, i sottoinsiemi che la producono
    # con il relativo effetto sui contatori e il numero di pulsanti premuti.
    subsets_by_parity = {}
    for count in range(len(buttons) + 1):
        for chosen in combinations(buttons, count):
            effect = [0] * counters
            for button in chosen:
                for counter in button:
                    effect[counter] += 1
            parity = tuple(e % 2 for e in effect)
            subsets_by_parity.setdefault(parity, []).append((effect, count))

    @cache
    def solve(target):
        if not any(target):
            return 0
        best = INFINITY
        parity = tuple(t % 2 for t in target)
        for effect, count in subsets_by_parity.get(parity, []):
            rest = [t - e for t, e in zip(target, effect)]
            if min(rest) < 0:
                continue
            best = min(best, count + 2 * solve(tuple(r // 2 for r in rest)))
        return best

    result = solve(tuple(joltage))
    if result == INFINITY:
        raise ValueError("joltage irraggiungibile")
    return result


def part2(machines):
    return sum(fewest_presses_for_joltage(buttons, joltage) for _, buttons, joltage in machines)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 7
    assert part2(parse(EXAMPLE)) == 33
    print("part1:", part1(parse(read_input(10, 2025))))
    print("part2:", part2(parse(read_input(10, 2025))))
