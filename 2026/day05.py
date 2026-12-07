"""2026 Day 5: Rhythmic Factory

A fancy microwave starts at 0 and has unusual buttons: append [A], multiply
[*A], floor-divide [/A], digit replace [A->B], [oct] (show the octal digits)
and [bksp] (drop the rightmost digit).

Part 1: sum of every distinct number reachable with at most three presses.
Part 2: sum of every distinct number reachable with any number of presses,
        on a four-digit screen (a press that would exceed 9999 does nothing).
"""

import re

from aoc import read_input

# A button is the text between square brackets, e.g. "9", "*9", "1->9", "oct".
BUTTON_PATTERN = re.compile(r"\[([^\]]+)\]")


def parse_buttons(text: str) -> list[str]:
    """Return the button labels (without brackets) in input order."""
    return BUTTON_PATTERN.findall(text)


def press(value: int, button: str) -> int:
    """Return the displayed value after pressing `button` while showing `value`."""
    if button == "oct":
        return int(format(value, "o"))
    if button == "bksp":
        # One-digit values become 0, and 0 stays 0: same as integer division by 10.
        return value // 10
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if "->" in button:
        old, new = button.split("->")
        # int() also normalises leading zeros, e.g. 10 with [1->0] gives "00" -> 0.
        return int(str(value).replace(old, new))
    # Plain [A]: append A, or replace the display if it shows 0.
    if value == 0:
        return int(button)
    return int(str(value) + button)


def reachable_values(buttons: list[str], max_presses: int) -> set[int]:
    """All values reachable from 0 with at most `max_presses` presses."""
    reached = {0}
    frontier = {0}
    for _ in range(max_presses):
        frontier = {press(value, button) for value in frontier for button in buttons}
        reached |= frontier
    return reached


def reachable_values_on_screen(buttons: list[str], max_value: int) -> set[int]:
    """All values reachable from 0 with any number of presses.

    A press whose result would exceed `max_value` does nothing, so every
    value stays in 0..max_value and a plain search over values terminates.
    """
    reached = {0}
    to_visit = [0]
    while to_visit:
        value = to_visit.pop()
        for button in buttons:
            new_value = press(value, button)
            if new_value <= max_value and new_value not in reached:
                reached.add(new_value)
                to_visit.append(new_value)
    return reached


def part1(buttons: list[str]) -> int:
    return sum(reachable_values(buttons, 3))


def part2(buttons: list[str]) -> int:
    # The screen shows at most four digits.
    return sum(reachable_values_on_screen(buttons, max_value=9999))


EXAMPLE = """\
[9] [*9] [/2] [1->9] [oct] [bksp]
"""


if __name__ == "__main__":
    assert press(0, "3") == 3
    assert press(3, "3") == 33
    assert press(0, "*11") == 0
    assert press(123, "*11") == 1353
    assert press(118, "/7") == 16
    assert press(16, "/7") == 2
    assert press(101, "1->8") == 808
    assert press(0, "0->8") == 8
    assert press(123, "oct") == 173
    assert press(173, "oct") == 255
    assert press(26, "bksp") == 2
    assert press(2, "bksp") == 0
    assert press(0, "bksp") == 0
    expected = {0, 1, 2, 4, 5, 8, 9, 11, 13, 36, 40, 49, 81, 89, 99,
                119, 121, 143, 729, 819, 891, 999}
    assert reachable_values(parse_buttons(EXAMPLE), 3) == expected
    assert part1(parse_buttons(EXAMPLE)) == 4268
    assert part2(parse_buttons(EXAMPLE)) == 35332647
    data = parse_buttons(read_input(5, 2026))
    print("part1:", part1(data))
    print("part2:", part2(data))
