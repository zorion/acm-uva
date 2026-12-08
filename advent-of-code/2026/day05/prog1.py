"""
[A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
[*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
[/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
[A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
[oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
[bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.
"""

import re

OCT = 8
BKSP = 9
DIGIT = 1
MULTIPLY = 2
DIVIDE = 3
REPLACE = 4


def solve(data):
    instructions = parse_data(data[0])  # one line only
    result = 0
    got = set()
    for prog in generate_programs(instructions):
        res = parse_program(prog)
        if res not in got:
            # This number is still not got
            got.add(res)
            result += res
        else:
            # print(res, "was already got.", prog)
            pass
    return result


def parse_program(program: list[tuple]) -> int:
    output = "0"
    for instruction in program:
        output = apply_instruction(output, instruction)
    return int(output)


def apply_instruction(display, instruction):
    command = instruction[0]
    if command == DIGIT:
        if display == "0":
            return instruction[1]
        return display + instruction[1]
    if command == MULTIPLY:
        return f"{int(instruction[1]) * int(display)}"
    if command == DIVIDE:
        return f"{int(int(display) / int(instruction[1]))}"
    if command == REPLACE:
        return display.replace(instruction[1], instruction[2])
    if command == BKSP:
        if len(display) == 1:
            return "0"
        return display[:-1]
    if command == OCT:
        return oct(int(display))[2:]
    raise ValueError(f"Instruction '{instruction}' is unknown")


def generate_programs(instructions):
    for i in range(1, 4):
        for prog in get_n_programs(instructions, i):
            yield prog


def get_n_programs(instructions, n):
    result = []
    if n == 0:
        return [[]]
    for ins in instructions:
        for subprog in get_n_programs(instructions, n - 1):
            result.append([ins] + subprog)
    return result


def parse_data(data):
    result = []
    m_all = re.finditer(r"\[([^\]]*)\]", data)
    for m in m_all:
        result.append(parse_instruction(m))
    return result


def parse_instruction(match):
    inst = match.groups(1)[0]
    if inst == "oct":
        return (OCT, None)
    if inst == "bksp":
        return (BKSP, None)
    if m := re.match(r"\*([0-9]*)", inst):
        return (MULTIPLY, (m.groups(1)[0]))
    if m := re.match(r"/([0-9]*)", inst):
        return (DIVIDE, (m.groups(1)[0]))
    if m := re.match(r"([0-9]*)->([0-9]*)", inst):
        return (REPLACE, (m.groups(1)[0]), (m.groups(1)[1]))
    return (DIGIT, (inst))


def print_result(result):
    print(result)


def read_data():
    data = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if not line:
            break
        data.append(line)
    return data


def main():
    data = read_data()
    result = solve(data)
    print_result(result)


if __name__ == "__main__":
    main()
