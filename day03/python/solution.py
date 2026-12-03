from utils.python.utils import log


def part_one(input: str):
    lines = input.splitlines()

    grid_width = len(lines[0])
    grid_height = len(lines)

    num_squares = 0

    for y, line in enumerate(lines):
        for x, space in enumerate(line):
            if space == ".":
                continue

            width_remaining = grid_width - x
            height_remaining = grid_height - y
            max_possible_square_size = min(width_remaining, height_remaining)

            for step in range(1, max_possible_square_size):
                if (
                    lines[y + step][x] == "#"
                    and lines[y][x + step] == "#"
                    and lines[y + step][x + step] == "#"
                ):
                    num_squares += 1

    return num_squares


def part_two(input):
    """
    Done in a horrible way by comparing every point against every point and trying to
    construct a square in any way possible. Probably a lot ways to make this more
    efficient. However, I will likely never do this. Yippee!
    """
    lines = input.splitlines()

    grid_width = len(lines[0])
    grid_height = len(lines)

    num_squares = 0
    seen_squares = set()

    for y, line in enumerate(lines):
        for x, space in enumerate(line):
            if space == ".":
                continue

            for y2, line2 in enumerate(lines):
                for x2, space2 in enumerate(line2):
                    if space2 == ".":
                        continue

                    if x2 == x and y2 == y:
                        continue

                    xdiff = x2 - x
                    ydiff = y2 - y

                    x3 = x - ydiff
                    y3 = y + xdiff

                    x4 = x + xdiff - ydiff
                    y4 = y + xdiff + ydiff

                    coords_string = ",".join(
                        sorted(
                            [
                                f"{x},{y}",
                                f"{x2},{y2}",
                                f"{x3},{y3}",
                                f"{x4},{y4}",
                            ]
                        )
                    )

                    if coords_string in seen_squares:
                        continue

                    if (
                        x3 >= 0
                        and x3 < grid_width
                        and y3 >= 0
                        and y3 < grid_height
                        and lines[y3][x3] == "#"
                    ) and (
                        x4 >= 0
                        and x4 < grid_width
                        and y4 >= 0
                        and y4 < grid_height
                        and lines[y4][x4] == "#"
                    ):
                        num_squares += 1
                        seen_squares.add(coords_string)

    return num_squares
