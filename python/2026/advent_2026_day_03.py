from collections import defaultdict

TREE = '#'


def count_tree_squares(
    plot: defaultdict[tuple[int, int], str],
    row: int,
    col: int,
    side: int,
    include_rotations: bool = False,
) -> int:
    squares = 0
    for i in range(side):
        if not include_rotations and i != 0:
            continue
        squares += 1 if (
            plot[(row, col+i)] == TREE
            and plot[(row+i, col+side)] == TREE
            and plot[(row+side, col+side-i)] == TREE
            and plot[(row+side-i, col)] == TREE
        ) else 0
    return squares


def build_tree_plot(
    input_arr: list[str],
    rows: int,
    cols: int,
) -> defaultdict[tuple[int, int], str]:
    plot = defaultdict(str)
    for row in range(rows):
        for col in range(cols):
            plot[(row, col)] = input_arr[row][col]
    return plot


def part_one(input_arr: list[str]) -> int:
    rows = len(input_arr)
    cols = len(input_arr[0])
    plot = build_tree_plot(input_arr, rows, cols)
    squares = 0
    for row in range(rows-1):
        for col in range(cols-1):
            for side in range(1, rows - row):
                squares += count_tree_squares(plot, row, col, side)
    return squares
        

def part_two(input_arr: list[str]) -> int:
    rows = len(input_arr)
    cols = len(input_arr[0])
    plot = build_tree_plot(input_arr, rows, cols)
    squares = 0
    for row in range(rows-1):
        for col in range(cols-1):
            for side in range(1, rows - row):
                squares += count_tree_squares(plot, row, col, side, True)
    return squares


input_arr: list[str] = open("advent_2026_day_03.txt").read().splitlines()

print("Advent of Code 2026 - Day 03")
print(f"Part One: {part_one(input_arr)}")
print(f"Part Two: {part_two(input_arr)}")
