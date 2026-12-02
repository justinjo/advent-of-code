from collections import Counter

def part_one(input_arr: list[str]) -> int:
    counts = Counter([int(x) for x in input_arr])
    result = 1
    for key, _ in counts.most_common(3):
        result *= key
    return result


def part_two(input_arr: list[str]) -> int:
    counts = Counter([int(x) for x in input_arr])
    result = 1
    for key, _ in counts.most_common()[-3:]:
        result *= key
    return result


input_arr: list[str] = open("advent_2026_day_01.txt").read().splitlines()

print("Advent of Code 2026 - Day 01")
print(f"Part One: {part_one(input_arr)}")
print(f"Part Two: {part_two(input_arr)}")
