"""2018 Day 4: Repose Record - guardie addormentate durante il turno di mezzanotte."""
import re
from collections import Counter, defaultdict

from aoc import read_input

EXAMPLE = """[1518-11-01 00:00] Guard #10 begins shift
[1518-11-01 00:05] falls asleep
[1518-11-01 00:25] wakes up
[1518-11-01 00:30] falls asleep
[1518-11-01 00:55] wakes up
[1518-11-01 23:58] Guard #99 begins shift
[1518-11-02 00:40] falls asleep
[1518-11-02 00:50] wakes up
[1518-11-03 00:05] Guard #10 begins shift
[1518-11-03 00:24] falls asleep
[1518-11-03 00:29] wakes up
[1518-11-04 00:02] Guard #99 begins shift
[1518-11-04 00:36] falls asleep
[1518-11-04 00:46] wakes up
[1518-11-05 00:03] Guard #99 begins shift
[1518-11-05 00:45] falls asleep
[1518-11-05 00:55] wakes up
"""


def parse(text):
    """Restituisce {id guardia: Counter(minuto -> numero di volte che dormiva in quel minuto)}.

    Le righe sono in ordine sparso, ma il formato del timestamp si ordina correttamente come stringa.
    Le guardie dormono e si svegliano solo durante l'ora 00:xx, quindi basta il minuto."""
    asleep_minutes = defaultdict(Counter)
    guard = fell_asleep_at = None
    for line in sorted(text.strip().splitlines()):
        minute = int(line[15:17])
        if "Guard" in line:
            guard = int(re.search(r"#(\d+)", line).group(1))
        elif "falls asleep" in line:
            fell_asleep_at = minute
        else:  # wakes up
            asleep_minutes[guard].update(range(fell_asleep_at, minute))
    return asleep_minutes


def most_common_minute(minutes):
    return minutes.most_common(1)[0][0]


def part1(asleep_minutes):
    """Guardia che dorme più minuti in totale, per il minuto in cui dorme più spesso."""
    guard = max(asleep_minutes, key=lambda g: sum(asleep_minutes[g].values()))
    return guard * most_common_minute(asleep_minutes[guard])


def part2(asleep_minutes):
    """Coppia (guardia, minuto) con il maggior numero di volte addormentata."""
    _, guard, minute = max(
        (count, guard, minute)
        for guard, minutes in asleep_minutes.items()
        for minute, count in minutes.items()
    )
    return guard * minute


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 240
    assert part2(parse(EXAMPLE)) == 4455
    data = parse(read_input(4, 2018))
    print("part1:", part1(data))
    print("part2:", part2(data))
