from collections import Counter, defaultdict

ILLEGIBLE = "?"

def calc_instructions(barcode: str) -> int:
    colors = Counter(barcode)
    if len(colors) == 1:
        return 1

    # trim preceding and trailing illegible colors
    lo = 0
    hi = len(barcode) - 1
    while barcode[lo] == ILLEGIBLE:
        lo += 1
    while barcode[hi] == ILLEGIBLE:
        hi -= 1
    barcode = barcode[lo:hi+1]
    del colors[ILLEGIBLE]

    color_index_map = defaultdict(list)
    for i in range(len(barcode)):
        if barcode[i] != ILLEGIBLE:
            color_index_map[barcode[i]].append(i+1)

    instruction_len = len(colors)
    valid_len = False
    while not valid_len:
        valid_len = True
        index_set = set()

        for color, indices in color_index_map.items():
            tmp_set = set()
            for ind in indices:
                tmp_set.add(ind % instruction_len)
            if index_set & tmp_set:
                valid_len = False
            index_set.update(tmp_set)

        if not valid_len:
            instruction_len += 1

    return instruction_len


def validate_instruction(barcode: str, instruction: str) -> bool:
    if not instruction:
        return False

    for i in range(len(instruction)):
        color = instruction[i]
        offset = len(instruction)
        while i+offset < len(barcode):
            if barcode[i+offset] != color:
                return False
            offset += len(instruction)

    return True


def part_one(input_arr: list[str]) -> int:
    num_instructions = 0
    for barcode in input_arr:
        num_instructions += calc_instructions(barcode)
    return num_instructions


def part_two(input_arr: list[str]) -> int:
    barcode = "".join(input_arr)
    return calc_instructions(barcode)


input_arr: list[str] = open("advent_2026_day_04.txt").read().splitlines()

print("Advent of Code 2026 - Day 04")
print(f"Part One: {part_one(input_arr)}")
print(f"Part Two: {part_two(input_arr)}")
