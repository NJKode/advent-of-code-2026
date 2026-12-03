from collections import Counter
from utils.python.utils import log


def _run_program(program: str):
    rainbow_road = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    current_position = 0
    total_distance = 0

    for instruction in program:
        instruction_code = rainbow_road[instruction]
        diff = instruction_code - current_position
        diff = diff if diff > 0 else 6 + diff

        total_distance += diff
        current_position = instruction_code

    return total_distance


def part_one(input: str):
    result = _run_program(input)
    return result


def part_two(input):
    order = ["r", "v", "b", "g", "y", "o"]
    counts = Counter(input)

    rearranged_program = ""
    for instruction in order:
        code_count = counts.get(instruction)
        if not code_count:
            continue
        rearranged_program += code_count * instruction

    result = _run_program(rearranged_program)
    return result
