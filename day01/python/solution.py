from utils.python.utils import log
from collections import Counter
import math


def part_one(input: str):
    lines = input.splitlines()
    part_ids = [int(line) for line in lines]

    counts = Counter(part_ids)
    top_three_ids = sorted(counts, key=counts.get)[-3:]
    result = math.prod(top_three_ids)

    return result


def part_two(input):
    lines = input.splitlines()
    part_ids = [int(line) for line in lines]

    counts = Counter(part_ids)
    least_three_ids = sorted(counts, key=counts.get)[:3]
    result = math.prod(least_three_ids)

    return result
