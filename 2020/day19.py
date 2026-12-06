"""2020 Day 19: Monster Messages - messaggi validi secondo una grammatica di regole."""
from aoc import read_input

EXAMPLE = """0: 4 1 5
1: 2 3 | 3 2
2: 4 4 | 5 5
3: 4 5 | 5 4
4: "a"
5: "b"

ababbb
bababa
abbbab
aaabbb
aaaabbb
"""

EXAMPLE_WITH_LOOPS = """42: 9 14 | 10 1
9: 14 27 | 1 26
10: 23 14 | 28 1
1: "a"
11: 42 31
5: 1 14 | 15 1
19: 14 1 | 14 14
12: 24 14 | 19 1
16: 15 1 | 14 14
31: 14 17 | 1 13
6: 14 14 | 1 14
2: 1 24 | 14 4
0: 8 11
13: 14 3 | 1 12
15: 1 | 14
17: 14 2 | 1 7
23: 25 1 | 22 14
28: 16 1
4: 1 1
20: 14 14 | 1 15
3: 5 14 | 16 1
27: 1 6 | 14 18
14: "b"
21: 14 1 | 1 14
25: 1 1 | 1 14
22: 14 14
8: 42
26: 14 22 | 1 20
18: 15 15
7: 14 5 | 1 21
24: 14 1

abbbbbabbbaaaababbaabbbbabababbbabbbbbbabaaaa
bbabbbbaabaabba
babbbbaabbbbbabbbbbbaabaaabaaa
aaabbbbbbaaaabaababaabababbabaaabbababababaaa
bbbbbbbaaaabbbbaaabbabaaa
bbbababbbbaaaaaaaabbababaaababaabab
ababaaaaaabaaab
ababaaaaabbbaba
baabbaaaabbaaaababbaababb
abbbbabbbbaaaababbbbbbaaaababb
aaaaabbaabaaaaababaa
aaaabbaaaabbaaa
aaaabbaabbaaaaaaabbbabbbaaabbaabaaa
babaaabbbaaabaababbaabababaaab
aabbbbbaabbbaaaaaabbbbbababaaaaabbaaabba
"""

# Regole sostituite nella parte 2: diventano ricorsive.
LOOPING_RULES = {
    8: "42 | 42 8",
    11: "42 31 | 42 11 31",
}


def parse_rule(body):
    """Una regola è una lettera (str) oppure una lista di alternative, ognuna lista di id di regole."""
    if body.startswith('"'):
        return body.strip('"')
    return [[int(n) for n in alternative.split()] for alternative in body.split("|")]


def parse(text):
    rules_block, messages_block = text.strip().split("\n\n")
    rules = {}
    for line in rules_block.splitlines():
        rule_id, body = line.split(": ")
        rules[int(rule_id)] = parse_rule(body)
    return rules, messages_block.splitlines()


def match_ends(rules, rule_id, message, start):
    """Insieme delle posizioni in cui può finire un match della regola partendo da `start`.

    Restituire tutte le posizioni possibili (e non solo la prima) gestisce le ambiguità e anche
    le regole ricorsive della parte 2, perché ogni ricorsione consuma almeno un carattere.
    """
    rule = rules[rule_id]
    if isinstance(rule, str):
        return {start + 1} if message.startswith(rule, start) else set()
    ends = set()
    for alternative in rule:
        positions = {start}
        for sub_rule in alternative:
            positions = {
                end
                for position in positions
                if position < len(message)
                for end in match_ends(rules, sub_rule, message, position)
            }
        ends |= positions
    return ends


def matches_fully(rules, message):
    return len(message) in match_ends(rules, 0, message, 0)


def part1(data):
    rules, messages = data
    return sum(matches_fully(rules, m) for m in messages)



def part2(data):
    rules, messages = data
    patched_rules = rules | {rule_id: parse_rule(body) for rule_id, body in LOOPING_RULES.items()}
    return sum(matches_fully(patched_rules, m) for m in messages)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 2
    assert part1(parse(EXAMPLE_WITH_LOOPS)) == 3
    assert part2(parse(EXAMPLE_WITH_LOOPS)) == 12
    data = parse(read_input(19, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
