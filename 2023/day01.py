"""2023 Day 1: Trebuchet?! - prima e ultima cifra di ogni riga."""
from aoc import read_input

EXAMPLE = "1abc2\npqr3stu8vwx\na1b2c3d4e5f\ntreb7uchet\n"
EXAMPLE_2 = "two1nine\neightwothree\nabcone2threexyz\nxtwone3four\n4nineeightseven2\nzoneight234\n7pqrstsixteen\n"

SPELLED_DIGITS = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]


def parse(text):
    return text.strip().splitlines()


def calibration_value(line):
    digits = [ch for ch in line if ch.isdigit()]
    return int(digits[0] + digits[-1])


def digits_with_words(line):
    """Cifre della riga, contando anche quelle scritte in lettere.
    Si controlla ogni posizione separatamente, così le parole sovrapposte
    (es. "eightwo") producono entrambe le cifre."""
    digits = []
    for i, ch in enumerate(line):
        if ch.isdigit():
            digits.append(ch)
        for value, word in enumerate(SPELLED_DIGITS, start=1):
            if line.startswith(word, i):
                digits.append(str(value))
    return digits


def part1(lines):
    return sum(calibration_value(line) for line in lines)


def part2(lines):
    total = 0
    for line in lines:
        digits = digits_with_words(line)
        total += int(digits[0] + digits[-1])
    return total


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 142
    assert part2(parse(EXAMPLE_2)) == 281
    data = parse(read_input(1, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
